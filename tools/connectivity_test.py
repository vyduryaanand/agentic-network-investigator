
import json
from pathlib import Path

# Prevent pytest from collecting this production module.
__test__ = False

PROJECT_ROOT = Path(__file__).resolve().parent.parent
NETWORK_STATE_FILE = PROJECT_ROOT / "simulator" / "network_state.json"


def test_connectivity(source_vlan, destination_vlan):
    """
    Simulate connectivity testing between two VLANs.
    """
    with open(NETWORK_STATE_FILE, "r", encoding="utf-8") as file:
        network_data = json.load(file)

    connectivity = network_data.get("connectivity", {})
    key = f"vlan{source_vlan}_to_vlan{destination_vlan}"
    result = connectivity.get(key, "unknown")

    return {
        "source_vlan": source_vlan,
        "destination_vlan": destination_vlan,
        "result": result,
        "reachable": result == "success"
    }


if __name__ == "__main__":
    result = test_connectivity(10, 20)
    print("\nCONNECTIVITY TEST RESULTS")
    print("=" * 40)
    print(json.dumps(result, indent=4))
