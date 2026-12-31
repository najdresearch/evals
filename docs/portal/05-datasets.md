---
title: Datasets
group: Reference
slug: datasets
---
Use the same collection, revision and split for each run. A matching case count alone does not establish that the inputs are identical.

## Najd Benchmark

The frozen scorer expects [Najd Benchmark 2026.09.27.1](https://huggingface.co/datasets/najdresearch/najd-benchmark/tree/3fa471f6c8ed2ebc37a8b60d40c88170d682b569/datasets/najd-benchmark/2026.09.27.1). Use the complete `cases.jsonl` with 6,089 cases. Verify your local copy before [scoring](/evals/scoring/).

```sh
shasum -a 256 cases.jsonl
```

Expected SHA-256

```text
f2ffd3466a7f3027c585b210e4708b2d589e1df27f365a5dd5b48a4927ef0ff7
```

The historical M3 study used earlier prompts and reference answers. Use the [preserved results](https://najdarena.com/historical/m3) for that comparison.

## Other collections

- [System One](https://huggingface.co/datasets/najdresearch/system-one) contains decision tasks. Check each source pack’s license before reuse.
- [PII development cases](/arena/pii/) use fictional Arabic, English and mixed-language messages. Use development data for debugging and reserve independent cases for evaluation.

## Contribute a dataset

Document source rights, collection method, transformations, language, split and overlap checks. Include a clean contrast and the expected answer for each new task type. Never include real private records. See [Revisions and provenance](/datasets/revisions/).
