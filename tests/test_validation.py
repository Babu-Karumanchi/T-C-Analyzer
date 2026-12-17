from app.schemas import Finding
from app.validation import is_valid_finding


def test_exact_quote_is_accepted():
    source = "The company may share your personal data with third parties."
    finding = Finding(
        quote="share your personal data with third parties",
        risk_level="High",
        category="Data Sharing",
        explanation="Personal data may be shared.",
    )

    assert is_valid_finding(finding, source) is True


def test_fabricated_quote_is_rejected():
    source = "The company may share your personal data with third parties."
    finding = Finding(
        quote="The company will never share your personal data.",
        risk_level="Low",
        category="Data Sharing",
        explanation="No sharing.",
    )

    assert is_valid_finding(finding, source) is False