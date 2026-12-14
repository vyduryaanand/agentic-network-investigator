
import json
from pathlib import Path
from datetime import datetime


PROJECT_ROOT = Path(__file__).resolve().parent.parent

REPORTS_FOLDER = PROJECT_ROOT / "reports"


def generate_investigation_report(result):

    REPORTS_FOLDER.mkdir(exist_ok=True)

    incident = result["incident"]
    analysis = result["analysis"]
    recommendation = result["recommendation"]

    report = {
        "report_generated_at": datetime.now().astimezone().isoformat(),

        "incident": {
            "incident_id": incident["id"],
            "description": incident["description"],
            "source_vlan": incident["source_vlan"],
            "destination_vlan": incident["destination_vlan"]
        },

        "investigation": {
            "investigation_cycles": result["investigation_count"],
            "diagnostic_tools_executed": [
                item["tool"] for item in result["evidence"]
            ],
            "collected_evidence": result["evidence"]
        },

        "root_cause_analysis": {
            "probable_root_cause": analysis["probable_root_cause"],
            "confidence": analysis["confidence"],
            "supporting_evidence": analysis["evidence"]
        },

        "recommendation": recommendation
    }

    report_file = (
        REPORTS_FOLDER / f"{incident['id']}_report.json"
    )

    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nINVESTIGATION REPORT GENERATED")
    print("=" * 55)
    print("Report location:", report_file)

    return report


if __name__ == "__main__":
    print("Report Generator module is ready.")
