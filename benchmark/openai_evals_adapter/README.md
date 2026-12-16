# OpenAI Evals draft adapter

Eight chat-format `input` rows with a canonical `ideal` JSON string for basic `Match`-style evaluation. This format follows the upstream `build-eval.md` examples.

This is **not** a ready-to-submit Pull Request: the YAML config is **illustrative and untested** with the upstream runtime; the canonical-string evaluation may reject harmless JSON variations. The provided independent scorer is the primary reference implementation and is not for upstream submission as custom code (currently disallowed).

To prepare a real upstream contribution: fork the repository, inspect its current registry paths and version, adjust the configuration, install it, run a small test using your own authorized API key and record outputs. Consider whether a standard model-graded YAML can adequately score tile-level literal composition. Do not submit custom evaluator code unless contribution policy changes.
