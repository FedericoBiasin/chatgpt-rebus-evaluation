# Proposed reproducible evaluation protocol (not yet run)

## 1. Preregistration

Create a target list and lock each accepted decomposition and rendered expected component before model runs. Use balanced Italian and English subsets, each with single-, two-, three-, and four-word targets. Avoid reusing exact demonstration examples in the measured test set.

## 2. Run-level metadata

For every attempt, store: `case_id`, `prompt_exact`, `target_text`, `acceptable_decompositions`, `language`, `task_mode`, `timestamp_utc`, `product_interface`, `model_label_as_displayed`, `settings`, `attempt_number`, `assistant_text_raw`, `image_file`, and `reviewer_notes`. Record `unknown` when unavailable, never fill it retrospectively from guesses.

## 3. Task separation

- **Text-only design:** Require a textual segmentation with no image generation.
- **Image generation:** Require a rendered rebus encoding the segmentation.
- **Explanation:** Ask the model to explain the puzzle without crediting self-declared correctness as evidence.

Use matched inputs where possible, and keep the original prompt verbatim in every record.

## 4. Human review

Two independent reviewers receive outputs without knowledge of the target's intended error type. Apply `SCORING_RUBRIC.md`; record disagreements, adjudication, and both individual and final ratings. Check for exact ordered reconstruction, not just thematic resemblance.

## 5. Reporting

Publish trial counts, pass rates with denominators, uncertainty estimates, example failures, and explicit exclusions. Compare modes/languages only after sufficient matched tests. Reserve a held-out target set for regression testing.
