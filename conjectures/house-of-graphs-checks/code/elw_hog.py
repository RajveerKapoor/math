import networkx as nx, numpy as np, time
worst=(-9,None); cnt=0; viol=0; skipped=0
for line in open('all/hog_all.g6'):
    gid,n,g=line.split(); n=int(n)
    G=nx.from_graph6_bytes(g.encode()); m=G.number_of_edges()
    if m==0: continue
    t=time.time()
    try:
        om=max(len(c) for c in nx.find_cliques(G))
    except Exception: skipped+=1; continue
    ev=np.sort(np.linalg.eigvalsh(nx.to_numpy_array(G)))[::-1]
    npos=int((ev>1e-9).sum()); l=min(om,npos)
    lhs=float((ev[:l]**2).sum()); rhs=2*(1-1/om)*m
    cnt+=1; d=lhs-rhs
    if d>1e-7: viol+=1; print('ELW VIOLATION',gid,n,om,l,lhs,rhs,flush=True)
    if d>worst[0]: worst=(d,gid,n,om,l)
print('graphs',cnt,'violations',viol,'skipped',skipped,'max LHS-RHS',worst)
