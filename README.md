# EU Battery Digital Product Passport (DPP) Pipeline

A lightweight Python pipeline that extracts technical specifications from unstructured supplier PDF datasheets, validates them against **EU Regulation 2023/1542** (mandatory Battery Passports from **18 February 2027**), and generates a canonical JSON record with a deterministic **SHA-256 anchor** suitable for blockchain/verifiable-credential integration.

## Architecture

```mermaid
flowchart LR
    A[Supplier PDF] --> B[PyMuPDF Extractor]
    B --> C[Pydantic Validator]
    C -->|Valid| D[Canonical JSON + SHA-256 Hash]
    C -->|Invalid| E[Field-Level Error Report]
```

## Compliance Notes
* **Mandatory Feb 2027 fields:** Serial/ID, manufacturer, model, category, plant, date, weight, chemistry, capacity, voltage, and energy.
* **Phased-in / optional placeholders:** Fields like carbon footprint (pending delegated calculation act) and due diligence reports (mandatory from Aug 2028) are modeled as optional so unverified estimates are not forced into Feb 2027 records.

## Quick Start

```bash
pip install -r requirements.txt
python src/make_sample_pdf.py
python -m src.main
python -m pytest
```

## Example Output
* `data/supplier_valid.pdf` → Generates `data/supplier_valid_dpp.json` with a SHA-256 digest.
* `data/supplier_broken.pdf` → Rejected automatically with exact missing/invalid field diagnostics.
