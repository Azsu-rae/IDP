

from pydantic import BaseModel, Field
from typing import Optional, Literal


class AuthenticityResult(BaseModel):
    verdict: str  # "genuine" | "suspicious" | "fake"
    confidence: float
    flags: list[str]


class FieldConfidence(BaseModel):
    full_name_arabic: float
    full_name_latin: float
    date_of_birth: float
    registration_number: float


class DocumentResult(BaseModel):
    document_type: str
    full_name_arabic: Optional[str]
    full_name_latin: Optional[str]
    date_of_birth: Optional[str]  # always YYYY-MM-DD
    place_of_birth: Optional[str]
    registration_number: Optional[str]
    academic_year: Optional[str]
    issuing_institution: Optional[str]
    issue_date: Optional[str]
    has_stamp: bool
    has_signature: bool
    authenticity: AuthenticityResult
    field_confidence: FieldConfidence
