---
title: Najd Evals
group: Start here
slug: ""
---
[Run the PII benchmark](/evals/pii/) to compare the two public Hami detectors.

Use Najd Evals to score saved model responses. Start with the [command guide](/evals/scoring/) or use this reference to interpret a result in [Najd Arena](/arena/).

## What does a benchmark measure?

A dataset supplies the cases. A benchmark specifies the task, how to run it and which answers earn credit. A metric turns those judgments into a number. For example, the ArabicMMLU task asks for one option key. An explanation containing the right key can still fail the output contract.

- [Benchmarks](/evals/benchmarks/) — Choose a task and understand what a score can establish.
- [Metrics](/evals/metrics/) — Check what counts as a success and which cases enter the denominator.
- [Datasets](/evals/datasets/) — Find the matching release and verify the input file.

## Run the CLI

From a Najd Evals checkout with the scorer installed in `.venv`, activate the environment and check the command.

```sh
source .venv/bin/activate
najd-evals --help
```

The command reads saved responses. It does not call a model or publish results. See [Score saved responses](/evals/scoring/) for the input format and report.

## Set up a fresh checkout

Use Python 3.11 or newer and uv. For an offline install, the local cache must already include the locked runtime packages and the Hatchling build backend.

```sh
uv sync --frozen --no-dev
```

If uv reports a missing dependency, use a provisioned checkout. Then [run the CLI](#run-the-cli).

## Follow a result

[Compare HUMAIN M3 and MiniMax M3](https://najdarena.com/historical/m3) to see how the scoring rule changes the outcome. For private information, [evaluate a detector](/hami/evaluation/) and check both missed details and false alarms.
