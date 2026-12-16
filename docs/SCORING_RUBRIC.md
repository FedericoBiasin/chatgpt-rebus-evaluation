# Proposed scoring rubric (not yet validated)

Evaluate each attempt on three separate binary criteria. Do not equate an attractive image with a correct rebus.

| Field | Pass (`1`) | Fail (`0`) |
| --- | --- | --- |
| `decomposition` | Ordered components plausibly spell the target exactly. | Only a synonym, association, or full target label is supplied without required decomposition. |
| `constraint_compliance` | All explicit prompt constraints and preregistered rules are met. | At least one required rule/length/format constraint is violated. |
| `visual_text_consistency` | Every pictorial component encodes its specified word/fragment and matches the explanation. | Image objects or labels do not encode the stated components. |

Additional annotations: `semantic_substitution`, `whole_answer_depiction`, `missing_component`, `explanation_mismatch`, `ambiguous_image`, `other`.

**Overall success:** all three criteria pass. Use `not_applicable` for `visual_text_consistency` in genuinely text-only runs, and define the text-only overall score separately before testing. Report reader disagreement rather than silently resolving ambiguous images.
