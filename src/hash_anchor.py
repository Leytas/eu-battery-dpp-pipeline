import hashlib
import json
from src.schema import BatteryDPP

def generate_dpp_hash(dpp: BatteryDPP) -> str:
    """Return a deterministic SHA-256 hash suitable for blockchain anchoring."""
    canonical_json = json.dumps(
        dpp.model_dump(mode="json"),
        sort_keys=True,
        separators=(",", ":")
    )
    return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()
