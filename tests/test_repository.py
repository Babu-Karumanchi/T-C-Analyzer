import pytest

from app.repository import Repository


@pytest.mark.asyncio
async def test_repository_roundtrip(tmp_path):
    repo = Repository(str(tmp_path / "test.db"))
    await repo.init()

    analysis_id = await repo.create_analysis(
        source_type="text",
        source_url=None,
        disclaimer="Not legal advice.",
    )

    await repo.add_clauses(
        analysis_id,
        [
            {
                "quote": "The company may share your personal data.",
                "risk_level": "High",
                "category": "Data Sharing",
                "explanation": "Personal data may be shared.",
                "chunk_index": 0,
            }
        ],
    )

    await repo.finish_analysis(analysis_id, "completed")

    report = await repo.get_report(analysis_id)

    assert report is not None
    assert report["analysis"]["status"] == "completed"
    assert len(report["clauses"]) == 1
    assert report["clauses"][0]["risk_level"] == "High"