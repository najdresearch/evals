"""Build the pinned, offline-scoreable PII development comparison."""

import hashlib
import json
import subprocess
import tempfile
import urllib.request
from pathlib import Path

from score import evaluate, read

REV = "a6442bbae11dfa7a8e0a424015c7a397f3ad33b0"
URL = f"https://huggingface.co/datasets/najdresearch/pii/resolve/{REV}/dev.jsonl"
SHA = "bcea96619d1717768d3fa6778ca4cda8bb833b104c27d442c10b9609d25d731c"


def report(rows, predictions):
    def subset(part):
        return evaluate(part, {key: predictions[key] for key in part})

    return {
        "all": evaluate(rows, predictions),
        **{
            field: {
                name: subset({k: r for k, r in rows.items() if r[field] == name})
                for name in sorted({r[field] for r in rows.values()})
            }
            for field in ("language", "sector")
        },
    }


def main():
    sdk = json.loads(Path("node_modules/@najdresearch/hami/package.json").read_text())
    if sdk["version"] != "2026.12.31":
        raise ValueError("Run npm ci --ignore-scripts first")
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "dev.jsonl"
        with urllib.request.urlopen(URL, timeout=30) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != SHA:
            raise ValueError("Dataset hash mismatch")
        path.write_bytes(data)
        rows = read(path)
        inputs = path.with_name("inputs.jsonl")
        inputs.write_text(
            "".join(json.dumps({"id": k, "text": r["text"]}) + "\n" for k, r in rows.items())
        )
        results = {}
        for name, flags in [("Hami Model", []), ("Hami Sans", ["--font"])]:
            output = subprocess.check_output(["node", "predict.mjs", inputs, *flags])
            pred = path.with_name("pred.jsonl")
            pred.write_bytes(output)
            results[name] = report(rows, read(pred))
        print(
            json.dumps(
                dict(dataset=URL, sha256=SHA, sdk=sdk["version"], split="dev", results=results),
                indent=2,
            )
        )


if __name__ == "__main__":
    main()
