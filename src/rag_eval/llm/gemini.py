import asyncio

import numpy as np
from google import genai
from google.genai import types
from tenacity import retry, stop_after_attempt, wait_exponential

from rag_eval.core.config import get_settings

_client = genai.Client(api_key=get_settings().gemini_api_key)


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=10))
async def _embed_batch(texts: list[str], task_type: str, model: str, dims: int) -> list[list[float]]:
    response = await _client.aio.models.embed_content(
        model=model,
        contents=texts,
        config=types.EmbedContentConfig(task_type=task_type, output_dimensionality=dims),
    )
    return [e.values for e in response.embeddings]


async def embed(
    texts: list[str], task_type: str = "RETRIEVAL_DOCUMENT", batch_size: int = 100
) -> np.ndarray:
    """Embed a list of texts using the Gemini API."""
    settings = get_settings()
    model = settings.embedding_model
    dims = settings.embedding_dims

    embeddings = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        batch_embeddings = await _embed_batch(batch, task_type, model, dims)
        embeddings.extend(batch_embeddings)

    vectors = np.array(embeddings)
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    return vectors / norms


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=10))
async def generate(prompt: str, model: str | None = None, timeout: float = 30.0) -> str:
    """Generate an answer from a prompt, with a hard timeout per attempt."""
    response = await asyncio.wait_for(
        _client.aio.models.generate_content(
            model=model or get_settings().answer_model, contents=prompt
        ),
        timeout=timeout,
    )
    return response.text