import networkx as nx, subprocess, sys, collections
from math import comb
from graham import signature
def parse(s): return nx.from_sparse6_bytes(s.encode()) if s.startswith(':') else nx.from_graph6_bytes(s.encode())
n=int(sys.argv[1]); K0=int(sys.argv[2]); K1=int(sys.argv[3])
trees=subprocess.run(['nauty-gentreeg','-q',str(n)],capture_output=True,text=True).stdout.split()
groups=collections.defaultdict(list)
for s in trees: groups[signature(parse(s),K0)].append(s)
coll=[g for g in groups.values() if len(g)>1]
still=0
for g in coll:
    sub=collections.defaultdict(list)
    for s in g: sub[signature(parse(s),K1)].append(s)
    for sig,h in sub.items():
        if len(h)>1:
            still+=1; print('STILL EQUAL up to K1',K1,h,sig,flush=True)
print('n',n,'groups colliding at K0',len(coll),'groups still colliding at K1',still,flush=True)
