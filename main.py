
import json
from pathlib import Path

from agents.researcher import ResearcherAgent


PROJECT_ROOT = Path(__file__).resolve().parent

NETWORK_STATE_FILE = (
    PROJECT_ROOT / "simulator" / "network_state.json"
)


def load_incident():

    with open(NETWORK_STATE_FILE, "r", encoding="utf-8") as file:
        network_data = json.load(file)

    return network_data["incident"]


def main():

    print("\n" + "=" * 60)
    print("AGENTIC NETWORK TROUBLESHOOTING ASSISTANT")
    print("=" * 60)

    # 1. Load incident
    incident = load_incident()

    print("\nIncident ID:", incident["id"])

    # 2. Initialize Researcher
    researcher = ResearcherAgent()

    # 3. Investigate network
    evidence = researcher.investigate(incident)

    # 4. Analyze root cause
    analysis = researcher.analyze_root_cause(incident)

    # 5. Recommend solution
    recommendation = researcher.recommend_solution(analysis)

    # 6. Final report
    print("\n" + "=" * 60)
    print("FINAL RESEARCHER INVESTIGATION REPORT")
    print("=" * 60)

    print("Incident ID:", incident["id"])

    print("Diagnostic Tools Executed:", len(evidence))

    print("\nProbable Root Cause:")
    print(analysis["probable_root_cause"])

    print("\nConfidence:")
    print(analysis["confidence"])

    print("\nRecommended Action:")
    print(recommendation["action"])

    print("\nDevice:")
    print(recommendation["device"])

    print("\nVerification Steps:")

    for step in recommendation["verification_steps"]:
        print("-", step)

    print("\nINVESTIGATION FINISHED")


if __name__ == "__main__":
    main()

