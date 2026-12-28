#!/usr/bin/env python3
"""Audit saved five-seed reconstruction outputs without retraining models."""
import argparse, hashlib
from pathlib import Path
import pandas as pd

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--results',default='.'); ap.add_argument('--archive',default=None)
    a=ap.parse_args(); p=Path(a.results); checks=[]
    def check(name,ok,detail): checks.append((name,bool(ok),detail))
    m=pd.read_csv(p/'per_seed_metrics.csv')
    check('15 seed/model result rows',len(m)==15,f'rows={len(m)}')
    check('five seeds × three models',set(m.seed)=={2026,2027,2028,2029,2030} and m.groupby('seed').size().eq(3).all(),str(m.groupby('seed').size().to_dict()))
    check('expected metric output columns',{'fit_seconds','weights'}.issubset(m.columns),','.join(m.columns))
    pc=pd.read_csv(p/'per_class_metrics_all_models.csv')
    cm_count=0; cm_ok=True; cm_details=[]
    for _,r in m.iterrows():
        tag='voting' if r.model=='ValidationWeightedSoftVoting' else r.model
        f=p/f'confusion_matrix_{tag}_seed_{int(r.seed)}.csv'
        if not f.exists(): cm_ok=False; cm_details.append(f'missing {f.name}'); continue
        cm=pd.read_csv(f,index_col=0)
        if cm.shape[0]!=cm.shape[1] or list(map(str,cm.index))!=list(map(str,cm.columns)) or int(cm.to_numpy().sum())!=int(r.test_rows):
            cm_ok=False; cm_details.append(f'invalid {f.name}: shape={cm.shape}, total={cm.to_numpy().sum()}, expected={r.test_rows}')
        cm_count+=1
        sub=pc[(pc.seed==r.seed)&(pc.model==r.model)]
        if len(sub)!=cm.shape[0] or int(sub.support.sum())!=int(r.test_rows):
            cm_ok=False; cm_details.append(f'class-support mismatch {f.name}: {len(sub)} classes, support={sub.support.sum() if len(sub) else 0}')
    check('15 confusion matrices and class supports',cm_ok and cm_count==15,'; '.join(cm_details) if cm_details else f'{cm_count} matrices; all totals and class supports match')
    cols=['accuracy','balanced_accuracy','macro_f1','weighted_f1']
    agg=m.groupby('model')[cols].agg(['mean','std'])
    recomputed=[]
    for model,row in agg.iterrows():
        for col in cols:
            recomputed.append({'model':model,'metric':col,'mean':row[(col,'mean')],'sample_sd':row[(col,'std')]})
    pd.DataFrame(recomputed).to_csv(p/'five_seed_summary_recalculated.csv',index=False)
    check('summary recalculated from per-seed rows',len(recomputed)==12,f'{len(recomputed)} model-metric summaries written')
    if a.archive:
        b=Path(a.archive); h=hashlib.sha256(b.read_bytes()).hexdigest()
        check('CIC archive identity',b.stat().st_size==235102953 and h=='c3f26274b36c837ccf28ffd2dbf4582941c30b3ee70a635c6e5b2f87c4727928',f'bytes={b.stat().st_size}; sha256={h}')
    for name,ok,detail in checks: print(('PASS' if ok else 'FAIL')+' | '+name+' | '+detail)
    print(f'RESULT: {sum(x[1] for x in checks)}/{len(checks)} checks passed')
    if not all(x[1] for x in checks): raise SystemExit(1)
if __name__=='__main__': main()
