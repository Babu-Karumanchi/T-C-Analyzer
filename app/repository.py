import asyncio
import sqlite3

from app.database import SCHEMA


class Repository:
    def __init__(self, db_path: str):
        self.db_path = db_path

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def _init_schema(self):
        conn = self._connect()
        try:
            conn.executescript(SCHEMA)
            conn.commit()
        finally:
            conn.close()

    async def init(self):
        await asyncio.to_thread(self._init_schema)

    def _create_analysis(self, source_type: str, source_url: str | None, disclaimer: str) -> int:
        conn = self._connect()
        try:
            cur = conn.execute(
                """
                INSERT INTO analyses (source_type, source_url, status, disclaimer)
                VALUES (?, ?, 'pending', ?)
                """,
                (source_type, source_url, disclaimer),
            )
            conn.commit()
            return int(cur.lastrowid)
        finally:
            conn.close()

    async def create_analysis(self, source_type: str, source_url: str | None, disclaimer: str) -> int:
        return await asyncio.to_thread(self._create_analysis, source_type, source_url, disclaimer)

    def _add_clauses(self, analysis_id: int, clauses: list[dict]):
        conn = self._connect()
        try:
            with conn:
                for clause in clauses:
                    conn.execute(
                        """
                        INSERT INTO clauses
                            (analysis_id, quote, risk_level, category, explanation, chunk_index)
                        VALUES (?, ?, ?, ?, ?, ?)
                        """,
                        (
                            analysis_id,
                            clause["quote"],
                            clause["risk_level"],
                            clause["category"],
                            clause["explanation"],
                            clause.get("chunk_index"),
                        ),
                    )
        finally:
            conn.close()

    async def add_clauses(self, analysis_id: int, clauses: list[dict]):
        if clauses:
            await asyncio.to_thread(self._add_clauses, analysis_id, clauses)

    def _finish_analysis(self, analysis_id: int, status: str, error: str | None = None):
        conn = self._connect()
        try:
            conn.execute(
                "UPDATE analyses SET status = ?, error = ? WHERE id = ?",
                (status, error, analysis_id),
            )
            conn.commit()
        finally:
            conn.close()

    async def finish_analysis(self, analysis_id: int, status: str, error: str | None = None):
        await asyncio.to_thread(self._finish_analysis, analysis_id, status, error)

    def _get_report(self, analysis_id: int):
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT * FROM analyses WHERE id = ?",
                (analysis_id,),
            ).fetchone()
            if row is None:
                return None

            clauses = conn.execute(
                """
                SELECT id, quote, risk_level, category, explanation, chunk_index
                FROM clauses
                WHERE analysis_id = ?
                ORDER BY
                    CASE risk_level
                        WHEN 'High' THEN 0
                        WHEN 'Medium' THEN 1
                        ELSE 2
                    END,
                    id
                """,
                (analysis_id,),
            ).fetchall()

            return {
                "analysis": dict(row),
                "clauses": [dict(clause) for clause in clauses],
            }
        finally:
            conn.close()

    async def get_report(self, analysis_id: int):
        return await asyncio.to_thread(self._get_report, analysis_id)

    def _list_reports(self):
        conn = self._connect()
        try:
            rows = conn.execute(
                """
                SELECT id, source_type, source_url, status, created_at
                FROM analyses
                ORDER BY id DESC
                LIMIT 50
                """
            ).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()

    async def list_reports(self):
        return await asyncio.to_thread(self._list_reports)