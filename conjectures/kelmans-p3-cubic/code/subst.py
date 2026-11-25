import networkx as nx, itertools, subprocess, sys
P=nx.petersen_graph()
def pstar():
    G=P.copy(); G.remove_node(0); nb=sorted(P[0]); return G,nb   # degree-2 vertices = nb
def substitute(H,S):
    G=nx.Graph(); 
    for u,v in H.edges():
        G.add_edge(('h',u),('h',v))
    for v in S:
        PS,nb=pstar()
        nbrs=sorted(H[v])
        G.remove_node(('h',v))
        for a,b in PS.edges(): G.add_edge(('p',v,a),('p',v,b))
        for i,u in enumerate(nbrs):
            # connect degree-2 vertex nb[i] of the copy to u's representative: if u is also substituted, connect to the copy of u at the appropriate degree-2 vertex
            G.add_edge(('p',v,nb[i]),('h',u) if u not in S else None)
    # fix edges between two substituted vertices
    return G
def build(H,S):
    # cleaner: each vertex v in S becomes a P*; for each H-edge uv, connect "port" of u toward v with port of v toward u
    G=nx.Graph(); port={}
    for v in H:
        if v in S:
            PS,nb=pstar()
            for a,b in PS.edges(): G.add_edge((v,a),(v,b))
            for i,u in enumerate(sorted(H[v])): port[(v,u)]=(v,nb[i])
        else:
            G.add_node((v,'c'))
            for u in H[v]: port[(v,u)]=(v,'c')
    for u,v in H.edges(): G.add_edge(port[(u,v)],port[(v,u)])
    return nx.convert_node_labels_to_integers(G)
out=set()
maxn=int(sys.argv[1])
for nh in (4,6,8):
    gs=subprocess.run(['nauty-geng','-cq','-d3','-D3',str(nh)],capture_output=True,text=True).stdout.split()
    for g in gs:
        H=nx.from_graph6_bytes(g.encode())
        if nx.node_connectivity(H)<3: continue
        for k in range(1,nh+1):
            if nh-k+9*k>maxn: break
            for S in itertools.combinations(sorted(H),k):
                G=build(H,set(S))
                c=subprocess.run(['nauty-labelg','-q'],input=nx.to_graph6_bytes(G,header=False),capture_output=True).stdout.decode().strip()
                out.add(c)
print("\n".join(sorted(out,key=len)))
