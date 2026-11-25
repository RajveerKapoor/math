# cores: 2-connected graphs on 4..6 vertices that are not cycles (so results are not cacti); attach to each core vertex
# t in {0,1,2} pendant triangles and p in {0,1,2} pendant edges (or a pendant P3 when p==3). Emit graph6 (n<=32).
import networkx as nx, itertools, subprocess, sys
cores=[]
for k in (4,5,6):
    for g in subprocess.run(['nauty-geng','-Cq',str(k)],capture_output=True,text=True).stdout.split():
        H=nx.from_graph6_bytes(g.encode())
        if all(d==2 for _,d in H.degree()): continue
        cores.append(H)
opts=[(t,p) for t in (0,1,2) for p in (0,1,2,3)]
maxv=int(sys.argv[1]) if len(sys.argv)>1 else 5
out=sys.stdout
for H in cores:
    k=H.number_of_nodes()
    if k>maxv: continue
    for ch in itertools.product(range(len(opts)),repeat=k):
        G=H.copy(); nxt=k
        for v in range(k):
            t,p=opts[ch[v]]
            for _ in range(t): G.add_edges_from([(v,nxt),(v,nxt+1),(nxt,nxt+1)]); nxt+=2
            if p in (1,2):
                for _ in range(p): G.add_edge(v,nxt); nxt+=1
            if p==3: G.add_edges_from([(v,nxt),(nxt,nxt+1)]); nxt+=2
        if nxt<=32: out.write(nx.to_graph6_bytes(G,header=False).decode())
