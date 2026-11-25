# For graphs H with clique number r (=omega), maximize over vertex weights d>0:
#   R(d) = sum_{i<=l} lambda_i(D^1/2 A D^1/2)^2 / (d^T A d),  l=min(r, n_+(A))
# ELW conjecture for blowups of H  <=>  R(d) <= 1-1/r for all d.
import numpy as np, networkx as nx, subprocess, sys
from scipy.optimize import minimize
n=int(sys.argv[1]); rtarget=int(sys.argv[2]); trials=int(sys.argv[3]) if len(sys.argv)>3 else 6
rng=np.random.default_rng(0)
def R(z,A,l):
    d=np.exp(z); s=np.sqrt(d)
    M=s[:,None]*A*s[None,:]
    ev=np.linalg.eigvalsh(M)[::-1]
    return (ev[:l]**2).sum()/(d@A@d)
res_,mod_=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,1)
p=subprocess.Popen(['nauty-geng','-q',str(n),'%d/%d'%(res_,mod_)],stdout=subprocess.PIPE,text=True)
best=(-1,None); cnt=0
for line in p.stdout:
    G=nx.from_graph6_bytes(line.strip().encode())
    if G.number_of_edges()==0: continue
    om=max(len(c) for c in nx.find_cliques(G))
    if om!=rtarget: continue
    A=nx.to_numpy_array(G)
    npos=(np.linalg.eigvalsh(A)>1e-9).sum(); l=min(om,npos)
    if l<3: continue
    cnt+=1
    b0=R(np.zeros(n),A,l); bz=np.zeros(n)
    for t in range(trials):
        z0=-np.abs(rng.normal(0,1.5,n))
        try:
            res=minimize(lambda z:-R(z,A,l),z0,method='L-BFGS-B',bounds=[(-12,0)]*n,options={'maxiter':300})
        except Exception:
            continue
        if -res.fun>b0: b0=-res.fun; bz=res.x
    if b0>best[0]:
        best=(b0,line.strip(),np.round(np.exp(bz)/np.exp(bz).max(),4),l)
    if b0>1-1/rtarget+1e-7: print('VIOLATION',line.strip(),b0,np.round(np.exp(bz)/np.exp(bz).max(),4),flush=True)
print('n',n,'r',rtarget,'graphs',cnt,'best R',best,'bound',1-1/rtarget,flush=True)
