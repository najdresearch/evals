"""Score Hami PII v1 JSONL. Requires Python 3.10+."""

import json
import sys
from collections import Counter
from pathlib import Path


def read(path):
    rows = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        key = row["id"]
        if not isinstance(key, str) or not key or key in rows:
            raise ValueError("Invalid or duplicate ID")
        rows[key] = row
    if not rows:
        raise ValueError("Empty file")
    return rows


def positions(text, spans):
    if not isinstance(spans, list):
        raise ValueError("Expected spans array")
    for span in spans:
        a, b = span["start"], span["end"]
        if type(a) is not int or type(b) is not int or not 0 <= a < b <= len(text):
            raise ValueError("Invalid span")
        yield {i for i in range(a, b) if not text[i].isspace()}


def measure(text, gold, predictions):
    entities = list(positions(text, gold))
    if not all(entities):
        raise ValueError("Empty gold entity")
    target = set().union(*entities)
    mask = set().union(*positions(text, predictions))
    missing = target - mask
    return Counter(
        n=1,
        positive=int(bool(target)),
        clean=int(not target),
        miss=int(bool(missing)),
        alarm=int(not target and bool(mask)),
        gold=len(target),
        predicted=len(mask),
        exposed=len(missing),
        fp=len(mask - target),
        entities=len(entities),
        incomplete=sum(bool(e - mask) for e in entities),
    )


def metrics(c):
    def rate(a, b):
        return round(a / b, 8) if b else None

    hits = c["gold"] - c["exposed"]
    return dict(
        fully_covered=rate(c["positive"] - c["miss"], c["positive"]),
        clean_accuracy=rate(c["clean"] - c["alarm"], c["clean"]),
        character_recall=rate(hits, c["gold"]),
        leakage=rate(c["miss"], c["positive"]),
        clean_alarm=rate(c["alarm"], c["clean"]),
        precision=rate(hits, c["predicted"]),
        f1=rate(2 * hits, c["gold"] + c["predicted"]),
        entity_coverage=rate(c["entities"] - c["incomplete"], c["entities"]),
    )


def evaluate(rows, output):
    if rows.keys() != output.keys():
        raise ValueError("Missing or unexpected predictions")
    counts = Counter()
    for key, row in rows.items():
        counts.update(measure(row["text"], row["spans"], output[key]["spans"]))
    return {**counts, **metrics(counts)}


if __name__ == "__main__":
    rows = read(sys.argv[1])
    output = (
        read(sys.argv[2])
        if len(sys.argv) == 3
        else {key: {"spans": []} for key in rows}
        if len(sys.argv) == 2
        else None
    )
    if output is None:
        raise SystemExit("python score.py DATA.jsonl [PREDICTIONS.jsonl]")
    print(json.dumps(evaluate(rows, output), indent=2))
