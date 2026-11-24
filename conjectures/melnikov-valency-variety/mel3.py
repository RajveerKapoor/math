import networkx as nx, subprocess, sys, math
n=int(sys.argv[1])
p=subprocess.Popen(['nauty-geng','-q',str(n)],stdout=subprocess.PIPE,text=True)
viol=0; ex=[]
for line in p.stdout:
    G=nx.from_graph6_bytes(line.strip().encode())
    w=len(set(d for _,d in G.degree()))
    if w==n: continue
    b=math.ceil((w//2)/(n-w))
    om=max(len(c) for c in nx.find_cliques(G)) if G.number_of_edges() else 1
    if not om>b:
        viol+=1
        if len(ex)<4: ex.append((line.strip(),om,w,b,sorted(d for _,d in G.degree())))
print('n',n,'clique-version violations',viol,ex,flush=True)
