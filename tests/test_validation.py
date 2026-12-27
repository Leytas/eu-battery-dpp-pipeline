import pytest
from pydantic import ValidationError
from src.extract import extract_battery_fields
from src.schema import BatteryDPP

def test_valid_pdf_passes():
    raw = extract_battery_fields("data/supplier_valid.pdf")
    dpp = BatteryDPP(**raw)
    assert dpp.unique_battery_id == "EU-BAT-2027-000142"

def test_broken_pdf_fails():
    raw = extract_battery_fields("data/supplier_broken.pdf")
    with pytest.raises(ValidationError):
        BatteryDPP(**raw)
