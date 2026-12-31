# Hami PII benchmark v1

[Data and annotation guide](https://github.com/najdresearch/datasets/tree/main/examples/hami-pii)

## Run the development benchmark

Use Python 3.10+ and Node.js 20.6+ in a temporary copy of this directory. The scorer has no dependencies. It uses an empty prediction baseline if no output file is provided.

```sh
curl -fsSL https://huggingface.co/datasets/najdresearch/hami-pii/resolve/v1.0-1231/dev.jsonl -o dev.jsonl
echo 'bcea96619d1717768d3fa6778ca4cda8bb833b104c27d442c10b9609d25d731c  dev.jsonl' | shasum -a 256 -c -
python3 -m unittest
python3 score.py dev.jsonl
npm install --ignore-scripts --no-save @najdresearch/hami@2026.12.31
node predict.mjs dev.jsonl > model.jsonl
node predict.mjs dev.jsonl --font > font.jsonl
python3 score.py dev.jsonl model.jsonl
python3 score.py dev.jsonl font.jsonl
```

## Contract and baseline

Read one JSON object per line with a unique string id, text and gold spans. Return exactly one object per id with a spans array. For example, `{"id":"demo","spans":[{"start":0,"end":3}]}` marks the first three Unicode code points. End offsets are exclusive. Do not normalize. Convert JavaScript UTF-16 indices as in predict.mjs. Empty spans arrays mean abstention. Invalid ranges, duplicate or mismatched IDs fail the run. Types are ignored in this coverage task.

Count unique non-whitespace characters inside spans. A positive message leaks if any gold character is visible. A clean alarm is a clean message with a non-whitespace prediction. Entity coverage requires all gold characters in each occurrence. Precision and F1 use pooled character counts. Undefined rates are null. The empty baseline leaks all 36 positive messages and alarms on none of 18 clean controls.

## Evaluation protocol

Record the exact detector version, mode, latency, cost, number of invalid outputs and any retries. For the local SDK, run one pass without prompts or network inference. Report clean alarms separately from leakage. Do not infer production performance from these development cases.

## Uncertainty and stop rule

Treat the family as the sampling unit. Bootstrap whole families together across languages for paired comparisons. With only 18 families, a change in one family can affect three messages. Use a separate, independently annotated held-out split excluding every public family and near duplicate. Freeze the detector, split and scoring before a single final run. Stop on invalid predictions or any newly exposed gold characters or clean alarms against the frozen baseline. Retire a viewed holdout. No sealed inputs or holdout scores are included.
