# Independent re-implementation of the deficiency check in mpmath interval arithmetic (40 digits).
import sys, json, mpmath as mp
from mpmath import iv
mp.mp.dps=40; iv.dps=40
def lowerF(lo,hi,c,logs):
    X=iv.mpf([lo,hi]); v=iv.mpf(0)
    for k in range(len(c)-1,-1,-1): v=v*X+iv.mpf(c[k])
    lb=v.a
    for p,y in logs:
        pv=iv.mpf(0)
        for cc in p: pv=pv*X+iv.mpf(cc)
        mx=max(abs(pv.a),abs(pv.b))
        if mx>0: lb=(iv.mpf(lb)-iv.mpf(y)*iv.log(iv.mpf(mx))).a
    return lb
def check(d,c,logs,N=4000,delta=mp.mpf('1e-7')):
    a=mp.sqrt(d-1); worst=mp.mpf(0); stack=[(mp.mpf(-d)+mp.mpf(2*d)*i/N, mp.mpf(-d)+mp.mpf(2*d)*(i+1)/N,0) for i in range(N)]; cnt=0
    while stack:
        lo,hi,dep=stack.pop(); cnt+=1
        need=1 if lo< -a else 0
        lb=lowerF(lo,hi,c,logs)
        if lb>=need-delta: continue
        mid=(lo+hi)/2; fm=lowerF(mid,mid,c,logs)
        if dep>=45 or (need-lb)<=1.1*(need-fm)+mp.mpf('1e-9'):
            worst=max(worst,need-lb); continue
        if lo< -a<hi: stack+= [(lo,-a,dep+1),(-a,hi,dep+1)]
        else: stack+= [(lo,mid,dep+1),(mid,hi,dep+1)]
    return max(worst,delta),cnt
J=json.load(open(sys.argv[1])); d=J['d']
for r in J['certified']:
    w,cnt=check(d,r['poly'],r['logs'])
    print(f"d={d} s=[{r['s1']:.4f},{r['s2']:.4f}]: mpmath deficiency {float(w):.3e} (C verifier {r['deficiency']:.3e}) over {cnt} intervals",flush=True)
