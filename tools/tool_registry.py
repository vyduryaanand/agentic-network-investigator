
from tools.device_inventory import get_device_inventory
from tools.vlan_trunk_diagnostics import diagnose_vlan_trunk
from tools.router_diagnostics import diagnose_router
from tools.connectivity_test import test_connectivity
from tools.knowledge_retrieval import retrieve_network_knowledge


# Central registry of all available tools
TOOL_REGISTRY = {

    "device_inventory": get_device_inventory,

    "vlan_trunk_diagnostics": diagnose_vlan_trunk,

    "router_diagnostics": diagnose_router,

    "connectivity_test": test_connectivity,

    "knowledge_retrieval": retrieve_network_knowledge
}


def execute_tool(tool_name, **kwargs):
    """
    Execute a diagnostic tool dynamically using its registered name.
    """

    tool = TOOL_REGISTRY.get(tool_name)

    if tool is None:
        return {
            "error": f"Tool '{tool_name}' is not available."
        }

    try:
        return tool(**kwargs)

    except TypeError as error:
        return {
            "error": f"Invalid arguments for '{tool_name}': {error}"
        }


def get_available_tools():
    """
    Return the names of all registered diagnostic tools.
    """

    return list(TOOL_REGISTRY.keys())


if __name__ == "__main__":

    print("\nAVAILABLE RESEARCHER TOOLS")
    print("=" * 40)

    for tool_name in get_available_tools():
        print(f"- {tool_name}")

    print("\nTESTING DYNAMIC TOOL EXECUTION")
    print("=" * 40)

    result = execute_tool("device_inventory")

    print(result)
