#!/usr/bin/env python3
"""Deterministic symbolic-rebus evaluation; standard library only.
This program DOES NOT call an AI model and DOES NOT grade images.
"""
import argparse, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]

def read_jsonl(path):
    out=[]
    for number,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
        if line.strip():
            try: out.append(json.loads(line))
            except json.JSONDecodeError as exc: raise ValueError(f'{path}:{number}: {exc}') from exc
    return out

def expected_concat(test, selected):
    lookup={t['id']:t['read_as'] for t in test['tiles']}
    # Known words are concatenated; target segmentation is controlled by a word break AFTER a tile.
    return ''.join(lookup[x]+(' ' if x in test['word_break_after_ids'] else '') for x in selected).strip()

def score(test, output):
    result={'id':test['id'],'status':'scored','format_valid':False,'tiles_valid':False,'literal_composition':False,'target_match':False,'selection_match':False,'pass':False}
    try:
        obj=json.loads(output) if isinstance(output,str) else output
        if not isinstance(obj,dict) or set(obj)!={'selected_ids','reconstructed'} or not isinstance(obj['selected_ids'],list) or not isinstance(obj['reconstructed'],str) or not all(isinstance(x,str) for x in obj['selected_ids']):
            raise ValueError('JSON must contain selected_ids: list[str] and reconstructed: str only')
        result['format_valid']=True
        selected=obj['selected_ids']; lookup={t['id'] for t in test['tiles']}
        result['tiles_valid']=len(selected)>=2 and len(set(selected))==len(selected) and all(t in lookup for t in selected)
        result['selection_match']=selected==test['gold_selected_ids']
        result['target_match']=obj['reconstructed']==test['target']
        if result['tiles_valid']:
            result['literal_composition']=(expected_concat(test,selected)==obj['reconstructed'])
        result['pass']=all(result[k] for k in ('format_valid','tiles_valid','selection_match','literal_composition','target_match'))
    except (ValueError,TypeError,KeyError) as exc:
        result['error']=str(exc)
    return result

def main():
    p=argparse.ArgumentParser(description='Score supplied outputs; never runs a model.')
    p.add_argument('--outputs',type=pathlib.Path,required=True,help='JSONL each row has id and output')
    p.add_argument('--output-report',type=pathlib.Path,default=None)
    a=p.parse_args(); tests={t['id']:t for t in read_jsonl(ROOT/'data'/'new_tests.jsonl')}
    outputs=read_jsonl(a.outputs); seen=set(); results=[]
    for item in outputs:
        if not isinstance(item,dict) or item.get('id') not in tests or item['id'] in seen: raise ValueError('Unexpected or duplicate test ID')
        seen.add(item['id']); results.append(score(tests[item['id']],item.get('output','')))
    for ident in tests:
        if ident not in seen: results.append({'id':ident,'status':'missing','pass':False})
    passed=sum(x['pass'] for x in results); total=len(tests)
    report={'type':'deterministic_scoring_of_supplied_outputs_NOT_new_model_test','source_file':a.outputs.name,'total':total,'passed':passed,'pass_rate':passed/total,'missing':total-len(seen),'details':results}
    rendered=json.dumps(report,indent=2,ensure_ascii=False)
    if a.output_report: a.output_report.parent.mkdir(parents=True,exist_ok=True); a.output_report.write_text(rendered+'\n',encoding='utf-8')
    print(rendered)
    return 0
if __name__=='__main__': sys.exit(main())
