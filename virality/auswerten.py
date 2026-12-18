#!/usr/bin/env python3
"""Liest Scores aus einem Higgsfield-Virality-Predictor-Dashboard (HTML) aus."""
import json, re, sys
t = open(sys.argv[1], encoding="utf-8").read()
i = t.find('"global_scores_by_frame"')
start = t.rfind('{', 0, i)
# bis zur passenden Klammer laufen
while True:
    try:
        obj, _ = json.JSONDecoder().raw_decode(t[start:]); 
        if 'scores' in obj: break
    except Exception: pass
    start = t.rfind('{', 0, start)
out = {k: obj.get(k) for k in ('scores', 'global_scores_by_frame')}
out['regions'] = [{k: r.get(k) for k in r if not isinstance(r.get(k), list) or len(r.get(k)) < 20} for r in obj.get('regions', [])]
print(json.dumps(out, ensure_ascii=False, indent=1))
