
# Agentic Network Investigator

## 1. Project Overview

The Agentic Network Investigator is a Python-based prototype designed to investigate network connectivity issues using diagnostic tools, network knowledge retrieval, and a LangGraph workflow.

The project focuses on Researcher Agent functionality. It collects network evidence, analyzes possible root causes, recommends corrective actions, and generates a structured JSON investigation report.

## 2. Problem Statement

Employees in VLAN 10 are unable to access application servers in VLAN 20.

The simulated network contains:
- Cisco Catalyst Switch (SW1)
- Cisco ISR Router (R1)
- VLAN 10 and VLAN 20
- Router-on-a-stick inter-VLAN routing

The simulated fault is that VLAN 20 is missing from the allowed VLAN list on the switch trunk.

## 3. Technologies Used

- Python
- LangChain
- LangGraph
- JSON
- Pytest
- Mock LLM
- VS Code

## 4. Project Architecture

The Researcher Agent uses the following workflow:

1. Load incident information.
2. Collect network device inventory.
3. Test VLAN-to-VLAN connectivity.
4. Inspect VLAN and trunk configuration.
5. Inspect router interfaces.
6. Retrieve relevant troubleshooting knowledge.
7. Analyze diagnostic evidence.
8. Decide whether additional investigation is required.
9. Recommend corrective actions.
10. Generate a JSON investigation report.

## 5. Diagnostic Tools

| Tool | Purpose |
|---|---|
| Device Inventory | Retrieves network device details |
| VLAN Trunk Diagnostics | Checks VLAN and trunk configuration |
| Router Diagnostics | Checks router interfaces |
| Connectivity Test | Simulates VLAN connectivity |
| Knowledge Retrieval | Retrieves relevant troubleshooting information |

## 6. How to Run

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Run the Researcher Agent:

```powershell
python test_researcher_graph.py
```

Run all tests:

```powershell
python -m pytest -v
```

## 7. Expected Investigation Result

Incident: INC-1001

Probable Root Cause:

VLAN 20 is missing from the allowed VLAN list on SW1 interface GigabitEthernet0/1.

Confidence: High

Recommended Action:

Update the switch trunk configuration.

Example Cisco command:

```text
switchport trunk allowed vlan add 20
```

## 8. Investigation Report

The project generates a JSON report at:

```text
reports/INC-1001_report.json
```

The report contains:
- Incident information
- Investigation cycles
- Diagnostic evidence
- Root cause analysis
- Confidence level
- Corrective action recommendations

## 9. Testing

The project currently includes four passing tests covering:

- Device inventory
- VLAN trunk diagnostics
- Root cause analysis
- Additional investigation workflow

## 10. Current Limitations

- Uses a mock LLM instead of a live language model.
- Tool selection currently follows predefined rules.
- Network devices are simulated using local JSON data.
- Knowledge retrieval uses keyword matching rather than vector-based RAG.
- Recommendations are generated but not applied to real network devices.
- Verification is planned but not yet implemented as an actual configuration-change workflow.

## 11. Future Enhancements

- Integrate a real LLM for dynamic investigation planning.
- Implement RAG using embeddings and a vector database.
- Add dynamic tool selection.
- Implement human approval workflows.
- Add configuration-change verification.
- Extend support to additional network incidents.
- Generate human-readable PDF investigation reports.

---

**Project:** Agentic Network Investigator  
**Focus:** Researcher / Network Investigator Agent  
**Status:** Working prototype
