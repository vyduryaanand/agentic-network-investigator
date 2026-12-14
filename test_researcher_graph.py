
import json
from pathlib import Path

from agents.researcher_graph import build_researcher_graph
from agents.report_generator import generate_investigation_report


PROJECT_ROOT = Path(__file__).resolve().parent
NETWORK_STATE_FILE = PROJECT_ROOT / "simulator" / "network_state.json"


def main():

    # Load incident
    with open(NETWORK_STATE_FILE, "r", encoding="utf-8") as file:
        network_data = json.load(file)

    incident = network_data["incident"]

    # Initialize graph state
    initial_state = {
        "incident": incident,
        "evidence": [],
        "analysis": {},
        "recommendation": {},
        "investigation_count": 0
    }

    # Execute LangGraph
    researcher_graph = build_researcher_graph()
    result = researcher_graph.invoke(initial_state)

    # Attach incident details for report generation
    result["incident"] = incident

    # Generate JSON investigation report
    report = generate_investigation_report(result)

    # Display final report
    print("\n" + "=" * 60)
    print("FINAL RESEARCHER INVESTIGATION REPORT")
    print("=" * 60)

    print(json.dumps(report, indent=4))


if __name__ == "__main__":
    main()


