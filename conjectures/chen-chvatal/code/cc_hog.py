import numpy as np, networkx as nx, sys
from scipy.sparse.csgraph import shortest_path
worst=(10**9,None); tested=0; nouni=0; viol=0
for line in open(sys.argv[1]):
    gid,n,g=line.split(); n=int(n)
    if n<4: continue
    G=nx.from_graph6_bytes(g.encode())
    if not nx.is_connected(G): continue
    D=shortest_path(nx.to_scipy_sparse_array(G),unweighted=True).astype(np.int32); tested+=1
    # B[a,b,x] = x in line(a,b)
    Dab=D[:,:,None]; Dax=D[:,None,:]; Dbx=D[None,:,:]
    B=(Dax+Dbx==Dab)|(Dax+Dab==Dbx)|(Dab+Dbx==Dax)
    iu=np.triu_indices(n,1); L=B[iu[0],iu[1],:]
    if L.all(axis=1).any(): continue
    nouni+=1; k=len(np.unique(np.packbits(L,axis=1),axis=0))
    if k<n: viol+=1; print('CC VIOLATION',gid,n,k,flush=True)
    if k-n<worst[0]: worst=(k-n,gid,n,k)
print('tested',tested,'no-universal-line',nouni,'violations',viol,'min(lines-n)',worst,flush=True)
