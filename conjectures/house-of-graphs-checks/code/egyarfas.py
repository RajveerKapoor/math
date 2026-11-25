import networkx as nx, sys
sys.setrecursionlimit(10000)
def has_cycle_len(G,L,limit=2*10**6):
    # DFS for a cycle of length exactly L (simple), start at smallest vertex of the cycle
    nodes=sorted(G); cnt=[0]
    for s in nodes:
        stack=[(s,[s],{s})]
        def dfs(v,path,vis):
            cnt[0]+=1
            if cnt[0]>limit: raise TimeoutError
            if len(path)==L:
                return s in G[v]
            for u in G[v]:
                if u>s and u not in vis:
                    vis.add(u); path.append(u)
                    if dfs(u,path,vis): return True
                    path.pop(); vis.remove(u)
            return False
        if dfs(s,[s],{s}): return True
    return False
cnt=0; bad=0; unk=0
for line in open('all/hog_all.g6'):
    gid,n,g=line.split(); n=int(n)
    G=nx.from_graph6_bytes(g.encode())
    if G.number_of_nodes()<4 or min(d for _,d in G.degree())<3: continue
    cnt+=1; found=False; unknown=False
    for L in (4,8,16,32,64,128):
        if L>n: break
        try:
            if has_cycle_len(G,L): found=True; break
        except TimeoutError: unknown=True
    if not found:
        if unknown: unk+=1; print('EG undecided',gid,n,flush=True)
        else: bad+=1; print('ERDOS-GYARFAS COUNTEREXAMPLE',gid,n,flush=True)
print('min-degree>=3 graphs',cnt,'counterexamples',bad,'undecided',unk)
