# Certification with a per-d polynomial bank (seeded from a wide run near s=d; hardest intervals first; successes feed the bank).
import sys, json, subprocess, numpy as np, os
import exch2
from exch2 import refine2, colgen_round, exchange
from orblp import LP, pools
src=open('certify.py').read().split("if __name__ == '__main__':")[0]; exec(src)   # roots_check
from certify2 import cert_from_lp
d=int(sys.argv[1]); maxdepth=int(sys.argv[2]) if len(sys.argv)>2 else 10
bank=[]
def solve_interval(s1,s2):
    specs=None
    B,poly,logs,lp=None,None,None,None
    # LP seeded with bank polys
    import os
    big=os.environ.get('POOL','')
    sp={'XL':[(1,3*d),(2,6*d),(3,14),(4,7),(5,3),(6,2)],'XXL':[(1,4*d+8),(2,8*d+8),(3,16),(4,8),(5,4),(6,2),(7,2)]}.get(big,[(1,max(12,2*d)),(2,max(10,2*d)),(3,8),(4,5),(5,3)])
    P=list(pools(d,sp)); lp=LP(d,s1,s2,6001)
    for p in bank: lp.add_poly(p)
    lp.solve(); a=np.sqrt(d-1); last=None
    for o in range(20):
        for _ in range(6):
            if lp.solve()<0.5-3e-3: break
            if not colgen_round(lp,P): break
        lp.solve(); exchange(lp,a,d)
        B,poly,logs=cert_from_lp(lp)
        if B<0.5-1e-6: break
        if last is not None and B>last-1e-7:
            if not colgen_round(lp,P): break
        last=B
    return cert_from_lp(lp)+(lp,)
def cert_interval(s1,s2):
    B,poly,logs,lp=solve_interval(s1,s2)
    if B>=0.5: return {'s1':s1,'s2':s2,'B':float(B),'bound':float(B),'ok':False},lp
    inp=f"{d} 1e-7\n"+" ".join(repr(float(t)) for t in poly)+f"\n{len(logs)}\n"+"".join(f"{float(y)!r} {len(p)-1} "+" ".join(str(int(round(c))) for c in p)+"\n" for p,y in logs)
    out=subprocess.run(['./verify'],input=inp,capture_output=True,text=True,timeout=900).stdout.split()
    worst=max(float(out[0]),1e-7); rw,rv=roots_check(d,poly,logs); tot=B+worst+rw
    return {'s1':s1,'s2':s2,'B':float(B),'deficiency':float(worst),'root_def':float(rw),'bound':float(tot),'ok':bool(tot<0.5),
            'poly':[float(t) for t in poly],'logs':[[[int(round(c)) for c in p],float(y)] for p,y in logs]},lp
# seed bank from a wide run at the top
B,poly,logs,lp=refine2(d,d-0.02,d)
bank=[np.array(p).astype(int) for p in lp.polys[1:]]
todo=[(d-1.0,float(d),0)]; done=[]; fail=[]
while todo:
    todo.sort(key=lambda t:-t[1])          # hardest (largest s) first
    s1,s2,dep=todo.pop(0); res,lpi=cert_interval(s1,s2)
    if res['ok']:
        done.append(res)
        for p in lpi.polys[1:]:
            if not any(len(p)==len(q) and np.all(p==q) for q in bank): bank.append(np.array(p).astype(int))
        continue
    if dep>=maxdepth: fail.append((s1,s2,res['bound'])); continue
    m=(s1+s2)/2; todo+=[(s1,m,dep+1),(m,s2,dep+1)]
done.sort(key=lambda r:r['s1'])
json.dump({'d':d,'certified':done,'failed':fail},open(f'cert5_d{d}.json','w'))
mx=max((r['bound'] for r in done),default=None)
print(f"d={d}: {'PROVED' if not fail else 'NOT complete'} intervals={len(done)} max_bound={mx} bank={len(bank)} failed={fail[:3]}",flush=True)
