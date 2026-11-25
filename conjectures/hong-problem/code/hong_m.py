import numpy as np, sys, subprocess
n=int(sys.argv[1]); m=int(sys.argv[2])
pairs=[(i,j) for j in range(n) for i in range(j)]
I=np.array([p[0] for p in pairs]); J=np.array([p[1] for p in pairs])
nb=len(pairs); nbytes=(nb+5)//6
p=subprocess.Popen(['nauty-geng','-cq',str(n),'%d:%d'%(m,m)],stdout=subprocess.PIPE)
bestL=1e9; ent=[]; cnt=0
def proc(lines):
    global bestL,ent,cnt
    B=len(lines); cnt+=B
    arr=np.frombuffer(b''.join(l[1:1+nbytes] for l in lines),dtype=np.uint8).reshape(B,nbytes)-63
    bits=np.unpackbits(arr[:,:,None],axis=2)[:,:,2:].reshape(B,-1)[:,:nb]
    A=np.zeros((B,n,n)); A[:,I,J]=bits; A[:,J,I]=bits
    lam=np.linalg.eigvalsh(A)[:,-1]; d=A.sum(2); spread=(d.max(1)-d.min(1)).astype(int)
    k=np.argmin(lam); L=lam[k]
    tied=np.where(np.abs(lam-L)<1e-9)[0]
    if L<bestL-1e-9: bestL=L; ent=[(int(spread[t]),lines[t].decode().strip()) for t in tied]
    elif abs(L-bestL)<1e-9: ent+=[(int(spread[t]),lines[t].decode().strip()) for t in tied]
buf=[]
for l in p.stdout:
    buf.append(l)
    if len(buf)==50000: proc(buf); buf=[]
if buf: proc(buf)
print(n,m,'graphs',cnt,'min lambda1',round(bestL,12),'minimizer spreads',sorted(set(s for s,_ in ent)),ent[:3],flush=True)
