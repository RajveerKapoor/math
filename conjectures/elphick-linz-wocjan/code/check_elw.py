import numpy as np, sys, subprocess, networkx as nx
n=int(sys.argv[1]); res=int(sys.argv[2]) if len(sys.argv)>2 else 0; mod=int(sys.argv[3]) if len(sys.argv)>3 else 1
pairs=[(i,j) for j in range(n) for i in range(j)]
I=np.array([p[0] for p in pairs]); J=np.array([p[1] for p in pairs])
nb=len(pairs); nbytes=(nb+5)//6
p=subprocess.Popen(['nauty-geng','-q',str(n),'%d/%d'%(res,mod)],stdout=subprocess.PIPE)
# clique number via bitmask over subsets (vectorized): precompute subsets sorted by size desc
subs=np.array([s for s in range(1<<n)],dtype=np.int64)
popc=np.array([bin(s).count('1') for s in range(1<<n)])
worst=(-1e9,''); viol=0; cnt=0
def omega_batch(A):
    B=A.shape[0]
    nbr=(A*(1<<np.arange(n))).sum(2).astype(np.int64)  # neighbour masks
    om=np.ones(B,dtype=int)
    for k in range(2,n+1):
        S=subs[popc==k]
        # clique iff for each v in S: S & ~(1<<v) subset of nbr[v]
        ok=np.ones((B,len(S)),dtype=bool)
        for v in range(n):
            inS=((S>>v)&1).astype(bool)
            need=(S & ~(1<<v))
            ok[:,inS] &= ((need[inS][None,:] & ~nbr[:,v][:,None])==0)
        has=ok.any(1)
        om=np.where(has,k,om)
        if not has.any(): break
    return om
def proc(lines):
    global worst,viol,cnt
    B=len(lines)
    arr=np.frombuffer(b''.join(l[1:1+nbytes] for l in lines),dtype=np.uint8).reshape(B,nbytes)-63
    bits=np.unpackbits(arr[:,:,None],axis=2)[:,:,2:].reshape(B,-1)[:,:nb]
    A=np.zeros((B,n,n)); A[:,I,J]=bits; A[:,J,I]=bits
    m=A.sum((1,2))/2
    ev=np.linalg.eigvalsh(A)[:,::-1]
    npos=(ev>1e-9).sum(1)
    om=omega_batch(A)
    l=np.minimum(npos,om)
    cs=np.cumsum(ev**2,axis=1)
    S=np.where(l>0, cs[np.arange(B),np.maximum(l-1,0)], 0.0)
    rhs=2*(1-1/om)*m
    s=S-rhs
    ok=m>0
    cnt+=ok.sum(); viol+=(ok&(s>1e-9)).sum()
    k=np.argmax(np.where(ok,s,-1e9))
    if s[k]>worst[0]: worst=(s[k],lines[k].decode().strip(),int(om[k]),int(npos[k]))
buf=[]
for l in p.stdout:
    buf.append(l)
    if len(buf)==20000: proc(buf); buf=[]
if buf: proc(buf)
print(n,res,mod,'graphs',cnt,'ELW violations',viol,'max(lhs-rhs)',worst,flush=True)
