"""Recount public aggregates. Keep panels and language coverage separate."""

import csv
from collections import Counter, defaultdict
from pathlib import Path

from score import metrics


def report():
    totals = defaultdict(Counter)
    seen = set()
    with Path(__file__).with_name("comparison.csv").open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            group, _, language = row["slice"].split("/")
            key = (row["slice"], row["system"])
            assert key not in seen
            seen.add(key)
            counts = Counter({k: int(row[k]) for k in list(row)[3:14]})
            assert counts["gold"] - counts["exposed"] == counts["predicted"] - counts["fp"]
            assert counts["positive"] + counts["clean"] == counts["n"]
            for k, v in metrics(counts).items():
                if v is None:
                    assert not row[k]
                else:
                    assert abs(v - float(row[k])) < 0.00000002
            for lang in (language, "all"):
                totals[group, lang, row["system"]].update(counts)
    print("| Panel | Language | Detector | Messages | Leaks / positives | Character F1 |")
    print("|---|---|---|---:|---:|---:|")
    for (group, language, system), c in sorted(totals.items()):
        if language == "all" and c["n"] != {"kit": 54, "rc94": 1152}[group]:
            continue
        print(
            f"| {group} | {language} | {system} | {c['n']} | "
            f"{c['miss']} / {c['positive']} | {metrics(c)['f1']:.2%} |"
        )


if __name__ == "__main__":
    report()
