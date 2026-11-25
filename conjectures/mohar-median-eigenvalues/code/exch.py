# Exchange-method refinement on top of orblp: add points where the dual F violates F >= indicator, re-solve.
import numpy as np, sys, json, subprocess
from orblp import run, LP
src=open('certify.py').read().split("if __name__ == '__main__':")[0]; exec(src)   # roots_check
from certify2 import cert_from_lp
def Fval(poly,logs,x):
    v=sum(poly[k]*x**k for k in range(5))
    for p,y in logs:
        pv=np.polyval(p,x); v=v-y*np.where(np.abs(pv)>1e-12,np.log(np.abs(np.where(np.abs(pv)>1e-12,pv,1.0))),0.0)
    return v
def refine(d,s1,s2,N=6001,iters=12,verbose=False):
    val,lp=run(d,s1,s2,N=N,rounds=30)
    a=np.sqrt(d-1)
    for it in range(iters):
        B,poly,logs=cert_from_lp(lp)
        xs=np.linspace(-d,d,400001); g=Fval(poly,logs,xs)-(xs< -a)
        bad=np.where(g< -1e-8)[0]
        if verbose: print(f"  exch {it}: LP={B:.6f} grid={len(lp.grid)} min(F-ind)={g.min():.2e} #viol={len(bad)}",flush=True)
        if len(bad)==0: break
        # add local minima of violations (subsample) and their neighbours
        pts=xs[bad]
        if len(pts)>400: pts=pts[np.linspace(0,len(pts)-1,400).astype(int)]
        lp.grid=np.unique(np.concatenate([lp.grid,pts]))
        lp.solve()
    B,poly,logs=cert_from_lp(lp)
    return B,poly,logs,lp
def cert_interval(d,s1,s2):
    B,poly,logs,lp=refine(d,s1,s2)
    if B>=0.5: return {'s1':s1,'s2':s2,'B':float(B),'bound':float(B),'ok':False}
    inp=f"{d} 1e-7\n"+" ".join(repr(float(t)) for t in poly)+f"\n{len(logs)}\n"+"".join(f"{float(y)!r} {len(p)-1} "+" ".join(str(int(round(c))) for c in p)+"\n" for p,y in logs)
    out=subprocess.run(['./verify'],input=inp,capture_output=True,text=True,timeout=900).stdout.split()
    worst=max(float(out[0]),1e-7); rw,rv=roots_check(d,poly,logs); tot=B+worst+rw
    return {'s1':s1,'s2':s2,'B':float(B),'deficiency':float(worst),'root_def':float(rw),'bound':float(tot),'ok':bool(tot<0.5),
            'poly':[float(t) for t in poly],'logs':[[[int(round(c)) for c in p],float(y)] for p,y in logs]}
if __name__=='__main__':
    d=int(sys.argv[1]); s1=float(sys.argv[2]); s2=float(sys.argv[3])
    B,poly,logs,lp=refine(d,s1,s2,verbose=True)
    print(f"d={d} [{s1},{s2}] refined LP bound {B:.6f}")
