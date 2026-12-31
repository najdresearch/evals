# Hami Model evaluation preview 1

[Pinned model artifact](https://huggingface.co/najdresearch/hami-model/tree/900a31f0e9b1a89fbc0516b38e91d4995aae42a1) · [Aggregate counts](scores.csv) · [Bisher entity breakdown](bisher-aggregate.json) · [Artifact fingerprints](manifest.json)

This evaluation snapshot covers 14,786 previously evaluated records across 67
slices. Twenty-three slices correspond to the [Hami benchmark
comparison](https://najdresearch.com/hami/#detector-comparison). The Hami Model
preview fails the regression gate. Treat it as an evaluation artifact.
The Arabic Bisher slice shows leakage in 96 of 192 messages. Of 43 annotated
addresses, 43 were incomplete and 18 were wholly missed. Of 96 annotated
person entities, 42 were incomplete. These errors can overlap within a message.

Hami Model used the pinned WebAssembly artifact with the Node SDK. Hami Sans
used the historical WOFF2 and the pinned RC77 Python contextual adapter that
produced the website scores. Each detector ran one local inference pass per
message without prompting, network inference or retries. No invalid detector
outputs were recorded. Runtime latency and deployment cost were outside this
evaluation.

A message leaks when any annotated non-whitespace character is visible.
A clean alarm masks a non-whitespace character in a message without an
annotated sensitive span. Character metrics pool span coverage and ignore
type. The Bisher breakdown uses the gold entity types. The Sitr overlay
relabels some of the original Sitr messages. Panels overlap, so their counts
are unsuitable as a pooled estimate or as independent statistical units.
The sealed evaluation set was kept separate.

The snapshot contains aggregate counts and artifact fingerprints. Raw rows
and predictions from restricted inputs stay out of this repository. See the
[parent protocol](../README.md#contract-and-baseline) for the scoring contract.
