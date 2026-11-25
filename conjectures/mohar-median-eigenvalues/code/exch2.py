# Alternate column generation (on the current, refined grid) and exchange refinement until the refined bound is < 1/2 or stalls.
import numpy as np, sys, json, subprocess
from orblp import LP, pools
src=open('certify.py').read().split("if __name__ == '__main__':")[0]; exec(src)   # roots_check
from certify2 import cert_from_lp
from exch import Fval
def targeted(at, maxk=6, maxdeg=4):
    # cluster atom locations, form products over combinations of cluster centres, scale by k, round to integers
    import itertools
    xs=sorted(t for t,u in at)
    cl=[]
    for t in xs:
        if cl and abs(t-cl[-1][-1])<0.06: cl[-1].append(t)
        else: cl.append([t])
    cen=[float(np.mean(c)) for c in cl]
    out=[]
    for m in range(1,maxdeg+1):
        for comb in itertools.combinations_with_replacement(range(len(cen)),m):
            base=np.poly([cen[i] for i in comb])
            for k in range(1,maxk+1):
                p=np.round(k*base)
                if p[0]!=0: out.append(p)
    return out
def lll_candidates(at, degs=(3,4,5,6,7,8,9,10), scales=(1e3,1e4,1e5)):
    from sympy.polys.matrices import DomainMatrix
    from sympy import ZZ
    xs=np.array([t for t,u in at]); ws=np.sqrt(np.array([u for t,u in at]))
    out=[]
    for m in degs:
        for S in scales:
            rows=[]
            for j in range(m+1):        # coefficient of x^j
                rows.append([1 if k==j else 0 for k in range(m+1)]+[int(round(S*w*x**j)) for x,w in zip(xs,ws)])
            try:
                R=DomainMatrix([[ZZ(v) for v in r] for r in rows],(m+1,m+1+len(xs)),ZZ).lll().to_Matrix()
            except Exception:
                continue
            for i in range(R.rows):
                c=[int(R[i,k]) for k in range(m+1)]
                if any(c[1:]) and c[-1]!=0 or any(c):
                    p=np.array(c[::-1],dtype=float); p=np.trim_zeros(p,'f')
                    if len(p)>=2: out.append(p if p[0]>0 else -p)
    return out
def cheb_candidates(at, degs=(4,5,6,8,10,12), scales=(1e2,1e3,1e4), d=None):
    # integer-Chebyshev style: LLL with sample points spread over each atom cluster (weights = cluster masses)
    from sympy.polys.matrices import DomainMatrix
    from sympy import ZZ
    xs=sorted(at); cl=[]
    for t,u in xs:
        if cl and abs(t-cl[-1][-1][0])<0.08: cl[-1].append((t,u))
        else: cl.append([(t,u)])
    pts=[];ws=[]
    for c in cl:
        lo=min(t for t,u in c)-0.01; hi=max(t for t,u in c)+0.01; w=sum(u for t,u in c)
        if abs(hi-lo)<0.03 and abs(round((lo+hi)/2)-(lo+hi)/2)<0.02: continue   # integer atoms (e.g. Perron) are exact eigenvalues
        for t in np.linspace(lo,hi,5): pts.append(t); ws.append(np.sqrt(w))
    out=[]
    if not pts: return out
    for m in degs:
        for S in scales:
            rows=[[1 if k==j else 0 for k in range(m+1)]+[int(round(S*w*x**j)) for x,w in zip(pts,ws)] for j in range(m+1)]
            try: R=DomainMatrix([[ZZ(v) for v in r] for r in rows],(m+1,m+1+len(pts)),ZZ).lll().to_Matrix()
            except Exception: continue
            for i in range(R.rows):
                c=[int(R[i,k]) for k in range(m+1)]
                p=np.trim_zeros(np.array(c[::-1],dtype=float),'f')
                if len(p)>=2: out.append(p if p[0]>0 else -p)
    return out
def colgen_round(lp,P):
    at=lp.atoms(); best=[]
    T=targeted(at)+lll_candidates(at)+cheb_candidates(at)
    for p in T:
        v=0.0
        for t,u in at:
            pv=abs(np.polyval(p,t)); v+=u*(0.0 if pv<1e-9 else np.log(pv))
        best.append((v,p))
    for deg,Pm in P:
        V=np.zeros(len(Pm))
        for t,u in at:
            pv=np.abs(Pm@(t**np.arange(deg,-1,-1))); V+=u*np.where(pv<1e-9,0.0,np.log(np.maximum(pv,1e-300)))
        for k in np.argsort(V)[:3]: best.append((V[k],Pm[k]))
    best.sort(key=lambda z:z[0]); added=0
    for v,p in best[:4]:
        if v< -1e-8: lp.add_poly(np.trim_zeros(p,'f').astype(int)); added+=1
    return added
def exchange(lp,a,d,maxit=8):
    for it in range(maxit):
        B,poly,logs=cert_from_lp(lp)
        xs=np.linspace(-d,d,400001); g=Fval(poly,logs,xs)-(xs< -a); bad=np.where(g< -1e-9)[0]
        if len(bad)==0: return
        pts=xs[bad]
        if len(pts)>400: pts=pts[np.linspace(0,len(pts)-1,400).astype(int)]
        n0=len(lp.grid); lp.grid=np.unique(np.concatenate([lp.grid,pts]))
        if len(lp.grid)==n0: return
        lp.solve()
def refine2(d,s1,s2,N=6001,outer=20,specs=None,verbose=False):
    import os
    big=os.environ.get('POOL','')
    if not specs and big=='L': specs=[(1,3*d),(2,4*d),(3,12),(4,6),(5,3),(6,2)]
    if not specs and big=='XL': specs=[(1,3*d),(2,6*d),(3,14),(4,7),(5,3),(6,2)]
    if not specs and big=='XXL': specs=[(1,4*d+8),(2,8*d+8),(3,16),(4,8),(5,4),(6,2),(7,2)]
    if not specs and big=='X3': specs=[(1,4*d+8),(2,10*d+10),(3,18),(4,9),(5,4),(6,3),(7,2),(8,1)]
    specs=specs or [(1,max(12,2*d)),(2,max(10,2*d)),(3,8),(4,5),(5,3)]
    P=list(pools(d,specs)); lp=LP(d,s1,s2,N); lp.solve(); a=np.sqrt(d-1); last=None
    for o in range(outer):
        for _ in range(6):
            if lp.solve()<0.5-3e-3: break
            if not colgen_round(lp,P): break
        lp.solve(); exchange(lp,a,d)
        B,poly,logs=cert_from_lp(lp)
        if verbose: print(f"  outer {o}: refined bound {B:.6f} polys={len(lp.polys)} grid={len(lp.grid)}",flush=True)
        if B<0.5-1e-6: break
        if last is not None and B>last-1e-7:
            # stalled: one more colgen round on refined grid
            if not colgen_round(lp,P): break
        last=B
    return cert_from_lp(lp)+(lp,)
def cert_interval(d,s1,s2):
    B,poly,logs,lp=refine2(d,s1,s2)
    if B>=0.5: return {'s1':s1,'s2':s2,'B':float(B),'bound':float(B),'ok':False}
    inp=f"{d} 1e-7\n"+" ".join(repr(float(t)) for t in poly)+f"\n{len(logs)}\n"+"".join(f"{float(y)!r} {len(p)-1} "+" ".join(str(int(round(c))) for c in p)+"\n" for p,y in logs)
    out=subprocess.run(['./verify'],input=inp,capture_output=True,text=True,timeout=900).stdout.split()
    worst=max(float(out[0]),1e-7); rw,rv=roots_check(d,poly,logs); tot=B+worst+rw
    return {'s1':s1,'s2':s2,'B':float(B),'deficiency':float(worst),'root_def':float(rw),'bound':float(tot),'ok':bool(tot<0.5),
            'poly':[float(t) for t in poly],'logs':[[[int(round(c)) for c in p],float(y)] for p,y in logs]}
if __name__=='__main__':
    d=int(sys.argv[1]); s1=float(sys.argv[2]); s2=float(sys.argv[3])
    B,poly,logs,lp=refine2(d,s1,s2,verbose=True); print(f"d={d} [{s1},{s2}] bound {B:.6f}")
