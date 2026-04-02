from pydantic import BaseModel
from typing import Optional


class AuthenticityResult(BaseModel):
    verdict: str  # "genuine" | "suspicious" | "fake"
    confidence: float
    flags: list[str]


class DocumentResult(BaseModel):
    # Classification
    document_type: str

    # Personal Information — always populated, use "" if not visible
    last_name_fr: str
    last_name_ar: str
    first_name_fr: str
    first_name_ar: str
    date_of_birth: str
    place_of_birth: str
    issue_date: str
    issuing_authority: str

    # Identification Numbers — document-type-specific, null if not applicable
    national_id_number: str
    registration_number: str

    # Dates — null if not applicable to this document type
    expiry_date: str
    academic_year: str

    # Address — null if not present
    address: str

    # Academic Data — null if not an academic document
    university: str
    field_of_study: str
    level_of_study: str

    # Metadata & Security
    has_stamp: bool
    has_signature: bool
    authenticity: AuthenticityResult
