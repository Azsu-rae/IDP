from pydantic import BaseModel
from typing import Optional


class AuthenticityResult(BaseModel):
    verdict: str  # "genuine" | "suspicious" | "fake"
    confidence: float
    flags: list[str]


class DocumentResult(BaseModel):
    # Classification
    document_type: str

    # Personal Information
    last_name_fr: Optional[str]
    last_name_ar: Optional[str]
    first_name_fr: Optional[str]
    first_name_ar: Optional[str]
    date_of_birth: Optional[str]
    place_of_birth: Optional[str]

    # Identification Numbers
    national_id_number: Optional[str]
    registration_number: Optional[str]

    # Dates and Validity
    issue_date: Optional[str]
    expiry_date: Optional[str]
    academic_year: Optional[str]

    # Address and Location
    address: Optional[str]
    issuing_authority: Optional[str]

    # Academic Data
    university: Optional[str]
    field_of_study: Optional[str]
    level_of_study: Optional[str]

    # Metadata & Security
    has_stamp: bool
    has_signature: bool
    authenticity: AuthenticityResult
