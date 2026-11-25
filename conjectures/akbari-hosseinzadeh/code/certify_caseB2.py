# Rigorous (up to float rounding) cell certification of Case B2:
# n>=12, D=n-1-delta>=3, delta>=2, eps in [0, min(D-1/4, ln n)) (eps >= ln n is trivial),
# worst case Delta=n-1:  Psi(eps) = [eps - ln(delta+eps)] + K(eps) > 0,
# K(eps) = r(min(rho,D+1)) * max(0,(delta-1)(n-1-rho)), rho=(delta-1+sqrt((delta+1)^2+4 n eps))/2
# first bracket increasing in eps, K decreasing => on [a,b]: Psi >= inc(a)+K(b)
import numpy as np, sys
def r(x):
    x=np.asarray(x,float); out=np.full(x.shape,0.25); m=np.abs(x-1)>1e-9
    out[m]=(x[m]-1-np.log(x[m]))/(x[m]**2-1-2*np.log(x[m])); return out
def K(n,de,D,eps):
    rho=(de-1+np.sqrt((de+1.0)**2+4.0*n*eps))/2
    return r(np.minimum(rho,D+1.0))*np.maximum(0.0,(de-1)*(n-1-rho))
def inc(de,eps): return eps-np.log(de+eps)
n0,n1=int(sys.argv[1]),int(sys.argv[2])
worst=(1e9,None); totcells=0
for n in range(n0,n1+1):
    de=np.arange(2,n-3)          # delta <= n-4  <=> D>=3
    D=n-1-de
    top=np.minimum(D-0.25,np.log(n))
    ncell=8
    while True:
        t=np.linspace(0,1,ncell+1)[None,:]
        grid=top[:,None]*t
        a=grid[:,:-1]; b=grid[:,1:]
        lb=inc(de[:,None],a)+K(n,de[:,None],D[:,None],b)
        totcells+=lb.size
        mn=lb.min(1)
        bad=mn<=1e-9
        if not bad.any(): break
        if ncell>=4096:
            print('FAIL n',n,'deltas',de[bad][:10],'min',mn[bad][:10]); break
        # refine only bad rows
        de=de[bad]; D=D[bad]; top=top[bad]; ncell*=2
    m=float(mn.min()) if len(mn) else 1e9
    if m<worst[0]: worst=(m,n)
    if n%100==0: print('n',n,'worst so far',worst,'cells',totcells,flush=True)
print('DONE',n0,n1,'global min cell lower bound',worst,'cells',totcells)
