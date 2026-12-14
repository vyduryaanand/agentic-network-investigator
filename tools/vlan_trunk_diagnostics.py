
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
NETWORK_STATE_FILE = PROJECT_ROOT / "simulator" / "network_state.json"


def diagnose_vlan_trunk(hostname):
    """
    Inspect VLAN and trunk configuration of a network switch.
    """

    with open(NETWORK_STATE_FILE, "r", encoding="utf-8") as file:
        network_data = json.load(file)

    devices = network_data.get("devices", [])

    device = next(
        (item for item in devices if item.get("hostname") == hostname),
        None
    )

    if device is None:
        return {"error": f"Device {hostname} not found"}

    results = {
        "hostname": hostname,
        "configured_vlans": device.get("vlans", []),
        "trunk_interfaces": []
    }

    for interface_name, interface_data in device.get("interfaces", {}).items():

        if interface_data.get("type") == "trunk":

            allowed_vlans = interface_data.get("allowed_vlans", [])
            configured_vlans = device.get("vlans", [])

            missing_vlans = [
                vlan for vlan in configured_vlans
                if vlan not in allowed_vlans
            ]

            results["trunk_interfaces"].append({
                "interface": interface_name,
                "status": interface_data.get("status"),
                "allowed_vlans": allowed_vlans,
                "missing_vlans": missing_vlans
            })

    return results


if __name__ == "__main__":
    result = diagnose_vlan_trunk("SW1")

    print("\nVLAN AND TRUNK DIAGNOSTICS")
    print("=" * 45)

    print(json.dumps(result, indent=4))
