# Documented observations (source-backed)

**Evidence base:** two original Italian rebus image-generation cases and one follow-up explanation case, as compiled in *Federico Biasin – AI Model Evaluation Report* (20 November 2026). Images are reproduced in `evidence/`.

## Observed examples

- **A — FARINA:** The supplied prompt requests an image rebus yielding `FARINA` in six letters. The reported generated explanation is `F + spiga + molino = FARINA`. Under the evaluator-defined letter/picture concatenation rule, this does not encode `FARINA`.
- **B — CAMION LENTI:** The supplied prompt requests an image rebus yielding `CAMION LENTI` with word lengths 6 + 5. The recorded truck-plus-snail output relies on the meaning of slowness rather than encoding the exact word `LENTI`.
- **C — follow-up:** The later construction/explanation uses labeled imagery of full words and an explicit joining step rather than the specified decomposition. Despite the document's title suggesting no generated images, it contains images; this is **not** evidence of a purely text-only run.

## Evidence strength

- **Directly documented:** Three evaluated examples and their qualitative shortcomings under the evaluator's stated criterion.
- **Not directly documented:** Independent trial counts, a comprehensive English-language comparison, full version/setting information, frequency estimates, or a mechanism causing the mistakes.

No numerical success or failure rate is calculated from this selected set.
