
The deliverable should include:

- prototype
- pitch deck
- marketing strategy
- Business model Canvas

The focus should be towards the practicality/implementation aspect. The Intelligent Document Processing platform will provide services such as:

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

## Functionalities


### Standardized forms
### High-variance documents
### Custom documents