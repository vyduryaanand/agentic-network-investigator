
from agents import researcher_graph


def test_additional_investigation_branch(monkeypatch):

    # Simulate diagnostic tools with no identifiable fault.

    def mock_execute_tool(tool_name, **kwargs):

        if tool_name == "device_inventory":
            return [
                {"hostname": "SW1", "status": "reachable"},
                {"hostname": "R1", "status": "reachable"}
            ]

        if tool_name == "connectivity_test":
            return {
                "source_vlan": 10,
                "destination_vlan": 20,
                "result": "failure",
                "reachable": False
            }

        if tool_name == "vlan_trunk_diagnostics":
            return {
                "hostname": "SW1",
                "trunk_interfaces": [
                    {
                        "interface": "GigabitEthernet0/1",
                        "status": "up",
                        "allowed_vlans": [10, 20],
                        "missing_vlans": []
                    }
                ]
            }

        if tool_name == "router_diagnostics":
            return {
                "hostname": "R1",
                "interfaces": [
                    {
                        "interface": "GigabitEthernet0/0.10",
                        "status": "up"
                    },
                    {
                        "interface": "GigabitEthernet0/0.20",
                        "status": "up"
                    }
                ]
            }

        if tool_name == "knowledge_retrieval":
            return []

        raise ValueError(f"Unexpected tool: {tool_name}")

    # Replace the real diagnostic tool executor with our mock.

    monkeypatch.setattr(
        researcher_graph,
        "execute_tool",
        mock_execute_tool
    )

    incident = {
        "id": "INC-1002",
        "description": "VLAN 10 cannot communicate with VLAN 20.",
        "source_vlan": 10,
        "destination_vlan": 20
    }

    initial_state = {
        "incident": incident,
        "evidence": [],
        "analysis": {},
        "recommendation": {},
        "investigation_count": 0
    }

    graph = researcher_graph.build_researcher_graph()

    result = graph.invoke(initial_state)

    assert result["investigation_count"] == 2

    assert (
        result["recommendation"]["action"]
        == "Unable to confirm the root cause."
    )
