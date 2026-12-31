---
title: Score saved responses
group: Command line
slug: scoring
---
The `najd-evals` command scores the frozen ArabicMMLU answer-key task. [Install Najd Evals](/evals/#run-the-cli) and [verify the complete case file](/evals/datasets/) first.

## Prepare the responses

Save a UTF-8 JSON Lines file named `responses.jsonl`. Each row needs a selected case ID and a text output. Replace the illustrative ID below with the actual case ID.

```json
{"case_id":"example-id","output":"B"}
```

Use one uppercase option key or a JSON string containing only the field `answerKey`. Explanations, lowercase keys and out-of-range choices score zero. Duplicate or unknown case IDs stop the run.

## Run the scorer

From the folder containing both files, run

```sh
najd-evals --cases cases.jsonl --responses responses.jsonl > report.json
python -m json.tool report.json
```

If the file hash fails, check the [release and digest](/evals/datasets/). The scorer selects 104 cases from the complete file. Filtering the file yourself changes its digest.

## Read the report

Check `task_version`, `dataset_revision` and `case_ids_sha256` before comparing two reports. Inspect `submitted`, `valid_outputs` and `invalid_or_missing` alongside [accuracy and coverage](/evals/metrics/).

Record the model revision, prompt, inference settings, latency, cost and failures with the report. A local report is for development. Arena rankings require a managed evaluation and review.
