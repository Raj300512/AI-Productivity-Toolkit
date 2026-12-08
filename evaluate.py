"""Score saved responses against fixed test inputs; no AI service is called."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATEGORIES = {"billing", "technical", "general"}
PRIORITIES = {"high", "normal"}


def score_response(raw, expected):
    try:
        obj = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        return False, False, False
    if not isinstance(obj, dict):
        return False, False, False
    cat = obj.get("category")
    priority = obj.get("priority")
    valid = (set(obj) == {"category", "priority"}
             and isinstance(cat, str) and cat in CATEGORIES
             and isinstance(priority, str) and priority in PRIORITIES)
    return valid, cat == expected["category"], priority == expected["priority"]


def main():
    tests = json.loads((ROOT / "evaluation/test_inputs.json").read_text(encoding="utf-8"))
    outputs = json.loads((ROOT / "evaluation/sample_outputs.json").read_text(encoding="utf-8"))
    print("Version | Valid schema | Category correct | Priority correct | All checks")
    for version, responses in outputs.items():
        scores = [score_response(responses.get(t["id"], ""), t["expected"]) for t in tests]
        counts = [sum(row[i] for row in scores) for i in range(3)]
        counts.append(sum(all(row) for row in scores))
        print(version + " | " + " | ".join(f"{n}/{len(tests)}" for n in counts))


if __name__ == "__main__":
    main()
