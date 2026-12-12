from fastapi import FastAPI

from rag_eval.api.routes.ask import router as ask_router
from rag_eval.api.routes.search import router as search_router

app = FastAPI(title="RAG Eval API")
app.include_router(search_router)
app.include_router(ask_router)
