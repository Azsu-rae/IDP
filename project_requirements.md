
The deliverable should include:

- prototype
- pitch deck
- marketing strategy
- Business model Canvas

The focus should be towards the practicality/implementation aspect. The Intelligent Document Processing platform will provide services such as:

## Intelligent Document Processing (IDP) API

The API will be an interface to an IDP pipeline that provides:

1. **Document classification**: The service can classify documents according to their types
2. **Layout understanding and field extraction**: All fields will be automatically extracted using structure-aware layout understanding models
3. **Document authenticity verification**: automatically verify the authenticity of all documents that are passed to it
4. **Field normalization and semantic standardization**: standardisation of fiels such as dates and phone numbers as well as handling of Arabic-French bilingual fields, Algerian-specific formats like the National Identification Number structure, wilaya codes, Arabic name transliteration conventions.
5. **Confidence scoring**: every field is returned with a confidence score, enabling institutions to automate high-confidence cases and escalate uncertain ones to human review.

### For the demo

Every single one of those five points gets handled by Claude Vision with a well-structured prompt. One API call, one response.

```
Document → Preprocessing → OCR → Layout Analysis → Semantic LLM → Verification → JSON Response
```

For the demo: Claude replaces stages 2 through 5 entirely. The prompt would look roughly like:

```
You are an expert in Algerian administrative documents.
Analyze this document and return a JSON response with exactly
this structure:

{
  "document_type": "carte_nationale | extrait_de_naissance |
                    certificat_de_residence | other",

  "fields": {
    "full_name_arabic": "",
    "full_name_latin": "",
    "date_of_birth": "YYYY-MM-DD",
    "place_of_birth": "",
    "national_id_number": "",
    "address": "",
    "expiry_date": "YYYY-MM-DD"
  },

  "authenticity": {
    "verdict": "genuine | suspicious | fake",
    "confidence": 0.95,
    "flags": []
  },

  "field_confidence": {
    "full_name_arabic": 0.99,
    "date_of_birth": 0.95,
    "national_id_number": 0.87
  }
}

Rules:
- Always normalize dates to YYYY-MM-DD regardless of format on document
- Always return both Arabic and Latin versions of names
- Validate that the NIN structure matches Algerian format
- Flag any inconsistency between fields as a suspicious indicator
- Return null for any field that is not visible or readable
```

That single prompt handles classification, extraction, normalization, fraud detection, and confidence scoring simultaneously.

### What a real production system would look like

For production: each stage is a separate local component. Sovereign, fast, auditable.

**Stage 1 — Preprocessing**
Before any AI sees the document, we run image enhancement. Deskewing, contrast normalization, noise reduction. This dramatically improves accuracy on real-world scans. Libraries like OpenCV handle this locally.

**Stage 2 — OCR**
A local OCR engine like PaddleOCR extracts raw text and bounding box coordinates. This runs entirely on local infrastructure — the document image never leaves Algeria.

**Stage 3 — Layout Analysis**
A layout understanding model like LayoutLM maps the extracted text to semantic regions — it knows that the text next to the label "الاسم" is a name field, not an address. This also runs locally.

**Stage 4 — Semantic Processing**
A locally hosted LLM — Mistral or Arabic-specialized models like CAMeL — normalizes and standardizes the extracted fields. Only text goes here, not images.

**Stage 5 — Authenticity Verification**
A combination of:
- rule-based checks (NIN structure validation, date consistency, field cross-referencing)
- visual anomaly detection.

**Stage 6 — Response Assembly**
Everything gets packaged into a standardized JSON response with confidence scores.