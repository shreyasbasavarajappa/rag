import asyncio
import itertools

from rag_eval.llm.gemini import embed


async def main() -> None:
    sentences = ["cats are great pets", "I love my cat", "the stock market fell today"]
    vectors = await embed(sentences)

    for i, j in itertools.combinations(range(len(sentences)), 2):
        similarity = vectors[i] @ vectors[j]
        print(f"{sentences[i]!r} <-> {sentences[j]!r}: {similarity:.4f}")


if __name__ == "__main__":
    asyncio.run(main())
