import networkx as nx, subprocess, sys, math
from functools import lru_cache
def chrom(G):
    n=G.number_of_nodes()
    if G.number_of_edges()==0: return 1
    adj=[set(G[v]) for v in range(n)]
    order=sorted(range(n),key=lambda v:-len(adj[v]))
    # lower bound clique
    k=max(len(c) for c in nx.find_cliques(G))
    while True:
        col=[-1]*n
        def bt(i):
            if i==n: return True
            v=order[i]; used={col[u] for u in adj[v] if col[u]>=0}
            mx=max(col)+1 if i>0 else 0
            for c in range(min(k,mx+1)):
                if c not in used:
                    col[v]=c
                    if bt(i+1): return True
                    col[v]=-1
            return False
        if bt(0): return k
        k+=1
if __name__=='__main__':
    n=int(sys.argv[1])
    p=subprocess.Popen(['nauty-geng','-q',str(n)],stdout=subprocess.PIPE,text=True)
    viol_gt=0; viol_ge=0; ex=[]; tight=0
    for line in p.stdout:
        G=nx.from_graph6_bytes(line.strip().encode())
        w=len(set(d for _,d in G.degree()))
        if w==n: continue
        b=math.ceil((w//2)/(n-w))
        c=chrom(G)
        if not c>b:
            viol_gt+=1
            if len(ex)<5: ex.append((line.strip(),c,w,b))
        if c<b: viol_ge+=1
        if c==b+1: tight+=1
    print('n',n,'violations of chi > ceil(floor(w/2)/(n-w)):',viol_gt,'of chi >= ...:',viol_ge,'tight (chi=bound+1):',tight,'examples',ex,flush=True)
