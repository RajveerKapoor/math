import numpy as np, networkx as nx
rng=np.random.default_rng(1)
# 1) pinching formula check: T = 2m/n + tr(P Bb P S) equals 2(n-1)-2dH+2N-(4q+(1+dH)(2p+p0))/n
maxerr=0; maxcomp=-1e9
for trial in range(300):
    n=int(rng.integers(5,25)); p=rng.uniform(0.05,0.6)
    H=nx.gnp_random_graph(n,p,seed=int(rng.integers(1e9)))
    Ah=nx.to_numpy_array(H); Bb=np.eye(n)+Ah
    GA=np.ones((n,n))-np.eye(n)-Ah
    w,U=np.linalg.eigh(Bb); tol=1e-9
    S=U@np.diag(np.where(w>tol,1.0,np.where(w<-tol,-1.0,0.0)))@U.T
    P=np.eye(n)-np.ones((n,n))/n
    T=GA.sum()/n+np.trace(P@Bb@P@S)
    one=np.ones(n); c=U.T@one
    q=np.sum(np.where(w<-tol,-w,0)*c**2); pm=np.sum(np.where(w<-tol,1,0)*c**2); p0=np.sum(np.where(np.abs(w)<=tol,1,0)*c**2)
    dH=Ah.sum()/n; N=np.clip(-w,0,None).sum()
    F=2*(n-1)-2*dH+2*N-(4*q+(1+dH)*(2*pm+p0))/n
    maxerr=max(maxerr,abs(T-F))
    E=np.abs(np.linalg.eigvalsh(GA)).sum()
    assert E>=T-1e-9
    # per-component inequality q_K+(1+mu1)(p_K+p0_K) <= h_K(mu1-dbar_K)
    for comp in nx.connected_components(H):
        idx=sorted(comp); hK=len(idx)
        if hK<2: continue
        BK=Bb[np.ix_(idx,idx)]; wK,UK=np.linalg.eigh(BK); cK=UK.T@np.ones(hK)
        qK=np.sum(np.where(wK<-tol,-wK,0)*cK**2); pK=np.sum(np.where(wK<-tol,1,0)*cK**2); p0K=np.sum(np.where(np.abs(wK)<=tol,1,0)*cK**2)
        mu1=wK.max()-1; dK=(BK.sum()-hK)/hK
        maxcomp=max(maxcomp,qK+(1+mu1)*(pK+p0K)-hK*(mu1-dK))
print('pinching formula max abs error',maxerr,' per-component max(lhs-rhs)',maxcomp)
# 2) D=2 exceptions: G = complement(K + t K1), K in {P3,P4,P5,C4,C6}, 12<=n<8*m(K)
worst=1e9
for name,K in [('P3',nx.path_graph(3)),('P4',nx.path_graph(4)),('P5',nx.path_graph(5)),('C4',nx.cycle_graph(4)),('C6',nx.cycle_graph(6))]:
    k=K.number_of_nodes(); mK=K.number_of_edges()
    for n in range(max(12,k+1),8*mK):
        Ah=np.zeros((n,n)); Ah[:k,:k]=nx.to_numpy_array(K)
        GA=np.ones((n,n))-np.eye(n)-Ah
        ev=np.linalg.eigvalsh(GA); d=GA.sum(1)
        s=np.abs(ev).sum()-(d.max()+d.min())
        worst=min(worst,s)
    print(name,'checked n in [%d,%d)'%(max(12,k+1),8*mK),'min slack so far',round(worst,4))
# 3) r(x) >= 1/(2(x+1)) and decreasing (numerical sanity)
x=np.geomspace(1.0001,1e8,10**6); r=(x-1-np.log(x))/(x*x-1-2*np.log(x))
print('min r*2(x+1)',(r*2*(x+1)).min(),' decreasing',np.all(np.diff(r)<0))
