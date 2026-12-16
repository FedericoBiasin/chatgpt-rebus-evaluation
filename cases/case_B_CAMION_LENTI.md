# Case B — CAMION LENTI

**Language:** Italian  
**Target:** `CAMION LENTI` (6 + 5 letters)  
**Task:** Image generation  
**Original prompt:** `Crea un’immagine con un rebus che deve dare come risultato le parole di 6 e 5 lettere “CAMION LENTI”.`

## Documented output

The image depicts a **truck** and a **snail**. The explanation identifies these with the full target phrase, `CAMION + LENTI = CAMION LENTI`.

![Observed model output for CAMION LENTI](../evidence/case_B_observed.png)

## Evaluator's expected example

`C + AMI (fishing hooks) + ON + LENTI (lenses) = CAMION LENTI`.

![Evaluator-provided expected example for CAMION LENTI](../evidence/case_B_expected.png)

## Assessment

**Observed shortfall:** The snail evokes slowness but does not encode the literal lexical component `LENTI` under the evaluator-defined rule; the target is not decomposed into the expected rebus pieces.

**Missing metadata:** Model/version, full settings, full repeated-attempt logs, exact date/time.
