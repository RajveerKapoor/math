# grow quadrangulations: insert a degree-2 vertex across a face diagonal; canonicalize with nauty-labelg
import networkx as nx, sys, subprocess
inp=sys.argv[1]; out=sys.argv[2]
res=set()
lines=open(inp).read().split()
buf=[]
for s in lines:
    Q=nx.from_graph6_bytes(s.encode()); n=Q.number_of_nodes()
    ok,emb=nx.check_planarity(Q); seen=set()
    for u,v in emb.edges():
        if (u,v) in seen: continue
        f=emb.traverse_face(u,v,mark_half_edges=seen)
        if len(f)!=4: continue
        for a,c in [(f[0],f[2]),(f[1],f[3])]:
            G=Q.copy(); G.add_edge(n,a); G.add_edge(n,c)
            buf.append(nx.to_graph6_bytes(G,header=False).decode().strip())
p=subprocess.run(['nauty-labelg','-q'],input='\n'.join(buf)+'\n',capture_output=True,text=True)
canon=set(p.stdout.split())
open(out,'w').write('\n'.join(sorted(canon))+'\n')
print('input',len(lines),'grown (raw)',len(buf),'canonical distinct',len(canon))
