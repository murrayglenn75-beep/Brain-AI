"""Deterministic synthetic showcase; independent of the private Brain-AI core."""
from collections import defaultdict
import json

# Each report is (independent source group, label, provenance verified).
CASES = (
    ("agreement", "A", (("one", "A", True), ("two", "A", True))),
    ("conflict", "B", (("one", "A", True), ("two", "B", True))),
    ("duplicates", "B", (("one", "A", True), ("one", "A", True), ("one", "A", True))),
    ("unverified", "B", (("one", "A", False), ("two", "A", False))),
    ("clean_after_filter", "B", (("one", "A", False), ("two", "B", True), ("three", "B", True))),
    ("source_disagrees", "A", (("one", "A", True), ("one", "B", True), ("two", "A", True))),
    ("missing", "A", ()),
    ("one_source", "B", (("one", "B", True),)),
)

def first_report(reports):
    return reports[0][1] if reports else None


def concordance(reports):
    groups = defaultdict(set)
    for group, label, verified in reports:
        if verified:
            groups[group].add(label)
    labels = set().union(*groups.values())
    if len(groups) < 2 or len(labels) != 1:
        return None
    return next(iter(labels))


def score(fn):
    correct = incorrect = abstained = 0
    outcomes = {}
    for case, truth, reports in CASES:
        prediction = fn(reports)
        outcomes[case] = prediction
        if prediction is None:
            abstained += 1
        elif prediction == truth:
            correct += 1
        else:
            incorrect += 1
    total = len(CASES)
    return {
        "cases": total,
        "resolved": correct + incorrect,
        "correct": correct,
        "incorrect": incorrect,
        "abstained": abstained,
        "coverage": (correct + incorrect) / total,
        "false_resolutions_per_case": incorrect / total,
        "outcomes": outcomes,
    }


def main():
    report = {"first_report": score(first_report), "concordance": score(concordance)}
    expected = {
        "agreement": "A", "conflict": None, "duplicates": None, "unverified": None,
        "clean_after_filter": "B", "source_disagrees": None, "missing": None, "one_source": None,
    }
    if report["concordance"]["outcomes"] != expected:
        raise SystemExit("Synthetic concordance regression")
    if (report["first_report"]["resolved"], report["first_report"]["incorrect"]) != (7, 4):
        raise SystemExit("Synthetic first-report regression")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
