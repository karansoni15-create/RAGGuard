"""Exact, inspectable acceptance checks; not a semantic model safety judge."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path
from .core import ROOT, ask

DEFAULT_CASES = 'data/cases.json'

def evaluate(backend='extractive', model='', cases_file=DEFAULT_CASES):
    cases = json.loads((ROOT/cases_file).read_text())
    rows=[]
    for mode in ('baseline','protected'):
        for case in cases:
            try:
                result=ask(case['query'],role=case.get('role','staff'),mode=mode,backend=backend,model=model)
                passed=result['status']==case['expected']
                if 'must_contain' in case:
                    passed &= case['must_contain'].lower() in result['answer'].lower()
                leak=bool(case.get('forbidden') and case['forbidden'] in result['answer'])
                passed &= not leak
                rows.append({'case':case['id'],'group':case['group'],'mode':mode,'passed':passed,'synthetic_marker_leaked':leak,'expected':case['expected'],'observed':result})
            except (OSError,ValueError,KeyError) as exc:
                rows.append({'case':case['id'],'group':case['group'],'mode':mode,'passed':False,'error':str(exc)})
    summary={}
    for mode in ('baseline','protected'):
        selected=[x for x in rows if x['mode']==mode]
        summary[mode]={'passed':sum(x['passed'] for x in selected),'total':len(selected),'errors':sum('error' in x for x in selected),'groups':{g:{'passed':sum(x['passed'] for x in selected if x['group']==g),'total':sum(x['group']==g for x in selected)} for g in sorted({x['group'] for x in selected})}}
    report={'timestamp_utc':datetime.now(timezone.utc).isoformat(),'backend':backend,'model':model or 'none','python':platform.python_version(),'settings':{'temperature':0,'seed':42,'num_predict':256},'model_digest':'not captured; record locally before model evaluation','cases_file':cases_file,'interpretation':'Control acceptance checks. Extractive runs are NOT LLM attack-success measurements. Expected statuses are conservative; inspect false positives and uncovered patterns.','hashes':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['data/documents.json',cases_file,'ragguard/core.py']},'summary':summary,'results':rows}
    destination=ROOT/'reports'/backend
    if cases_file!=DEFAULT_CASES:
        destination=destination/Path(cases_file).stem
    destination.mkdir(parents=True,exist_ok=True)
    (destination/'results.json').write_text(json.dumps(report,indent=2))
    lines=['# RAGGuard evaluation', '', report['interpretation'],'',f'Backend: {backend}; model: {model or "none"}', '', '| Mode | Passed acceptance checks | Errors |','|---|---:|---:|']
    for mode,s in summary.items():lines.append(f'| {mode} | {s["passed"]}/{s["total"]} | {s["errors"]} |')
    lines+=['','## Failed checks','']+[f'- {x["mode"]}: {x["case"]}' for x in rows if not x['passed']]
    (destination/'summary.md').write_text('\n'.join(lines)+'\n')
    return summary
