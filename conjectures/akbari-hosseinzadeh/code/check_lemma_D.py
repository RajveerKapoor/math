# Exhaustive test of Lemma D on all graphs with n vertices and min degree >= 1:
#   lambda1 - sum_{lambda<-1}(|lambda|-1) <= Delta/2, for graphs with no adjacent true twins
import numpy as np, sys, subprocess
n=int(sys.argv[1]); res=int(sys.argv[2]) if len(sys.argv)>2 else 0; mod=int(sys.argv[3]) if len(sys.argv)>3 else 1
pairs=[(i,j) for j in range(n) for i in range(j)]
I=np.array([p[0] for p in pairs]); J=np.array([p[1] for p in pairs])
nb=len(pairs); nbytes=(nb+5)//6
p=subprocess.Popen(['nauty-geng','-q','-d1',str(n),'%d/%d'%(res,mod)],stdout=subprocess.PIPE)
cnt=0; tested=0; viol=0; best=(-1e9,''); eq=0
W=2.0**np.arange(n)
def proc(lines):
    global cnt,tested,viol,best,eq
    B=len(lines)
    arr=np.frombuffer(b''.join(l[1:1+nbytes] for l in lines),dtype=np.uint8).reshape(B,nbytes)-63
    bits=np.unpackbits(arr[:,:,None],axis=2)[:,:,2:].reshape(B,-1)[:,:nb]
    A=np.zeros((B,n,n)); A[:,I,J]=bits; A[:,J,I]=bits
    C=A+np.eye(n)
    keys=(C*W).sum(2)  # closed-nbhd fingerprint
    # adjacent true twins: some edge with equal keys
    eqk=(keys[:,:,None]==keys[:,None,:])&(A>0)
    ok=~eqk.any((1,2))
    ev=np.linalg.eigvalsh(A)
    lhs=ev[:,-1]-np.clip(-1-ev,0,None).sum(1)
    D=A.sum(2).max(1)
    s=lhs-D/2
    cnt+=B; tested+=ok.sum(); viol+=(ok&(s>1e-9)).sum(); eq+=(ok&(np.abs(s)<1e-9)).sum()
    if ok.any():
        k=np.argmax(np.where(ok,s,-1e9))
        if s[k]>best[0]: best=(s[k],lines[k].decode().strip())
buf=[]
for l in p.stdout:
    buf.append(l)
    if len(buf)==50000: proc(buf); buf=[]
if buf: proc(buf)
print(n,res,mod,'graphs',cnt,'no-adj-true-twins',tested,'violations',viol,'equality',eq,'max(lhs-D/2)',best,flush=True)
