I'm building a Django web app for a hackathon. It's an AI-powered document processing API for Algerian administrative documents. The app already has a working AI pipeline that processes uploaded documents and returns structured data. I need you to build the frontend.

**The data model (DocumentResult) the pipeline returns:**
```python
from pydantic import BaseModel
from typing import Optional

class AuthenticityResult(BaseModel):
verdict: str  # "genuine" | "suspicious" | "fake"
confidence: float
flags: list[str]

class DocumentResult(BaseModel):
document_type: str
last_name_fr: Optional[str]
last_name_ar: Optional[str]
first_name_fr: Optional[str]
first_name_ar: Optional[str]
date_of_birth: Optional[str]
place_of_birth: Optional[str]
national_id_number: Optional[str]
registration_number: Optional[str]
issue_date: Optional[str]
expiry_date: Optional[str]
academic_year: Optional[str]
address: Optional[str]
issuing_authority: Optional[str]
university: Optional[str]
field_of_study: Optional[str]
level_of_study: Optional[str]
has_stamp: bool
has_signature: bool
authenticity: AuthenticityResult
```

**What to build:**

1. A Django model called `ProcessedDocument` that stores: the uploaded file, document_type, the full extracted result as a JSONField, authenticity verdict, confidence score, and processed_at timestamp.

2. Three Django views and corresponding templates:

- **Upload page** (`/`): Clean upload form with a drag-and-drop file zone accepting images and PDFs. A brief headline explaining what the service does. No document type selector needed — the AI classifies automatically. Submit button that POSTs to a processing view.

- **Result page** (`/result/<id>/`): Displays the extraction results for a single processed document. Layout should have:
- A header showing the document type and authenticity verdict as a prominent colored badge (green for genuine, orange for suspicious, red for fake) with the confidence percentage
- A "Security checks" section listing the authenticity flags as checklist items
- A "Extracted fields" section that renders only non-null fields grouped logically: Personal Information (names in both languages, DOB, place of birth), Identification (ID number, registration number), Dates (issue date, expiry date, academic year), Institution (issuing authority, university, field of study, level), Security features (has_stamp and has_signature as yes/no badges)
- A "Process another document" button
- A JSON export button that downloads the raw result as a .json file

- **History page** (`/history/`): A table listing all previously processed documents showing document type, verdict badge, confidence, and timestamp. Each row links to its result page. Most recent first.

3. A processing view (`/process/`) that accepts the uploaded file, calls my existing pipeline function `process_document(file) -> DocumentResult`, saves the result to the database, and redirects to the result page. Show a loading state while processing.

**Tech stack:**
- Django with SQLite
- Bootstrap 5 for styling — clean, professional, minimal. Not a dark theme.
- No JavaScript frameworks. Vanilla JS only where needed (drag-and-drop, loading state, JSON download).
- The app should feel like a professional B2B SaaS tool, not a student project. Clean whitespace, good typography, subtle colors.
- Arabic text fields should render right-to-left (`dir="rtl"`).

**Assume my pipeline function signature is:**
```python
def process_document(file) -> DocumentResult:
# already implemented
pass
```

Create all necessary files: models.py, views.py, urls.py, and all HTML templates. Include the migration command to run. Don't implement the pipeline function itself — just call it.

PS: the .venv is activated you can directly use pip and python. add any packages you might need in requirements.txt
and then run `pip install -r requirements.txt` to install them
