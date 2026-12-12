from enum import Enum


class PromptVersion(str, Enum):
    V1 = "v1"


_PROMPT_V1 = """You are answering questions about the Northstar platform using only the context below.

Rules:
- Answer only using information in the context. Do not use outside knowledge.
- Cite the source for every claim using the bracketed number it appears under, e.g. [1].
- If the context does not contain enough information to answer, respond exactly with: I don't know.

Context:
{context}

Question: {question}

Answer:"""

_PROMPTS: dict[PromptVersion, str] = {
    PromptVersion.V1: _PROMPT_V1,
}


def build_prompt(question: str, context: str, version: PromptVersion = PromptVersion.V1) -> str:
    return _PROMPTS[version].format(context=context, question=question)
