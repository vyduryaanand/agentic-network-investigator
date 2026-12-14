
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
NETWORK_STATE_FILE = PROJECT_ROOT / "simulator" / "network_state.json"


def diagnose_router(hostname):
    """
    Inspect router interface status and VLAN encapsulation.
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

    if device.get("type") != "Cisco ISR Router":
        return {"error": f"{hostname} is not a Cisco ISR Router"}

    results = {
        "hostname": hostname,
        "device_status": device.get("status"),
        "interfaces": []
    }

    for interface_name, interface_data in device.get("interfaces", {}).items():

        results["interfaces"].append({
            "interface": interface_name,
            "status": interface_data.get("status"),
            "encapsulation": interface_data.get("encapsulation"),
            "vlan": interface_data.get("vlan"),
            "ip_address": interface_data.get("ip_address")
        })

    return results


if __name__ == "__main__":
    result = diagnose_router("R1")

    print("\nROUTER AND INTERFACE DIAGNOSTICS")
    print("=" * 45)

    print(json.dumps(result, indent=4))
