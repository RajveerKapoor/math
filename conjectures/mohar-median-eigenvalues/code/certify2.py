# Rigorous certification using the VALID orbit LP (orblp.py) + C interval verifier + exact orbit check.
import sys, json, subprocess, numpy as np
from orblp import run
src=open('certify.py').read().split("if __name__ == '__main__':")[0]; exec(src)   # brings roots_check
def cert_from_lp(lp):
    r=lp.r; u=r.eqlin.marginals; v=r.ineqlin.marginals
    rhs=[lp.s2,-lp.s1,0.0,-(2*lp.s1**2-lp.s1)]+[0.0]*len(lp.polys)
    B=-u[0]-sum(vk*b for vk,b in zip(v,rhs))
    poly=np.zeros(5); poly[0]=-u[0]; poly[1]=-u[1]
    poly[2]+= -v[0]*1.0; poly[2]+= -v[1]*(-1.0); poly[3]+= -v[2]*(-1.0); poly[4]+= -v[3]*(-1.0)
    logs=[(p,-vk) for p,vk in zip(lp.polys,v[4:]) if -vk>1e-14]
    return B,poly,logs
def cert_interval(d,s1,s2,N=6001):
    val,lp=run(d,s1,s2,N=N,rounds=30)
    if lp.r.status!=0: return {'s1':s1,'s2':s2,'bound':1.0,'ok':False}
    B,poly,logs=cert_from_lp(lp)
    if B>=0.5: return {'s1':s1,'s2':s2,'B':float(B),'bound':float(B),'ok':False}
    inp=f"{d} 1e-6\n"+" ".join(repr(float(t)) for t in poly)+f"\n{len(logs)}\n"+"".join(f"{float(y)!r} {len(p)-1} "+" ".join(str(int(round(c))) for c in p)+"\n" for p,y in logs)
    out=subprocess.run(['./verify'],input=inp,capture_output=True,text=True,timeout=900).stdout.split()
    worst=max(float(out[0]),1e-6); rw,rv=roots_check(d,poly,logs)
    tot=B+worst+rw
    return {'s1':s1,'s2':s2,'B':float(B),'deficiency':float(worst),'root_def':float(rw),'bound':float(tot),'ok':bool(tot<0.5),
            'poly':[float(t) for t in poly],'logs':[[[int(round(c)) for c in p],float(y)] for p,y in logs]}
if __name__=='__main__':
    d=int(sys.argv[1]); maxdepth=int(sys.argv[2]) if len(sys.argv)>2 else 7
    todo=[(d-1.0,float(d),0)]; done=[]; fail=[]
    while todo:
        s1,s2,dep=todo.pop(); res=cert_interval(d,s1,s2)
        if res['ok']: done.append(res); continue
        if dep>=maxdepth: fail.append((s1,s2,res['bound'])); continue
        m=(s1+s2)/2; todo+=[(s1,m,dep+1),(m,s2,dep+1)]
    done.sort(key=lambda r:r['s1'])
    json.dump({'d':d,'certified':done,'failed':fail},open(f'cert2_d{d}.json','w'))
    print(f"d={d}: {'PROVED: for every graph with max degree <= '+str(d)+' and average degree in [d-1,d], P(X<-sqrt(d-1)) < 1/2' if not fail else 'NOT complete'}; intervals={len(done)}; max bound={max((r['bound'] for r in done),default=None)}; #failed={len(fail)}",flush=True)
