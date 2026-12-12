from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator


@dataclass
class Document:
    """A simple representation of a document."""

    id: str
    content: str
    source_path: str
    metadata: dict = field(default_factory=dict)


def load_documents(root: Path) -> Iterator[Document]:
    for pattern in ("**/*.md", "**/*.txt"):
        for file_path in Path(root).glob(pattern):  # type: ignore
            if file_path.is_file():
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                yield Document(
                    id=str(file_path),
                    content=content,
                    source_path=str(file_path),
                    metadata={},
                )    
    