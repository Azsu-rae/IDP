
### What to call it for the pitch

You need a name and a one-liner. Something like:

**"Wathiq"** — from the Arabic وثيق meaning document, authentic, reliable.

_"The sovereign document intelligence API for Algerian institutions."_

## Intelligent Document Processing (IDP) Pipeline

The API will be an interface to an IDP pipeline that provides:

1. **Document classification**: The service can classify documents according to their types
2. **Layout understanding and field extraction**: All fields will be automatically extracted using structure-aware layout understanding models
3. **Document authenticity verification**: automatically verify the authenticity of all documents that are passed to it
4. **Field normalization and semantic standardization**: standardisation of fiels such as dates and phone numbers as well as handling of Arabic-French bilingual fields, Algerian-specific formats like the National Identification Number structure, wilaya codes, Arabic name transliteration conventions.
5. **Confidence scoring**: every field is returned with a confidence score, enabling institutions to automate high-confidence cases and escalate uncertain ones to human review.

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

### Why it works as a startup

IDP is a multi-billion dollar global market and North Africa is essentially untapped.

**The market is real and large.** Every bank, insurance company, hospital, university, notary, and government agency in Algeria processes identity documents daily. That's not a niche — that's every institution in the country.

**The problem is painful and expensive.** Manual document processing is slow, error-prone, and ties up skilled people doing clerical work. Institutions will pay to solve that.

**The timing is right.** Algeria is actively pushing digitalization at the government level. We're not trying to create demand — the demand exists and the policy environment supports it.

**The sovereignty angle is a genuine moat.** A local competitor to Google Document AI or AWS Textract that keeps data inside Algeria isn't just a preference — for government contracts it may be a legal requirement. That's a defensible position that foreign giants structurally cannot attack.

---

### The macro context

Algeria has an official national strategy called **"Digital Algeria 2030"** — this is the government's own framing. Over 500 digital projects are planned for 2025–2026, with 75% focused on modernizing public services. This is not a vague aspiration — it's a funded, active government program with a named commissioner.

In December 2024, Algeria's AI Council announced the adoption of a National Artificial Intelligence Strategy, aiming to integrate AI across various sectors, with a six-pillar roadmap to position Algeria as a regional leader in artificial intelligence.

That means you are building something that is **explicitly aligned with active government policy**. That's a powerful thing to say in a pitch to a ministry-organized hackathon.

---

### The gap your product fills

Algeria currently ranks 116th out of 193 countries in the UN E-Government Development Index. That's the honest number. The ambition is there, the ranking shows how much work remains.

The strategy aims to transition Algeria from traditional paper-based systems to efficient digital management. That transition cannot happen without something that bridges paper documents and digital systems. That bridge is exactly what you built.

---

### The data sovereignty angle is backed by law

Algeria recorded over 70 million cyberattacks in 2024, ranking 17th globally among most-targeted nations. A new cybersecurity strategy mandates security audits for critical infrastructure across banking, healthcare, and energy — the exact sectors your API serves.

This means your sovereignty argument isn't just a philosophical preference. It's increasingly a **legal and regulatory necessity** for Algerian institutions.

---

### How to use this in your pitch

You have a rare alignment of three things that don't often coincide:

**Government demand** — Digital Algeria 2030, 500+ projects, public service modernization is the explicit priority.

**Regulatory push** — new cybersecurity laws make sovereign data processing not optional for critical sectors.

**Technical gap** — no Algerian-native document intelligence infrastructure exists today.

Your one slide on market context basically writes itself:

> _Algeria has committed to digitizing 450+ public services by 2030. Every one of those services processes identity documents. None of them can legally send citizen data to foreign servers. Wathiq is the missing infrastructure layer._

That's your market slide. Sleep well.

### The honest challenges

**Sales cycles are long.** Selling to government and large enterprises in Algeria takes time, relationships, and patience. This isn't a consumer app where you grow virally overnight.

**Integration requires effort from clients.** As you identified earlier, institutions have to build around your API. That means developer relations, documentation, support — not just a product.

**You need trust to handle sensitive data.** A startup asking banks to send citizen ID data through its platform will face serious due diligence. Certifications, security audits, legal frameworks — these take time to establish.

---

### How startups in this space typically grow

They don't start with government. Government comes later when you have credibility.

They start with one specific private sector client — a fintech, an insurance company, a private hospital — who has an acute pain, a smaller procurement process, and is willing to take a chance on a startup. They prove the value, get a case study, then use that to approach larger institutions and eventually government.

Your go-to-market would probably look like:

**Year 1** — target Algerian fintechs and private banks for KYC document verification. Fast onboarding, real pain, willingness to adopt new tech.

**Year 2** — expand to insurance, healthcare, legal sector.

**Year 3** — approach government digitalization programs with credibility and proven technology.

---

### Google Document AI

OCR, Image Recognition, NLP, Entity extraction

```
     Unstructured content    ->    structured data
	  (documents, forms,...)        ()
```

structured form parser, OCR, ....
### AWS Textract

