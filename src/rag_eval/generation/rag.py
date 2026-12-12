import asyncio
import logging
import re
import time
from dataclasses import dataclass

from rag_eval.core.config import get_settings
from rag_eval.generation.context import pack_context
from rag_eval.generation.prompts import PromptVersion, build_prompt
from rag_eval.llm.gemini import generate
from rag_eval.retrieval.hybrid import HybridRetriever

logger = logging.getLogger(__name__)

_CITATION_RE = re.compile(r"\[(\d+)\]")


@dataclass
class AskResult:
    answer: str
    citations: list[str]
    chunks_used: list[str]
    prompt_version: str
    answer_model: str
    embedding_model: str
    latency_ms: float


def ask(
    question: str,
    retriever=None,
    top_k: int = 5,
    token_budget: int = 2000,
    prompt_version: PromptVersion = PromptVersion.V1,
) -> AskResult:
    start = time.perf_counter()
    settings = get_settings()
    retriever = retriever or HybridRetriever()

    hits = retriever.search(question, top_k=top_k)
    packed = pack_context(hits, token_budget=token_budget)
    prompt = build_prompt(question=question, context=packed.text, version=prompt_version)

    try:
        answer = asyncio.run(generate(prompt, model=settings.answer_model))
    except Exception:
        logger.exception("generation failed for question: %r", question)
        answer = "I don't know."

    cited_positions = {int(n) for n in _CITATION_RE.findall(answer)}
    citations = [
        packed.chunk_ids[i - 1] for i in cited_positions if 1 <= i <= len(packed.chunk_ids)
    ]

    return AskResult(
        answer=answer,
        citations=citations,
        chunks_used=packed.chunk_ids,
        prompt_version=prompt_version.value,
        answer_model=settings.answer_model,
        embedding_model=settings.embedding_model,
        latency_ms=(time.perf_counter() - start) * 1000,
    )
