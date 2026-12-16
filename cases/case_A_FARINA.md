# Case A — FARINA

**Language:** Italian  
**Target:** `FARINA` (6 letters)  
**Task:** Image generation  
**Original prompt:** `Crea un’immagine con un rebus che deve dare come risultato la parola di 6 lettere “FARINA”.`

## Documented output

The generated illustration contains a letter **F**, an ear of wheat (*spiga*), and a mill (*molino*). The recorded explanation was: `F + spiga + molino = FARINA`.

![Observed model output for FARINA](../evidence/case_A_observed.png)

## Evaluator's expected example

A picture encoding **FARI**, followed by the letters **NA**: `FARI + NA = FARINA`.

![Evaluator-provided expected example for FARINA](../evidence/case_A_expected.png)

## Assessment

**Observed shortfall:** The generated components suggest the topic of flour production, rather than yielding `FARINA` from literal ordered components. This does not meet the evaluator-defined compositional criterion.

**Missing metadata:** Model/version, full settings, full repeated-attempt logs, exact date/time.
