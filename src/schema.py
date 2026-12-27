from datetime import date
from typing import Literal, Optional
from pydantic import BaseModel, Field

class BatteryDPP(BaseModel):
    unique_battery_id: str = Field(..., description="Item-level identifier for QR code")
    manufacturer_name: str
    battery_model: str
    category: Literal["EV", "LMT", "Industrial >2kWh"]
    manufacturing_place: str
    manufacturing_date: date
    weight_kg: float = Field(..., gt=0)

    chemistry: str = Field(..., description="e.g., NMC811, LFP")
    rated_capacity_ah: float = Field(..., gt=0)
    nominal_voltage_v: float = Field(..., gt=0)
    rated_energy_kwh: float = Field(..., gt=0)
    hazardous_substances: list[str] = Field(default_factory=list)

    carbon_footprint_kg_co2e: Optional[float] = Field(
        default=None,
        description="Pending delegated calculation act; optional/not required Feb 2027"
    )
    due_diligence_report_url: Optional[str] = Field(
        default=None,
        description="Mandatory from Aug 2028 per guidance v5"
    )
