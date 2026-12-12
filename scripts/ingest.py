import argparse
import asyncio
from pathlib import Path

from rag_eval.ingestion.pipeline import ingest

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("data/raw"))
    parser.add_argument("--batch-size", type=int, default=50)
    args = parser.parse_args()

    stats = asyncio.run(ingest(args.root, batch_size=args.batch_size))
    print(stats)
