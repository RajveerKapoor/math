# Search gadgets H (quadrangulations) with face-diagonal terminals s,t for the triangle-base construction.
import networkx as nx, subprocess, sys, itertools
def maxforest_constrained(G, force_in=(), force_out=()):
    nodes=[v for v in sorted(G.nodes(), key=lambda v:-G.degree(v)) if v not in force_out]
    fin=set(force_in)
    # order: forced-in first
    nodes=[v for v in nodes if v in fin]+[v for v in nodes if v not in fin]
    n=len(nodes); adj={v:set(G[v]) for v in G}
    best=[-1]
    def find(p,x):
        while p[x]!=x: x=p[x]
        return x
    def rec(i, chosen, parent):
        if len(chosen)+(n-i)<=best[0]: return
        if i==n: best[0]=len(chosen); return
        v=nodes[i]
        roots=[find(parent,u) for u in adj[v] if u in chosen]
        if len(roots)==len(set(roots)):
            p2=dict(parent); p2[v]=v
            for r in roots: p2[r]=v
            rec(i+1, chosen|{v}, p2)
        if v not in fin: rec(i+1, chosen, parent)
    rec(0, frozenset(), {})
    return best[0]   # -1 if infeasible
def fvs_values(H,s,t):
    n=H.number_of_nodes()
    a=maxforest_constrained(H)
    a0=maxforest_constrained(H,force_in=(s,t))        # neither removed
    a_s=maxforest_constrained(H,force_in=(t,),force_out=(s,))  # s removed only
    a_t=maxforest_constrained(H,force_in=(s,),force_out=(t,))
    a2=maxforest_constrained(H,force_out=(s,t))
    big=10**6
    f=lambda x: (n-x) if x>=0 else big
    return n-a, f(a0), f(a_s), f(a_t), f(a2)
def triangle_value(fv):
    c,f0,fs,ft,f2=fv
    # gadgets on edges xy, yz, zx; each oriented (s at first endpoint). We choose orientations to maximize the min over T.
    best=-1
    for orient in itertools.product([0,1],repeat=3):
        worst=10**9
        for T in itertools.product([0,1],repeat=3):
            tot=0
            for i,(u,v) in enumerate([(0,1),(1,2),(2,0)]):
                a,b=(u,v) if orient[i]==0 else (v,u)   # a plays role s, b role t
                ra,rb=T[a],T[b]
                tot+= f0 if (ra==0 and rb==0) else (f2 if (ra and rb) else (fs if ra else ft))
            tot-=sum(T)
            worst=min(worst,tot)
        best=max(best,worst)
    return best
def faces_diagonals(H):
    ok,emb=nx.check_planarity(H); seen=set(); diags=set()
    for u,v in emb.edges():
        if (u,v) in seen: continue
        f=emb.traverse_face(u,v,mark_half_edges=seen)
        if len(f)==4:
            diags.add(tuple(sorted((f[0],f[2])))); diags.add(tuple(sorted((f[1],f[3]))))
    return diags
if __name__=="__main__":
    n=int(sys.argv[1]); d=sys.argv[2] if len(sys.argv)>2 else '-d2'
    p=subprocess.Popen(['nauty-geng','-c','-b',d,'-q',str(n),'%d:%d'%(2*n-4,2*n-4)],stdout=subprocess.PIPE,text=True)
    bestr=0; cnt=0
    for line in p.stdout:
        H=nx.from_graph6_bytes(line.strip().encode())
        if not nx.check_planarity(H)[0]: continue
        cnt+=1
        c=n-maxforest_constrained(H)
        if 8*c<=3*n-3: continue          # cannot help (needs 8c > 3n-3)
        for s,t in faces_diagonals(H):
            fv=fvs_values(H,s,t)
            V=triangle_value(fv)
            NG=3*n-3
            r=V/NG
            if r>bestr or 8*V>3*NG:
                bestr=max(bestr,r)
                print('n',n,line.strip(),'terminals',(s,t),'fvs vals (c,f0,fs,ft,f2)',fv,'V',V,'n(G)',NG,'ratio',round(r,4),'COUNTEREXAMPLE' if 8*V>3*NG else '',flush=True)
    print('done n',n,'quadrangulations',cnt,'best ratio',bestr,'target >',3/8)
