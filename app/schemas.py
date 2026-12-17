from enum import Enum
from pydantic import BaseModel, Field, field_validator, model_validator


class RiskLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class AnalyzeRequest(BaseModel):
    url: str | None = None
    text: str | None = None

    @model_validator(mode="after")
    def exactly_one_source(self):
        if bool(self.url) == bool(self.text):
            raise ValueError("Provide exactly one of 'url' or 'text'.")
        return self


class Finding(BaseModel):
    quote: str = Field(min_length=10)
    risk_level: RiskLevel
    category: str = Field(min_length=1, max_length=100)
    explanation: str = Field(min_length=1)

    @field_validator("risk_level", mode="before")
    @classmethod
    def normalize_risk_level(cls, value):
        if isinstance(value, str):
            return value.strip().title()
        return value


class LLMResponse(BaseModel):
    findings: list[Finding] = Field(default_factory=list)


class ClauseOut(BaseModel):
    id: int
    quote: str
    risk_level: RiskLevel
    category: str
    explanation: str
    chunk_index: int | None = None


class ReportResponse(BaseModel):
    analysis: dict
    clauses: list[ClauseOut]