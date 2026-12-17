from app.analyzers.base import Analyzer
from app.schemas import Finding


class FakeAnalyzer(Analyzer):
    async def analyze_chunk(self, text: str, chunk_index: int) -> list[Finding]:
        return []