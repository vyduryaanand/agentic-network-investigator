
from agents.researcher import ResearcherAgent
from tools.tool_registry import execute_tool


def test_device_inventory():

    result = execute_tool("device_inventory")

    hostnames = [device["hostname"] for device in result]

    assert "SW1" in hostnames
    assert "R1" in hostnames


def test_vlan_trunk_diagnostics():

    result = execute_tool(
        "vlan_trunk_diagnostics",
        hostname="SW1"
    )

    trunk = result["trunk_interfaces"][0]

    assert 20 in trunk["missing_vlans"]


def test_researcher_root_cause():

    incident = {
        "id": "INC-1001",
        "description": (
            "Employees in VLAN 10 cannot access "
            "application servers in VLAN 20."
        ),
        "source_vlan": 10,
        "destination_vlan": 20
    }

    researcher = ResearcherAgent()

    researcher.investigate(incident)

    analysis = researcher.analyze_root_cause(incident)

    assert "VLAN 20" in analysis["probable_root_cause"]
    assert analysis["confidence"] == "High"
