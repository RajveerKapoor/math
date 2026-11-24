# For each m, among connected graphs on n vertices with m edges: minimal lambda1, and degree spread of all minimizers
import numpy as np, sys, subprocess
n=int(sys.argv[1]); res=int(sys.argv[2]) if len(sys.argv)>2 else 0; mod=int(sys.argv[3]) if len(sys.argv)>3 else 1
pairs=[(i,j) for j in range(n) for i in range(j)]
I=np.array([p[0] for p in pairs]); J=np.array([p[1] for p in pairs])
nb=len(pairs); nbytes=(nb+5)//6
p=subprocess.Popen(['nauty-geng','-cq',str(n),'%d/%d'%(res,mod)],stdout=subprocess.PIPE)
best={}  # m -> (lam, list of (spread, g6))
def proc(lines):
    B=len(lines)
    arr=np.frombuffer(b''.join(l[1:1+nbytes] for l in lines),dtype=np.uint8).reshape(B,nbytes)-63
    bits=np.unpackbits(arr[:,:,None],axis=2)[:,:,2:].reshape(B,-1)[:,:nb]
    A=np.zeros((B,n,n)); A[:,I,J]=bits; A[:,J,I]=bits
    lam=np.linalg.eigvalsh(A)[:,-1]; d=A.sum(2); m=(d.sum(1)/2).astype(int); spread=(d.max(1)-d.min(1)).astype(int)
    for mm in np.unique(m):
        sel=np.where(m==mm)[0]; k=sel[np.argmin(lam[sel])]; L=lam[k]
        cur=best.get(mm)
        tied=sel[np.abs(lam[sel]-L)<1e-9]
        entries=[(int(spread[t]),lines[t].decode().strip()) for t in tied]
        if cur is None or L<cur[0]-1e-9: best[mm]=(L,entries)
        elif abs(L-cur[0])<1e-9: best[mm]=(cur[0],cur[1]+entries)
buf=[]
for l in p.stdout:
    buf.append(l)
    if len(buf)==50000: proc(buf); buf=[]
if buf: proc(buf)
for mm in sorted(best):
    L,ent=best[mm]
    print(n,mm,round(L,10),'spreads',sorted(set(s for s,_ in ent)),ent[0][1],len(ent))
