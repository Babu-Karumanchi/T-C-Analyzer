from abc import ABC, abstractmethod

from app.schemas import Finding


class Analyzer(ABC):
    @abstractmethod
    async def analyze_chunk(self, text: str, chunk_index: int) -> list[Finding]:
        raise NotImplementedError