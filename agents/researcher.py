
from tools.tool_registry import execute_tool
from config import get_llm


class ResearcherAgent:

    def __init__(self):
        self.llm = get_llm()
        self.investigation_history = []

    # STEP 1: ADAPTIVE INVESTIGATION

    def investigate(self, incident):

        print("\nRESEARCHER AGENT STARTED")
        print("=" * 55)

        print("\nIncident:", incident["description"])

        response = self.llm.invoke(
            f"Create an investigation plan for: {incident['description']}"
        )

        print("\nInvestigation Plan:")
        print(response.content)

        # Temporary rule-based tool selection.
        # A real LLM planner can replace these rules later.
        diagnostic_steps = [
            ("device_inventory", {}),
            (
                "connectivity_test",
                {
                    "source_vlan": incident["source_vlan"],
                    "destination_vlan": incident["destination_vlan"]
                }
            ),
            (
                "vlan_trunk_diagnostics",
                {"hostname": "SW1"}
            ),
            (
                "router_diagnostics",
                {"hostname": "R1"}
            ),
            (
                "knowledge_retrieval",
                {
                    "query": "VLAN trunk inter VLAN communication failure"
                }
            )
        ]

        for tool_name, arguments in diagnostic_steps:

            print(f"\nSelected tool: {tool_name}")

            result = execute_tool(tool_name, **arguments)

            self.investigation_history.append({
                "tool": tool_name,
                "result": result
            })

            print("Observation:")
            print(result)

        print("\nINVESTIGATION COMPLETED")

        return self.investigation_history

    # STEP 2: ROOT CAUSE ANALYSIS

    def analyze_root_cause(self, incident):

        print("\nROOT CAUSE ANALYSIS")
        print("=" * 55)

        evidence = {
            item["tool"]: item["result"]
            for item in self.investigation_history
        }

        vlan_result = evidence.get(
            "vlan_trunk_diagnostics", {}
        )

        router_result = evidence.get(
            "router_diagnostics", {}
        )

        connectivity_result = evidence.get(
            "connectivity_test", {}
        )

        probable_causes = []

        # Check missing VLANs on trunk
        for trunk in vlan_result.get("trunk_interfaces", []):

            missing_vlans = trunk.get("missing_vlans", [])

            if incident["destination_vlan"] in missing_vlans:

                probable_causes.append(
                    f"VLAN {incident['destination_vlan']} is missing "
                    f"from the allowed VLAN list on "
                    f"{vlan_result['hostname']} "
                    f"interface {trunk['interface']}."
                )

        # Check router interfaces
        for interface in router_result.get("interfaces", []):

            if interface.get("status") != "up":

                probable_causes.append(
                    f"Router interface {interface['interface']} "
                    "is not operational."
                )

        # Determine conclusion
        if (
            probable_causes
            and connectivity_result.get("reachable") is False
        ):

            root_cause = probable_causes[0]
            confidence = "High"

        else:

            root_cause = (
                "No confirmed root cause found. "
                "Further investigation is required."
            )
            confidence = "Low"

        analysis = {
            "incident_id": incident["id"],
            "probable_root_cause": root_cause,
            "confidence": confidence,
            "evidence": probable_causes
        }

        print("\nProbable Root Cause:")
        print(root_cause)

        print("Confidence:", confidence)

        return analysis

    # STEP 3: CORRECTIVE ACTION RECOMMENDATION

    def recommend_solution(self, analysis):

        print("\nCORRECTIVE ACTION RECOMMENDATION")
        print("=" * 55)

        root_cause = analysis["probable_root_cause"]

        if "missing from the allowed VLAN list" in root_cause:

            recommendation = {
                "action": "Update the switch trunk configuration.",
                "device": "SW1",
                "interface": "GigabitEthernet0/1",
                "example_command": (
                    "switchport trunk allowed vlan add 20"
                ),
                "verification_steps": [
                    "Check the trunk allowed VLAN list.",
                    "Confirm VLAN 20 is permitted.",
                    "Test connectivity between VLAN 10 and VLAN 20.",
                    "Verify application server accessibility."
                ]
            }

        else:

            recommendation = {
                "action": "Further investigation required.",
                "device": "Unknown",
                "interface": "Unknown",
                "example_command": "None",
                "verification_steps": [
                    "Collect additional diagnostic information.",
                    "Review device configurations.",
                    "Repeat connectivity tests."
                ]
            }

        print("\nRecommended Action:")
        print(recommendation["action"])

        print("\nDevice:", recommendation["device"])
        print("Interface:", recommendation["interface"])

        print("\nExample Configuration Command:")
        print(recommendation["example_command"])

        print("\nVerification Plan:")

        for step in recommendation["verification_steps"]:
            print("-", step)

        return recommendation

