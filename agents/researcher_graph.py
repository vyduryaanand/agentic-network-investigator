
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from tools.tool_registry import execute_tool


# STEP 1: DEFINE SHARED GRAPH STATE

class ResearcherState(TypedDict):
    incident: dict
    evidence: list
    analysis: dict
    recommendation: dict
    investigation_count: int


# STEP 2: INITIAL INVESTIGATION

def investigation_node(state: ResearcherState):

    incident = state["incident"]

    print("\nINITIAL INVESTIGATION")
    print("=" * 55)

    diagnostic_steps = [
        ("device_inventory", {}),
        (
            "connectivity_test",
            {
                "source_vlan": incident["source_vlan"],
                "destination_vlan": incident["destination_vlan"]
            }
        ),
        ("vlan_trunk_diagnostics", {"hostname": "SW1"}),
        ("router_diagnostics", {"hostname": "R1"}),
        (
            "knowledge_retrieval",
            {
                "query": "VLAN trunk inter VLAN communication failure"
            }
        )
    ]

    evidence = []

    for tool_name, arguments in diagnostic_steps:

        print(f"\nExecuting: {tool_name}")

        result = execute_tool(tool_name, **arguments)

        evidence.append({
            "tool": tool_name,
            "result": result
        })

        print("Result:", result)

    return {
        "evidence": evidence,
        "investigation_count": 1
    }


# STEP 3: ROOT CAUSE ANALYSIS

def root_cause_node(state: ResearcherState):

    print("\nROOT CAUSE ANALYSIS")
    print("=" * 55)

    incident = state["incident"]

    evidence = {
        item["tool"]: item["result"]
        for item in state["evidence"]
    }

    vlan_result = evidence.get("vlan_trunk_diagnostics", {})
    connectivity_result = evidence.get("connectivity_test", {})
    router_result = evidence.get("router_diagnostics", {})

    probable_causes = []

    for trunk in vlan_result.get("trunk_interfaces", []):

        if (
            incident["destination_vlan"]
            in trunk.get("missing_vlans", [])
            and trunk.get("status") == "up"
        ):

            probable_causes.append(
                f"VLAN {incident['destination_vlan']} is missing "
                f"from the allowed VLAN list on "
                f"{vlan_result['hostname']} interface "
                f"{trunk['interface']}."
            )

    for interface in router_result.get("interfaces", []):

        if interface.get("status") != "up":

            probable_causes.append(
                f"Router interface {interface['interface']} "
                "is not operational."
            )

    if (
        probable_causes
        and not connectivity_result.get("reachable", False)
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

    print("\nProbable root cause:", root_cause)
    print("Confidence:", confidence)

    return {"analysis": analysis}


# STEP 4: DECIDE NEXT ACTION

def decide_next_step(state: ResearcherState):

    analysis = state["analysis"]

    if (
        analysis.get("confidence") == "High"
        and analysis.get("evidence")
    ):

        print("\nDECISION: ROOT CAUSE IDENTIFIED")

        return "recommendation"

    if state["investigation_count"] < 2:

        print("\nDECISION: MORE INVESTIGATION REQUIRED")

        return "additional_investigation"

    print("\nDECISION: INVESTIGATION LIMIT REACHED")

    return "further_investigation"


# STEP 5: ADDITIONAL INVESTIGATION

def additional_investigation_node(state: ResearcherState):

    incident = state["incident"]

    print("\nADDITIONAL INVESTIGATION")
    print("=" * 55)

    # Repeat the connectivity test and inspect router status.

    connectivity = execute_tool(
        "connectivity_test",
        source_vlan=incident["source_vlan"],
        destination_vlan=incident["destination_vlan"]
    )

    router = execute_tool(
        "router_diagnostics",
        hostname="R1"
    )

    additional_evidence = [
        {
            "tool": "additional_connectivity_test",
            "result": connectivity
        },
        {
            "tool": "additional_router_diagnostics",
            "result": router
        }
    ]

    for item in additional_evidence:

        print(f"\nExecuting: {item['tool']}")
        print("Result:", item["result"])

    return {
        "evidence": state["evidence"] + additional_evidence,
        "investigation_count": state["investigation_count"] + 1
    }


# STEP 6: RECOMMENDATION NODE

def recommendation_node(state: ResearcherState):

    print("\nRECOMMENDATION NODE")
    print("=" * 55)

    root_cause = state["analysis"]["probable_root_cause"]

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
                "Test connectivity between VLAN 10 and VLAN 20."
            ]
        }

    else:

        recommendation = {
            "action": "Further investigation required.",
            "device": "Unknown",
            "interface": "Unknown",
            "example_command": "None",
            "verification_steps": []
        }

    print("Recommended action:", recommendation["action"])

    return {"recommendation": recommendation}


# STEP 7: FURTHER INVESTIGATION RESULT

def further_investigation_node(state: ResearcherState):

    print("\nFURTHER INVESTIGATION RESULT")
    print("=" * 55)

    recommendation = {
        "action": "Unable to confirm the root cause.",
        "device": "Unknown",
        "interface": "Unknown",
        "example_command": "None",
        "message": (
            "Additional diagnostics were performed, but "
            "the available evidence remains insufficient."
        )
    }

    print(recommendation["message"])

    return {"recommendation": recommendation}


# STEP 8: BUILD LANGGRAPH WORKFLOW

def build_researcher_graph():

    graph = StateGraph(ResearcherState)

    graph.add_node("investigation", investigation_node)
    graph.add_node("root_cause_analysis", root_cause_node)
    graph.add_node(
        "additional_investigation",
        additional_investigation_node
    )
    graph.add_node("recommendation", recommendation_node)
    graph.add_node(
        "further_investigation",
        further_investigation_node
    )

    graph.add_edge(START, "investigation")

    graph.add_edge(
        "investigation",
        "root_cause_analysis"
    )

    graph.add_conditional_edges(
        "root_cause_analysis",
        decide_next_step,
        {
            "recommendation": "recommendation",
            "additional_investigation": "additional_investigation",
            "further_investigation": "further_investigation"
        }
    )

    # Feedback loop: additional evidence goes back to analysis.

    graph.add_edge(
        "additional_investigation",
        "root_cause_analysis"
    )

    graph.add_edge("recommendation", END)
    graph.add_edge("further_investigation", END)

    return graph.compile()

