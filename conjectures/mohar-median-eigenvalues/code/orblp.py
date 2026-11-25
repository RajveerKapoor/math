# VALID arithmetic moment LP: grid atoms + Galois-orbit atoms (equal mass on all roots of each totally real irreducible
# factor of every constraint polynomial, roots in [-d,d]).  Column generation adds integer polynomials; their factors become new orbit atoms.
import numpy as np, itertools, sys, sympy as sp
from scipy.optimize import linprog
X=sp.symbols('x')
def orbit_of(f, d):
    fp=sp.Poly(f,X); k=fp.degree()
    if abs(fp.LC())!=1: return None            # roots of a non-monic irreducible factor are not algebraic integers
    rts=sp.real_roots(fp)
    if len(rts)!=k: return None
    v=[float(sp.N(r,30)) for r in rts]
    if any(abs(t)>d+1e-12 for t in v): return None
    return np.array(v)
class LP:
    def __init__(s,d,s1,s2,N):
        s.d=d; s.a=np.sqrt(d-1); s.s1=s1; s.s2=s2
        s.grid=np.unique(np.concatenate([np.linspace(-d,d,N),np.arange(-d,d+1,dtype=float)]))
        s.polys=[]; s.orbits={}   # key -> roots
        s.add_poly([1,0,-(d-1)])
    def add_poly(s,p):
        p=[int(c) for c in p]; s.polys.append(np.array(p,dtype=float))
        for f,e in sp.factor_list(sp.Poly(p,X).as_expr())[1]:
            fp=sp.Poly(f,X)
            if fp.degree()<2: continue          # rational roots are integers: already grid atoms
            key=str(fp.monic().as_expr())
            if key in s.orbits: continue
            o=orbit_of(f,s.d)
            if o is not None: s.orbits[key]=o
    def Lval(s,p,xs):
        # log|p| ; at roots: 0 only if the point is an algebraic integer that can be an eigenvalue (integers here; orbit atoms are
        # evaluated on exact orbit roots).  Non-integer rational roots cannot be eigenvalues: keep them strongly penalised.
        v=np.polyval(p,xs); out=np.zeros_like(xs,dtype=float); m=np.abs(v)>1e-9; out[m]=np.log(np.abs(v[m]))
        z=~m; isint=np.abs(xs-np.round(xs))<1e-12
        out[z & ~isint]=-50.0
        return out
    def columns(s,fn):  # fn maps array of points -> values; grid columns then orbit columns (summed over roots)
        g=fn(s.grid); o=np.array([fn(r).sum() for r in s.orbits.values()]) if s.orbits else np.zeros(0)
        return np.r_[g,o]
    def solve(s):
        a=s.a
        c=-s.columns(lambda x:(x< -a-1e-12).astype(float))
        Aeq=[s.columns(lambda x:np.ones_like(x)), s.columns(lambda x:x)]; beq=[1,0]
        rows=[(s.columns(lambda x:x*x),s.s2),(-s.columns(lambda x:x*x),-s.s1),(-s.columns(lambda x:x**3),0.0),(-s.columns(lambda x:x**4),-(2*s.s1**2-s.s1))]
        rows+=[(-s.columns(lambda x,p=p: s.Lval(p,x)),0.0) for p in s.polys]
        r=linprog(c,A_ub=np.array([t[0] for t in rows]),b_ub=[t[1] for t in rows],A_eq=np.array(Aeq),b_eq=beq,bounds=(0,None),method='highs')
        s.r=r; return -r.fun
    def atoms(s):
        w=s.r.x; ng=len(s.grid); out=[(s.grid[i],w[i]) for i in range(ng) if w[i]>1e-9]
        for (k,o),wi in zip(s.orbits.items(),w[ng:]):
            if wi>1e-9:
                for t in o: out.append((t,wi))
        return out
def pools(d,specs):
    for deg,R in specs:
        g=np.array(list(itertools.product(range(-R,R+1),repeat=deg)),dtype=float)
        leads=(1,2,3,4) if deg<=2 else (1,2)
        for lead in leads: yield deg,np.hstack([np.full((len(g),1),float(lead)),g])
def run(d,s1,s2,N=3001,rounds=25,specs=None,verbose=False):
    specs=specs or [(1,max(12,d)),(2,max(10,d)),(3,6),(4,4),(5,2)]
    lp=LP(d,s1,s2,N); P=list(pools(d,specs))
    for it in range(rounds):
        val=lp.solve()
        if verbose: print(f" round {it}: {val:.5f} orbits={len(lp.orbits)} atoms={[(round(t,3),round(u,4)) for t,u in lp.atoms()][:12]}",flush=True)
        if val<0.5-1e-4: return val,lp
        at=lp.atoms(); best=[]
        for deg,Pm in P:
            V=np.zeros(len(Pm))
            for t,u in at:
                pv=np.abs(Pm@(t**np.arange(deg,-1,-1))); V+=u*np.where(pv<1e-9,0.0,np.log(np.maximum(pv,1e-300)))
            for k in np.argsort(V)[:3]: best.append((V[k],Pm[k]))
        best.sort(key=lambda z:z[0]); added=0
        for v,p in best[:4]:
            if v< -1e-7: lp.add_poly(np.trim_zeros(p,'f').astype(int)); added+=1
        if not added: break
    return lp.solve(),lp
if __name__=='__main__':
    d=int(sys.argv[1]); s1=float(sys.argv[2]); s2=float(sys.argv[3])
    val,lp=run(d,s1,s2,verbose=True)
    print(f"d={d} s in [{s1},{s2}]: VALID LP max = {val:.5f}")
