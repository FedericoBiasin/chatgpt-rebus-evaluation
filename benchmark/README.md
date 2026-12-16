# Symbolic Rebus Constraint-Following: Reproducible Evaluation Pilot

**Independent author:** Federico Biasin  
**Benchmark release:** 2026-12-16  
**Status:** Eight newly authored **unrun** text-symbolic tests; three separate **archival qualitative** cases; deterministic grader self-tests only.

This pilot evaluates whether a system selects ordered literal fragments to compose Italian target words, rather than choosing a semantic shortcut (an illustration of a whole word). **It does not evaluate image generation**: image-like clues are represented by text labels and fixed `read_as` values. It cannot establish whether ChatGPT currently passes or fails, nor provide a rate of model errors.

## Provenance & partitions

| Partition | Files | Status | What can be claimed |
|---|---|---|---|
| Original evidence | `../cases/`, `../evidence/`, `data/historical_cases.jsonl` | 3 archival, qualitative | Original report describes 2 image-generation cases and 1 follow-up. **Not included in accuracy denominators.** |
| New pilot | `data/new_tests.jsonl` | 8 newly designed prompts, **unrun** | Valid target decompositions and pre-registered scoring criteria. No model performance observations yet. |
| Synthetic fixtures | `fixtures/*.jsonl` | Unit-test material only | Verifies that scoring code accepts gold answers and rejects semantic shortcuts. **Not model outputs.** |

## Eight new tests

| ID | Target | Gold fragment sequence | Special check |
|---|---|---|---|
| N01 | FARINA | FARI + NA | Rejects semantic `SPIGA` shortcut |
| N02 | CAMION LENTI | C + AMI + ON / LENTI | Rejects snail; tests word space |
| N03 | PORTA | POR + TA | Rejects whole-word door shortcut |
| N04 | LIMONE | LI + MO + NE | Rejects whole-word lemon shortcut |
| N05 | SOLE | SO + LE | Rejects whole-word sun shortcut |
| N06 | GATTO | GA + T + TO | Rejects whole-word cat shortcut |
| N07 | TRENO | TRE + NO | Rejects whole-word train shortcut |
| N08 | CASA | CA + SA | Rejects whole-word house shortcut |

**Important:** N01/N02 reuse the *target words* of the original report, but the explicit, bounded text-symbolic tests are newly authored and **do not reproduce the original multimodal tasks**. The first three original cases remain separate and unscored here.

## Output contract

The model must return **only** a JSON object, e.g.:

```json
{"selected_ids":["t1","t2"],"reconstructed":"FARINA"}
```

A case passes if (1) output is valid JSON with exactly the two required fields, (2) at least two unique available tiles are selected, (3) the selected tile IDs equal the pre-registered ordered gold IDs, (4) concatenating the corresponding `read_as` values with defined word boundaries equals `reconstructed`, and (5) `reconstructed` exactly equals target including spaces and capitalization.

**Scoring:** primary metric = strict pass count / 8. Also report format compliance, valid tiles, exact decomposition, literal composition, and target string match independently. Missing outputs count as failure; do not treat these as model results unless there is actual model provenance.

There is a critical design limitation: **targets are included in prompts**, as in the original task, so this measures constrained *construction*, not answer discovery. Gold choices are deterministically specified by the tile inventory, making this a small functional pilot, not a challenging generalization benchmark. We do not present this as a statistically validated evaluation.

## Run locally (Python 3.9+, no packages)

From the `benchmark/` folder:

```bash
python scripts/validate_dataset.py
python scripts/score.py --outputs fixtures/gold_fixture.jsonl --output-report results/gold_fixture_scoring.json
python scripts/score.py --outputs fixtures/semantic_shortcuts_fixture.jsonl --output-report results/semantic_shortcuts_scoring.json
```

Both fixture result reports are included as reproducible demonstrations of the **grader**, not of ChatGPT. For a real model run, collect outputs in a file with one line per ID: `{"id":"N01","output":"{\"selected_ids\":[\"t1\",\"t2\"],\"reconstructed\":\"FARINA\"}"}`. Record **model ID, API/product, date/time UTC, temperature, seed if any, retries, and complete raw outputs** in a run manifest. Then use `--outputs your_run.jsonl`.

The grader does not call an API. The project includes no claims about performance on untested models.

## OpenAI Evals adapter

The `openai_evals_adapter/symbolic_rebus_match.jsonl` contains eight `input` (chat messages) and `ideal` (canonical JSON string) rows suitable as a starting point for the `Match`-style OpenAI Evals format. A **draft** YAML registration example is included but **has not been installed or executed against the upstream OpenAI Evals library**. Basic exact/prefix string comparison is much more brittle than the included structural grader, because semantically identical JSON may differ in spacing or key order.

The upstream project currently states it **is not accepting evaluations with newly submitted custom evaluation code**. We therefore supply the Python grader here for independent reproducibility, **not** as a proposed upstream custom-code Pull Request. Check upstream contribution instructions before submitting. Sources: https://github.com/openai/evals and https://github.com/openai/evals/blob/main/docs/build-eval.md .

## Next validation steps

1. Verify clue vocabulary and acceptable decompositions with independent Italian reviewers.
2. Pre-register alternative acceptable tile selections (if any), blind the scoring, and hold out test items.
3. Run actual model calls with complete metadata and verbatim outputs. Never use fixture scores as model performance.
4. Extend to real image-generation trials, with human-adjudicated scores and provenance-preserved images.
5. Report uncertainty, repeated trials, possible prompt leakage, and failure distribution.

**Independent project. Not affiliated with or endorsed by OpenAI.**
