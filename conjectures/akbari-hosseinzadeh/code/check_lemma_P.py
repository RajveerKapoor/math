# Lemma P: for H (n vertices, isolated allowed, >=1 edge, no adjacent true twins):
#   N(P(I+A_H)P) >= dbar - (Delta+delta)/2,   P = I - J/n
import numpy as np, sys, subprocess
n=int(sys.argv[1]); res=int(sys.argv[2]) if len(sys.argv)>2 else 0; mod=int(sys.argv[3]) if len(sys.argv)>3 else 1
pairs=[(i,j) for j in range(n) for i in range(j)]
I=np.array([p[0] for p in pairs]); J=np.array([p[1] for p in pairs])
nb=len(pairs); nbytes=(nb+5)//6
p=subprocess.Popen(['nauty-geng','-q',str(n),'%d/%d'%(res,mod)],stdout=subprocess.PIPE)
W2=2.0**np.arange(n); P=np.eye(n)-np.ones((n,n))/n
st=dict(tested=0,nontriv=0,viol=0); worst=[]
def proc(lines):
    B=len(lines)
    arr=np.frombuffer(b''.join(l[1:1+nbytes] for l in lines),dtype=np.uint8).reshape(B,nbytes)-63
    bits=np.unpackbits(arr[:,:,None],axis=2)[:,:,2:].reshape(B,-1)[:,:nb]
    A=np.zeros((B,n,n)); A[:,I,J]=bits; A[:,J,I]=bits
    C=A+np.eye(n); keys=(C*W2).sum(2)
    eqk=(keys[:,:,None]==keys[:,None,:])&(A>0)
    ok=~eqk.any((1,2))&(A.sum((1,2))>0)
    d=A.sum(2); rhs=d.mean(1)-(d.max(1)+d.min(1))/2
    M=P@C@P
    ev=np.linalg.eigvalsh(M)
    Nn=np.clip(-ev,0,None).sum(1)
    s=Nn-rhs
    st['tested']+=ok.sum(); st['nontriv']+=(ok&(rhs>0)).sum(); st['viol']+=(ok&(s<-1e-9)).sum()
    for k in np.where(ok&(rhs>0))[0]:
        worst.append((s[k],lines[k].decode().strip(),rhs[k]))
    worst.sort(); del worst[5:]
buf=[]
for l in p.stdout:
    buf.append(l)
    if len(buf)==20000: proc(buf); buf=[]
if buf: proc(buf)
print(n,st,[(round(w[0],4),w[1],round(w[2],3)) for w in worst],flush=True)
