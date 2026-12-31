# PII detection · Najd Evals

[Dataset](https://huggingface.co/datasets/najdresearch/pii) · [Build and annotation guide](https://github.com/najdresearch/datasets/tree/55b31bc/examples/hami-pii) · [Results](results.json)

[Hami Model evaluation preview 1](preview-1/) contains the current preview artifact fingerprints and aggregate regression counts.

## Reproduce both detectors

From this directory use Python 3.10+ and Node 20.6+. The runner verifies the dataset SHA-256, strips labels before inference and scores each detector on identical inputs.

```sh
npm ci --ignore-scripts
python3 -m unittest
python3 run.py > report.json
diff -u results.json report.json
```

| SDK detector | Fully covered | Clean messages left alone | Entities covered |
|---|---:|---:|---:|
| Hami Model | 36/36 | 18/18 | 60/60 |
| Hami Sans | 17/36 | 12/18 | 39/60 |

These are development checks on 18 related families. The report includes separate language and sector counts. Full coverage is one minus leakage. Clean accuracy is one minus the clean alarm rate. Character recall is the covered fraction of labeled non-space characters. There were zero invalid predictions and no retries or paid calls. No generation budget or prompt applies. This run does not measure runtime performance or restoration.

## Compare your detector

```sh
curl -fsSL https://huggingface.co/datasets/najdresearch/pii/resolve/a6442bbae11dfa7a8e0a424015c7a397f3ad33b0/dev.jsonl -o dev.jsonl
echo 'bcea96619d1717768d3fa6778ca4cda8bb833b104c27d442c10b9609d25d731c  dev.jsonl' | shasum -a 256 -c -
python3 score.py dev.jsonl
python3 score.py dev.jsonl predictions.jsonl
```

For a contribution include adapter source, pinned dependencies, dataset revision, execution settings and aggregate counts. Exclude prompts, sensitive text and secrets. Reviewers should rerun the adapter before listing it.

## Earlier multi-source study

[Archived aggregate counts](panel.json) preserve the [published comparison](https://najdresearch.com/hami/#detector-comparison), including original provenance before the repository rename. Only the six test slices contribute to the 1,152-message headline. Sum counts before dividing. Supplementary slices may overlap. Missing systems were not evaluated. Artifact sizes describe different formats. These aggregates cannot reconstruct restricted inputs or establish equivalence to a new SDK run.

## Contract and baseline

Read one JSON object per line with a unique string id, text and gold spans. Return exactly one object per id with a spans array. For example, `{"id":"demo","spans":[{"start":0,"end":3}]}` marks the first three Unicode code points. End offsets are exclusive. Do not normalize. Convert JavaScript UTF-16 indices as in predict.mjs. Empty spans arrays mean abstention. Invalid ranges, duplicate or mismatched IDs fail the run. Types are ignored in this coverage task.

Count unique non-whitespace characters inside spans. A positive message leaks if any gold character is visible. A clean alarm is a clean message with a non-whitespace prediction. Entity coverage requires all gold characters in each occurrence. Precision and F1 use pooled character counts. Undefined rates are null. The empty baseline leaks all 36 positive messages and alarms on none of 18 clean controls.

## Evaluation protocol

Record the exact detector version, mode, latency, cost, number of invalid outputs and any retries. For the local SDK, run one pass without prompts or network inference. Report clean alarms separately from leakage. Do not infer production performance from these development cases.

## Uncertainty and stop rule

Treat the family as the sampling unit. Bootstrap whole families together across languages for paired comparisons. With only 18 families, a change in one family can affect three messages. Use a separate, independently annotated held-out split excluding every public family and near duplicate. Freeze the detector, split and scoring before a single final run. Stop on invalid predictions or any newly exposed gold characters or clean alarms against the frozen baseline. Retire a viewed holdout. No sealed inputs or holdout scores are included.
