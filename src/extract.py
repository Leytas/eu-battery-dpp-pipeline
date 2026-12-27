import re
import pymupdf

def extract_battery_fields(pdf_path: str) -> dict:
    """Extract raw key-value fields from an unstructured supplier datasheet PDF."""
    doc = pymupdf.open(pdf_path)
    full_text = "\n".join(page.get_text("text") for page in doc)

    def find(pattern: str, default=None):
        match = re.search(pattern, full_text, re.IGNORECASE)
        return match.group(1).strip() if match else default

    def find_float(pattern: str):
        val = find(pattern)
        return float(val) if val is not None else None

    return {
        "unique_battery_id": find(r"Serial\s*/\s*ID[:\s]+([A-Z0-9\-]+)"),
        "manufacturer_name": find(r"Manufacturer[:\s]+(.+)"),
        "battery_model": find(r"Model[:\s]+([A-Z0-9\-]+)"),
        "category": find(r"Category[:\s]+(EV|LMT|Industrial >2kWh)"),
        "manufacturing_place": find(r"Plant[:\s]+(.+)"),
        "manufacturing_date": find(r"Date[:\s]+(\d{4}-\d{2}-\d{2})"),
        "weight_kg": find_float(r"Weight[:\s]+(-?[\d.]+)\s*kg"),
        "chemistry": find(r"Chemistry[:\s]+([A-Za-z0-9]+)"),
        "rated_capacity_ah": find_float(r"Capacity[:\s]+(-?[\d.]+)\s*Ah"),
        "nominal_voltage_v": find_float(r"Voltage[:\s]+(-?[\d.]+)\s*V"),
        "rated_energy_kwh": find_float(r"Energy[:\s]+(-?[\d.]+)\s*kWh"),
    }
