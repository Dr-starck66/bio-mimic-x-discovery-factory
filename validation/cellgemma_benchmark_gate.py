"""BIO-MIMIC X validation-only comparator. No model or biological predictions bundled.
Usage: python cellgemma_benchmark_gate.py --self-test
       python cellgemma_benchmark_gate.py results.csv
CSV columns: group,case,gene,observed_delta,mean_delta,model_delta.
Group = independent biological donor / experimental batch, NOT individual cell.
Inputs must be frozen before scoring; all deltas must use the same expression scale.
No claim of independent validation is made without external provenance audit.
"""
import argparse, csv, hashlib, json, math, random, statistics, unittest
from collections import defaultdict
from pathlib import Path

def pearson(x,y):
    a,b=statistics.mean(x),statistics.mean(y)
    u=[v-a for v in x]; v=[w-b for w in y]
    d=math.sqrt(sum(i*i for i in u)*sum(j*j for j in v))
    return sum(i*j for i,j in zip(u,v))/d if d else None

def evaluate(rows, seed=20261203, n_boot=2000):
    cases=defaultdict(list); seen=set()
    for r in rows:
        k=tuple(r[i].strip() for i in ('group','case','gene'))
        if not all(k) or k in seen: raise ValueError('Missing or duplicate group/case/gene')
        seen.add(k)
        z=tuple(float(r[i]) for i in ('observed_delta','mean_delta','model_delta'))
        if not all(math.isfinite(x) for x in z): raise ValueError('Nonfinite input')
        cases[k[:2]].append(z)
    if not cases: raise ValueError('No measurements')
    groups=defaultdict(list)
    for (g,c), vals in cases.items():
        if len(vals)<3: raise ValueError('Fewer than three genes in a case')
        a,b,m=zip(*vals)
        mae=lambda v: statistics.mean(abs(x-y) for x,y in zip(a,v))
        groups[g].append({'mean_mae':mae(b),'model_mae':mae(m),'zero_mae':mae([0]*len(a)),
                          'mean_pearson':pearson(a,b),'model_pearson':pearson(a,m)})
    if len(groups)<3: raise ValueError('At least three independent groups required')
    def avg(key):
        per=[]
        for vals in groups.values():
            good=[v[key] for v in vals if v[key] is not None]
            if good: per.append(statistics.mean(good))
        return statistics.mean(per) if per else None
    improvements=[statistics.mean(min(v['mean_mae'],v['zero_mae'])-v['model_mae'] for v in vals) for vals in groups.values()]
    rng=random.Random(seed)
    boot=sorted(statistics.mean(rng.choices(improvements,k=len(improvements))) for _ in range(n_boot))
    return {'status':'SCORED_NOT_PROVENANCE_VALIDATED','groups':len(groups),'cases':len(cases),
            'genes_across_cases':len(seen),'model_mae':avg('model_mae'),'mean_mae':avg('mean_mae'),
            'zero_mae':avg('zero_mae'),'model_pearson':avg('model_pearson'),'mean_pearson':avg('mean_pearson'),
            'mean_mae_gain_over_stronger_case_baseline':statistics.mean(improvements),
            'group_bootstrap_95pct_ci':[boot[int(n_boot*.025)],boot[min(n_boot-1,int(n_boot*.975))]],
            'limitations':'No biological independence, provenance, split leakage, or model identity is established by scoring alone.'}

def fixture(model):
    return [dict(group=str(g),case='A',gene=str(i),observed_delta=y,mean_delta=b,model_delta=m)
            for g in range(4) for i,(y,b,m) in enumerate(zip([-2,1,3],[-1,0,1],model))]
class Tests(unittest.TestCase):
    def test_exact(self):
        r=evaluate(fixture([-2,1,3])); self.assertEqual(r['model_mae'],0); self.assertGreater(r['group_bootstrap_95pct_ci'][0],0)
    def test_bad(self):
        r=evaluate(fixture([2,-1,-3])); self.assertLess(r['group_bootstrap_95pct_ci'][1],0)
    def test_tie(self):
        self.assertEqual(evaluate(fixture([-1,0,1]))['mean_mae_gain_over_stronger_case_baseline'],0)
    def test_duplicate(self):
        a=fixture([-2,1,3]); self.assertRaises(ValueError,evaluate,a+a[:1])
    def test_nan(self):
        a=fixture([-2,1,3]); a[0]['model_delta']='nan'; self.assertRaises(ValueError,evaluate,a)
    def test_pseudoreplication(self):
        a=fixture([-2,1,3]); self.assertRaises(ValueError,evaluate,a[:3])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('csv',nargs='?'); p.add_argument('--self-test',action='store_true'); a=p.parse_args()
    if a.self_test:
        unittest.main(argv=['self-test'],verbosity=2)
    else:
        if not a.csv: p.error('supply measured CSV or --self-test')
        path=Path(a.csv)
        with path.open(newline='',encoding='utf-8-sig') as f: r=evaluate(csv.DictReader(f))
        r['input_sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
        print(json.dumps(r,indent=2,allow_nan=False))
