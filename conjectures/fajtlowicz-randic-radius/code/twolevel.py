import networkx as nx, itertools, sys
def analyze(C,S,label):
    d={v:C.degree(v)+(v in S) for v in C}
    lm=all((v in S) or any(d[u]<d[v] for u in C[v]) for v in C)
    a33=not any(d[u]==3 and d[v]==3 for u,v in C.edges())
    Phi=sum(1/d[w] for w in S)-sum(abs(1/d[u]-1/d[v]) for u,v in C.edges())
    sp=dict(nx.all_pairs_shortest_path_length(C))
    # max weight 2-packing via simple branch and bound
    V=sorted(C,key=lambda v:-C.degree(v)); w={v:C.degree(v)-2 for v in C}; best=[0]
    def rec(i,cur,chosen):
        if cur+sum(max(0,w[v]) for v in V[i:])<=best[0]: return
        if i==len(V): best[0]=max(best[0],cur); return
        v=V[i]
        if w[v]>0 and all(sp[v][u]>=3 for u in chosen): rec(i+1,cur+w[v],chosen+[v])
        rec(i+1,cur,chosen)
    rec(0,0,[])
    R=sum(1/max(d[u],d[v]) for u,v in C.edges())+sum(1/d[x] for x in S)
    # greedy leafy spanning tree lower bound: BFS from max degree vertex expanding high-degree first
    print(label,'n',len(C),'LM',lm,'A33',a33,'Phi=%.3f'%Phi,'B',best[0],'ThmE slack=%.3f'%(Phi+best[0]-2),"R'=%.3f"%R)
def build(t,k,leafp=True,leafq=False):
    C=nx.Graph(); p='p'
    for i in range(t): C.add_edge(p,('q',i))
    for i in range(t):
        j=(i+1)%t
        for a in range(k): C.add_edge(('q',i),('x',i,a)); C.add_edge(('x',i,a),('q',j))
    S={v for v in C if v[0]=='x'} if isinstance(p,str) else set()
    S={v for v in C if isinstance(v,tuple) and v[0]=='x'}
    if leafp: S.add(p)
    if leafq: S|={('q',i) for i in range(t)}
    return C,S
for t,k in [(4,2),(5,2),(6,2),(6,3),(8,3),(10,3),(10,5),(12,6)]:
    for lp in (True,False):
        for lq in (False,True):
            C,S=build(t,k,lp,lq); analyze(C,S,'t=%d k=%d leafp=%s leafq=%s'%(t,k,lp,lq))

def is_bag(C,S):
    H=nx.Graph(C)
    for v in S: H.add_edge(v,('L',v))
    d=dict(H.degree()); kap={v:sum(1 for u in H[v] if d[u]<d[v]) for v in C}
    if not nx.is_k_edge_connected(C,2): return False
    for u,v in C.edges():
        if d[u]<d[v]: u,v=v,u
        ku=kap[u]-(d[v]<d[u]); kv=kap[v]-(d[u]<d[v])
        if -1/d[u]+ku/(d[u]*(d[u]-1))+kv/(d[v]*(d[v]-1))<=1e-12: return False
    return True
print("--- bag check ---")
for t,k in [(10,5),(12,6),(14,7),(16,8)]:
    for lp in (True,False):
        for lq in (False,True):
            C,S=build(t,k,lp,lq)
            if is_bag(C,S): analyze(C,S,'BAG t=%d k=%d leafp=%s leafq=%s'%(t,k,lp,lq))
            else: print('not a bag: t=%d k=%d leafp=%s leafq=%s'%(t,k,lp,lq))
