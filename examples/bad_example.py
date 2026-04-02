from pydantic import BaseModel, Field
from typing import Optional, Literal


class AuthenticityResult(BaseModel):
    verdict: Literal["genuine", "suspicious", "fake"]
    confidence: float
    flags: list[str]


class DocumentResult(BaseModel):
    # Classification
    document_type: str = Field(
        ..., description="e.g., National Identity Card, Military Deferment, Scolarity Certificate, etc.")

    # Personal Information
    last_name_fr: Optional[str] = None
    last_name_ar: Optional[str] = None
    first_name_fr: Optional[str] = None
    first_name_ar: Optional[str] = None
    date_of_birth: Optional[str] = None
    place_of_birth: Optional[str] = None
    gender: Optional[str] = None

    # Identification Numbers
    national_id_number: Optional[str] = None  # NIN
    card_number: Optional[str] = None
    registration_number: Optional[str] = None  # Numéro d'inscription
    mrz_code: Optional[str] = None  # Machine Readable Zone from back of ID

    # Dates and Validity
    issue_date: Optional[str] = None
    expiry_date: Optional[str] = None
    academic_year: Optional[str] = None
    deferment_start_date: Optional[str] = None
    deferment_end_date: Optional[str] = None

    # Address and Location
    address: Optional[str] = None
    commune: Optional[str] = None
    wilaya: Optional[str] = None
    issuing_authority: Optional[str] = None

    # Academic and Professional Data
    university: Optional[str] = None
    faculty_or_department: Optional[str] = None
    field_of_study: Optional[str] = None
    level_of_study: Optional[str] = None  # e.g., Master 1, L3
    bac_series: Optional[str] = None      # e.g., Technique Mathématique
    bac_average: Optional[float] = None
    mission_subject: Optional[str] = None  # For the "Ordre de mission"

    # Family Context (Found in Military/Residency docs)
    father_name: Optional[str] = None
    mother_name: Optional[str] = None

    # Metadata & Security
    has_stamp: bool = False
    has_signature: bool = False
    authenticity: AuthenticityResult

    # Confidence scoring for each extracted field
    field_confidence: dict[str, Optional[float]] = Field(default_factory=dict)
