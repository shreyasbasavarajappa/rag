from fastapi import APIRouter
from pydantic import BaseModel

from rag_eval.generation.rag import ask

router = APIRouter()


class AskRequest(BaseModel):
    question: str
    top_k: int = 5


class AskResponse(BaseModel):
    answer: str
    citations: list[str]
    chunks_used: list[str]
    prompt_version: str
    answer_model: str
    embedding_model: str
    latency_ms: float


@router.post("/ask", response_model=AskResponse)
def ask_endpoint(request: AskRequest) -> AskResponse:
    result = ask(request.question, top_k=request.top_k)
    return AskResponse(**result.__dict__)
