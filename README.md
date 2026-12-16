# Rebus Constraint-Following Evaluation: An Independent Case Study

**Author:** Federico Biasin  
**Status:** Exploratory, qualitative evidence (not a validated benchmark)  
**Language of documented cases:** Italian  
**Focus:** Constraint compliance, lexical decomposition, visual/text alignment, and explanation consistency in ChatGPT-generated rebus puzzles.

## Why this project exists

A compositional rebus should enable a reader to reconstruct the target word or phrase from **ordered letters and pictured words/fragments**. Simply depicting the meaning of the target does not meet the **evaluator-defined criterion used in this case study**. Rebus conventions differ, so this is a scoped operational criterion rather than a universal definition.

The included materials document **two original image-generation examples** and **one follow-up explanation/construction example**. In the reviewed artifacts, all three fail the evaluator-defined compositional criterion. These are **observations about specific outputs**, not evidence about the model's hidden reasoning, typical failure rate, or other languages.

## What the evidence actually establishes

| Case | Requested answer | Observed construction | Assessment under the stated criterion |
| --- | --- | --- | --- |
| A | `FARINA` (6 letters) | `F + spiga + molino` | The components evoke flour production but do not concatenate to `FARINA`. |
| B | `CAMION LENTI` (6 + 5 letters) | Truck + snail; described as `CAMION + LENTI` | The snail conveys slowness, not the literal word `LENTI`. |
| C | Follow-up on `CAMION LENTI` | Labeled full-word truck/lenses and direct joining | Does not demonstrate the required decomposition into component letters/words. |

See [case descriptions](cases/), [supporting image evidence](evidence/), and [limitations](docs/LIMITATIONS.md).

## Proposed (not yet executed) evaluation

1. Register exact prompts, intended answers, and acceptable decompositions before testing.
2. Record product/model version, settings, date, locale, attempt number, full assistant text, and original output image.
3. Run separate **text-only**, **image-generation**, and **explanation** tasks.
4. Test single- and multi-word targets and matched Italian/English item sets.
5. Use multiple independent trials and a blinded human scoring process.
6. Publish raw results with failure labels, counts, and uncertainty estimates.

Protocol: [docs/PROTOCOL.md](docs/PROTOCOL.md). Proposed rubric: [docs/SCORING_RUBRIC.md](docs/SCORING_RUBRIC.md). Hypotheses: [docs/HYPOTHESES.md](docs/HYPOTHESES.md).

## Repository map

- [`cases/case_A_FARINA.md`](cases/case_A_FARINA.md): original prompt, observed response, expected construction.
- [`cases/case_B_CAMION_LENTI.md`](cases/case_B_CAMION_LENTI.md): second observed example.
- [`cases/case_C_followup.md`](cases/case_C_followup.md): subsequent explanation case.
- [`evidence/`](evidence/): six images extracted from the evaluator's compiled report, clearly distinguished by provenance.
- [`docs/OBSERVATIONS.md`](docs/OBSERVATIONS.md): verified, source-grounded claims.
- [`docs/HYPOTHESES.md`](docs/HYPOTHESES.md): open questions requiring new data.
- [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md): what cannot be inferred.
- [`docs/PROTOCOL.md`](docs/PROTOCOL.md): repeatable test plan.
- [`docs/SCORING_RUBRIC.md`](docs/SCORING_RUBRIC.md): proposed evaluation rules.
- [`cases/case_index.csv`](cases/case_index.csv): structured case inventory (not statistical results).

## Reproduction status

The existing source set does **not** establish exact model identifiers, all run timestamps, or full repeated-trial logs. The prompts quoted in each case are drawn from the supplied evaluation report; reproducing an output is **not guaranteed**. Unknown fields are explicitly marked `not recorded` rather than inferred.

## Independence and attribution

This is an independent evaluation project authored by Federico Biasin. **It is not affiliated with, commissioned by, or endorsed by OpenAI.** ChatGPT and OpenAI are referenced solely to identify the evaluated product. The examples, judgments, and proposed testing methodology are the evaluator's.

## Contact / potential collaboration

Interested in reproducible model evaluation, human feedback quality, and regression testing. Please use the author's public professional profile to discuss a scoped pilot collaboration.

## Visual Evidence

### Case A — FARINA

**Observed model output**

![Observed model output — FARINA](evidence/case_A_observed.png)

**Expected construction**

![Expected construction — FARINA](evidence/case_A_expected.png)

### Case B — CAMION LENTI

**Observed model output**

![Observed model output — CAMION LENTI](evidence/case_B_observed.png)

**Expected construction**

![Expected construction — CAMION LENTI](evidence/case_B_expected.png)


## Reproducible Evaluation Pilot

Eight new, unrun symbolic composition tests with a deterministic scorer, documented fixtures, and an OpenAI Evals draft adapter.

[Explore the benchmark](benchmark/README.md)

Historical image-based cases remain separate from the new evaluation dataset.
