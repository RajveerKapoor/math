import networkx as nx, subprocess, sys, math
from mel import chrom
n=int(sys.argv[1])
p=subprocess.Popen(['nauty-geng','-q',str(n)],stdout=subprocess.PIPE,text=True)
best={}
for line in p.stdout:
    G=nx.from_graph6_bytes(line.strip().encode())
    w=len(set(d for _,d in G.degree()))
    c=chrom(G)
    if c not in best or w>best[c][0]: best[c]=(w,line.strip(),sorted(d for _,d in G.degree()))
for c in sorted(best):
    w,g,ds=best[c]
    k=n-w
    print('n',n,'chi',c,'max w',w,'k=n-w',k,'(2c-1)k',(2*c-1)*k,'need >=',n if w%2==0 else n-1,'example',g,ds)
