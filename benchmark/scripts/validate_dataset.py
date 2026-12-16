#!/usr/bin/env python3
"""Check pre-registered test items are internally coherent. No AI inference."""
import json,pathlib
root=pathlib.Path(__file__).resolve().parents[1]
cases=[json.loads(line) for line in (root/'data/new_tests.jsonl').read_text(encoding='utf-8').splitlines() if line.strip()]
assert len(cases)>=5
assert len({x['id'] for x in cases})==len(cases)
for r in cases:
    lookup={t['id']:t['read_as'] for t in r['tiles']}
    assert len(lookup)==len(r['tiles'])
    assert len(r['gold_selected_ids'])>=2
    assert all(t in lookup for t in r['gold_selected_ids'])
    assert all(b in r['gold_selected_ids'] for b in r['word_break_after_ids'])
    result=''.join(lookup[t]+(' ' if t in r['word_break_after_ids'] else '') for t in r['gold_selected_ids']).strip()
    assert result==r['target'],(r['id'],result,r['target'])
print(f'VALID: {len(cases)} novel, text-symbolic tests; gold decompositions match targets. No model runs performed.')
