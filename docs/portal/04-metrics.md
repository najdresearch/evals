---
title: Metrics
group: Reference
slug: metrics
---
First identify the unit being counted. A case, an output, a message and a restored value can have different denominators.

## Accuracy and coverage

- **Accuracy** divides correct answers by all 104 assigned cases. Missing and invalid answers score zero.
- **Coverage** divides submitted responses by all assigned cases. A malformed answer can count as submitted while earning no credit.
- **Invalid or missing** equals assigned cases minus valid outputs.

For example, 78 correct answers from 90 submissions across 104 cases give 75.00% accuracy and 86.54% coverage. These are illustrative counts.

## Historical acceptance rate

Divide correct plus possibly correct grades by all outputs. Partial answers, wrong answers and technical failures earn zero. [The M3 comparison](https://najdarena.com/historical/m3) pools counts across configurations. Subtract the two rates to obtain the difference in percentage points.

## PII detection

- **Full coverage** is the share of sensitive messages where every labeled non-space character is covered. Missing part of one name fails the message.
- **False alarm rate** is the share of clean messages where the detector flags text. Lower is better.
- **Exact messages** require the predicted and labeled coverage to match. Extra masking can fail this check even when every private detail is covered.

## Restoration and task correctness

In the [Hami Gate study](/product/#results), 29 of 32 required values were restored (90.6%). Only 7 of 24 answers were fully correct (29.2%). Restoring an address cannot fix an incorrect deadline. These measures use different units.
