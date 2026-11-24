# check E(G) >= rank(A) + dbar - 1 for all graphs (connected and not) of order n (Mojallal Thm 1.1, n>=5)
import numpy as np, sys, subprocess
n=int(sys.argv[1]); res=int(sys.argv[2]) if len(sys.argv)>2 else 0; mod=int(sys.argv[3]) if len(sys.argv)>3 else 1
pairs=[(i,j) for j in range(n) for i in range(j)]
I=np.array([p[0] for p in pairs]); J=np.array([p[1] for p in pairs])
nb=len(pairs); nbytes=(nb+5)//6
p=subprocess.Popen(['nauty-geng','-q',str(n),'%d/%d'%(res,mod)],stdout=subprocess.PIPE)
cnt=0; viol=0; mn=(1e9,'')
def proc(lines):
    global cnt,viol,mn
    B=len(lines)
    arr=np.frombuffer(b''.join(l[1:1+nbytes] for l in lines),dtype=np.uint8).reshape(B,nbytes)-63
    bits=np.unpackbits(arr[:,:,None],axis=2)[:,:,2:].reshape(B,-1)[:,:nb]
    A=np.zeros((B,n,n)); A[:,I,J]=bits; A[:,J,I]=bits
    ev=np.linalg.eigvalsh(A); E=np.abs(ev).sum(1); rk=(np.abs(ev)>1e-7).sum(1); db=A.sum((1,2))/n
    s=E-(rk+db-1)
    cnt+=B; viol+=(s<-1e-9).sum()
    k=np.argmin(s)
    if s[k]<mn[0]: mn=(s[k],lines[k].decode().strip())
buf=[]
for l in p.stdout:
    buf.append(l)
    if len(buf)==50000: proc(buf); buf=[]
if buf: proc(buf)
print(n,res,mod,'graphs',cnt,'violations of E>=rank+dbar-1:',viol,'min slack',mn,flush=True)
