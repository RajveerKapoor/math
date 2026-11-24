import numpy as np, networkx as nx
rng=np.random.default_rng(7)
f=lambda x: x-1-np.log(x); g=lambda x: x*x-1-2*np.log(x)
def r(x): return 0.25 if abs(x-1)<1e-12 else f(x)/g(x)
worstA=1e9; worstH=1e9; worstW=1e9; cnt=0
for t in range(4000):
    n=int(rng.integers(4,40)); p=rng.uniform(0.1,0.95)
    G=nx.gnp_random_graph(n,p,seed=int(rng.integers(1e9)))
    if not nx.is_connected(G): continue
    A=nx.to_numpy_array(G); ev=np.linalg.eigvalsh(A)
    d=A.sum(1); de=d.min(); m2=d.sum()
    l1=ev[-1]; X=m2-n*de
    rho=(de-1+np.sqrt((de+1)**2+4*X))/2
    worstH=min(worstH,rho-l1)                  # HSF: rho>=l1
    M=np.abs(ev[:-1]).max(); worstW=min(worstW,(n-de)-M)  # Weyl: M<=n-delta
    if np.abs(ev).min()<1e-8: continue
    cnt+=1
    E=np.abs(ev).sum()
    for kap in [0, r(M), r(min(l1,n-de)), r(min(rho,n-de))]:
        bnd=l1+n-1-np.log(l1)+kap*((m2-n)-g(l1))
        worstA=min(worstA,E-bnd)
print('nonsingular samples',cnt,'min(E - LemmaA bound)',worstA,'min(rho-l1)',worstH,'min((n-delta)-M)',worstW)
