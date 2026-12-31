# Hami PII benchmark v1

[Data and annotation guide](https://github.com/najdresearch/datasets/tree/main/examples/hami-pii) · [Aggregate comparison](results.md) · [Counts](comparison.csv)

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
python3 report.py
```

## Contract and baseline

Read one JSON object per line with a unique string id, text and gold spans. Return exactly one object per id with a spans array. For example, `{"id":"demo","spans":[{"start":0,"end":3}]}` marks the first three Unicode code points. End offsets are exclusive. Do not normalize. Convert JavaScript UTF-16 indices as in predict.mjs. Empty spans arrays mean abstention. Invalid ranges, duplicate or mismatched IDs fail the run. Types are ignored in this coverage task.

Count unique non-whitespace characters inside spans. A positive message leaks if any gold character is visible. A clean alarm is a clean message with a non-whitespace prediction. Entity coverage requires all gold characters in each occurrence. Precision and F1 use pooled character counts. Undefined rates are null. The empty baseline leaks all 36 positive messages and alarms on none of 18 clean controls.

## Local rerun of v1.0-1231

| SDK mode | Leaks | Clean alarms | Character F1 | Fully covered entities |
|---|---:|---:|---:|---:|
| Hami Model | 0/36 | 0/18 | 99.83% | 60/60 |
| Hami Sans compatibility font | 19/36 | 6/18 | 76.86% | 39/60 |

One local pass per input, no prompts or external inference, no abstention retries or invalid outputs. No provider cost. Latency and hardware cost were not measured. Two extra characters were masked by Hami Model. These examples have been seen in development. They do not establish zero leakage on new messages.

## Historical comparisons

The CSV preserves counts for 74 detector and slice combinations from the Hami reference v2 audit. Run report.py to validate them and regenerate results.md. Compare the same language, source and edition only. The full-panel rows exclude detectors without complete coverage. The audit used Hami Model RC93 WebAssembly (SHA-256 prefix 9de32a3f), a typed research font (07b212ae) via HarfBuzz and Cloaked with calt and ss01. Other detector counts are archived, with exact revisions unavailable in this export. The public npm font (2de7814b) is distinct. Agreement on the small kit does not transfer the historical font scores to that build.

The kit comprises 18 related families in three languages. RC94 is a previously evaluated transfer panel of 1,152 positive messages across six strata. Clean false positives cannot be estimated there. Historical data may overlap training. The CSV contains aggregate research results only. See the data inventory for attribution and restrictions, including PIIMB noncommercial terms. No independent human review is claimed.

## Uncertainty and stop rule

Treat the family as the sampling unit. Bootstrap whole families together across languages for paired comparisons. With only 18 families, a change in one family can affect three messages. Use a separate, independently annotated held-out split excluding every public family and near duplicate. Freeze the detector, split and scoring before a single final run. Stop on invalid predictions or any newly exposed gold characters or clean alarms against the frozen baseline. Retire a viewed holdout. No sealed inputs or holdout scores are included.
