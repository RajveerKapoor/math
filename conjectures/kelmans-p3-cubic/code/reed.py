import networkx as nx, math, sys
from ortools.sat.python import cp_model
def gamma(G,tl):
    m=cp_model.CpModel(); x={v:m.NewBoolVar('') for v in G}
    for v in G: m.Add(x[v]+sum(x[u] for u in G[v])>=1)
    m.Minimize(sum(x.values())); s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=4
    r=s.Solve(m); return int(round(s.ObjectiveValue())), int(math.ceil(s.BestObjectiveBound()-1e-9))
out=open(sys.argv[2],'w'); bad=0; und=0; cnt=0
for line in open(sys.argv[1]):
    n,g,t=line.split(); n=int(n)
    if n>int(sys.argv[3]): continue
    G=nx.from_graph6_bytes(g.encode()); ub,lb=gamma(G,float(sys.argv[4])); b=math.ceil(n/3); cnt+=1
    st='OK' if ub<=b else ('VIOLATION' if lb>b else 'UNDECIDED')
    if st=='VIOLATION': bad+=1
    if st=='UNDECIDED': und+=1
    out.write('%s n=%d %s gamma in [%d,%d] ceil(n/3)=%d %s\n'%(g,n,t,lb,ub,b,st)); out.flush()
out.write('checked %d violations %d undecided %d\n'%(cnt,bad,und)); out.close()
print('checked',cnt,'violations',bad,'undecided',und)
