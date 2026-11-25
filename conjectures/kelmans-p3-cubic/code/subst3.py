# G = host H (3-connected cubic, 4/6/8 vertices) with 3 vertices replaced by 3-port fragments F=G'-v (G' non-Hamiltonian cubic).
# Each such G is non-traceable (each fragment must hold an end of any Hamiltonian path). All port permutations tried.
import networkx as nx, itertools, subprocess, sys
frags=[]
for line in open('frags.txt'):
    if line.startswith('#'): continue
    g,v=line.split(); G=nx.from_graph6_bytes(g.encode()); v=int(v); P=sorted(G[v]); F=G.copy(); F.remove_node(v); frags.append((F,P))
size=[F.number_of_nodes() for F,_ in frags]
target=int(sys.argv[1])
hosts=[]
for nh in (4,6,8):
    for g in subprocess.run(['nauty-geng','-cq','-d3','-D3',str(nh)],capture_output=True,text=True).stdout.split():
        H=nx.from_graph6_bytes(g.encode())
        if nx.node_connectivity(H)>=3: hosts.append(H)
out=set(); batch=[]
def flush():
    global batch
    if batch:
        res=subprocess.run(['nauty-labelg','-q'],input=('\n'.join(batch)+'\n').encode(),capture_output=True).stdout.decode().split(); out.update(res); batch=[]
perms=list(itertools.permutations(range(3)))
mins=min(size)
combos={k:[ch for ch in itertools.product(range(len(frags)),repeat=k) if sum(size[c] for c in ch)<=target] if k*mins<=target else [] for k in (3,4)}
for H in hosts:
    nh=H.number_of_nodes()
    for k in (3,4):
        for S in itertools.combinations(sorted(H),k):
            for ch in combos[k]:
                if nh-k+sum(size[c] for c in ch)!=target: continue
                for pp in itertools.product(perms,repeat=k):
                    G=nx.Graph(); port={}
                    for v in H:
                        if v in S:
                            i=S.index(v); F,P=frags[ch[i]]
                            G.add_edges_from(((v,a),(v,b)) for a,b in F.edges())
                            for j,u in enumerate(sorted(H[v])): port[(v,u)]=(v,P[pp[i][j]])
                        else:
                            G.add_node((v,'c'))
                            for u in H[v]: port[(v,u)]=(v,'c')
                    G.add_edges_from((port[(u,v)],port[(v,u)]) for u,v in H.edges())
                    batch.append(nx.to_graph6_bytes(nx.convert_node_labels_to_integers(G),header=False).decode().strip())
                    if len(batch)>=5000: flush()
flush()
good=[g for g in sorted(out) if nx.node_connectivity(nx.from_graph6_bytes(g.encode()))>=3]
print('# n=%d distinct=%d 3-connected=%d'%(target,len(out),len(good)),flush=True)
print('\n'.join(good))
