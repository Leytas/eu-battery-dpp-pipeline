import json
from pathlib import Path
from pydantic import ValidationError
from src.extract import extract_battery_fields
from src.schema import BatteryDPP
from src.hash_anchor import generate_dpp_hash

def process_pdf(pdf_path: str) -> None:
    print(f"\n--- Processing: {pdf_path} ---")
    raw = extract_battery_fields(pdf_path)
    try:
        dpp = BatteryDPP(**raw)
        dpp_hash = generate_dpp_hash(dpp)
        output = {
            "dpp_record": dpp.model_dump(mode="json"),
            "sha256_anchor": dpp_hash,
        }
        out_path = Path("data") / f"{Path(pdf_path).stem}_dpp.json"
        out_path.write_text(json.dumps(output, indent=2), encoding="utf-8")
        print(f"VALID -> Saved to {out_path}")
        print(f"SHA-256 Anchor: {dpp_hash}")
    except ValidationError as e:
        print("VALIDATION FAILED (non-compliant supplier data):")
        for err in e.errors():
            print(f"  - {err['loc'][0]}: {err['msg']}")

if __name__ == "__main__":
    process_pdf("data/supplier_valid.pdf")
    process_pdf("data/supplier_broken.pdf")
