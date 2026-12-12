from pathlib import Path
from rag_eval.ingestion.loaders import load_documents

if __name__ == "__main__":
    docs = list(load_documents(Path("data/raw")))
    print(f"{len(docs)} documents, {sum(len(d.content) for d in docs)} total characters")
