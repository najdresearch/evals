---
title: Benchmarks
group: Reference
slug: benchmarks
---
Choose a benchmark by the decision you want to make. Keep the dataset revision, split, task contract and execution settings fixed when comparing models.

## ArabicMMLU

Can a model select the correct option on an Arabic multiple-choice question? The [local scorer](/evals/scoring/) checks 104 public cases. It measures strict key accuracy. It does not measure the quality of a written explanation.

## Historical M3 comparison

How often did a grader accept a response across a broad mix of tasks? The [Najd Arena archive](https://najdarena.com/historical/m3) covers 6,089 case IDs per configuration. It counts both correct and possibly correct answers. The current ArabicMMLU scorer cannot reproduce these historical grades.

## Personal information

Does a detector cover every labeled detail without flagging clean messages? Start with the [PII evaluation guide](/arena/pii/). Assess restoration and task correctness separately. [Metric definitions](/evals/metrics/) explain why a high coverage rate can coexist with poor answers.
