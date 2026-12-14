
import json
from pathlib import Path


# Locate the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate the network simulator JSON file
NETWORK_STATE_FILE = PROJECT_ROOT / "simulator" / "network_state.json"


def get_device_inventory():
    """
    Retrieve the inventory of all simulated network devices.
    """

    with open(NETWORK_STATE_FILE, "r", encoding="utf-8") as file:
        network_data = json.load(file)

    devices = network_data.get("devices", [])

    inventory = []

    for device in devices:
        inventory.append({
            "hostname": device.get("hostname"),
            "type": device.get("type"),
            "management_ip": device.get("management_ip"),
            "status": device.get("status")
        })

    return inventory


if __name__ == "__main__":
    devices = get_device_inventory()

    print("\nNETWORK DEVICE INVENTORY")
    print("=" * 40)

    for device in devices:
        print(f"Hostname      : {device['hostname']}")
        print(f"Device Type   : {device['type']}")
        print(f"Management IP : {device['management_ip']}")
        print(f"Status        : {device['status']}")
        print("-" * 40)
