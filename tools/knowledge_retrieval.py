
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_FILE = PROJECT_ROOT / "knowledge_base" / "network_troubleshooting.txt"


def retrieve_network_knowledge(query):
    """
    Retrieve relevant knowledge using simple keyword matching.
    """

    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
        content = file.read()

    sections = content.split("TOPIC:")

    query_words = set(query.lower().split())
    results = []

    for section in sections:
        if not section.strip():
            continue

        section_words = set(section.lower().split())
        matched_words = query_words.intersection(section_words)

        if matched_words:
            results.append({
                "content": section.strip(),
                "matched_keywords": sorted(matched_words)
            })

    return results


if __name__ == "__main__":
    query = "VLAN trunk allowed VLAN communication failure"

    results = retrieve_network_knowledge(query)

    print("\nNETWORK KNOWLEDGE RETRIEVAL")
    print("=" * 45)

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}:")
        print(result["content"])
        print("Matched keywords:", result["matched_keywords"])

