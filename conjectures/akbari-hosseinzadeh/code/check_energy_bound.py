# exhaustive check of E(G) >= Delta+delta for nonsingular graphs, and for twin-free graphs
import numpy as np, sys, subprocess
n=int(sys.argv[1]); res=int(sys.argv[2]); mod=int(sys.argv[3])
pairs=[(i,j) for j in range(n) for i in range(j)]
I=np.array([p[0] for p in pairs]); J=np.array([p[1] for p in pairs])
nb=len(pairs); nbytes=(nb+5)//6
p=subprocess.Popen(['nauty-geng','-cq',str(n),'%d/%d'%(res,mod)],stdout=subprocess.PIPE)
cnt=0; nons=0; tf=0; viol_nons=0; viol_tf=0
min_nons=(1e9,''); min_tf=(1e9,'')
def proc(lines):
    global cnt,nons,tf,viol_nons,viol_tf,min_nons,min_tf
    B=len(lines)
    arr=np.frombuffer(b''.join(l[1:1+nbytes] for l in lines),dtype=np.uint8).reshape(B,nbytes)-63
    bits=np.unpackbits(arr[:,:,None],axis=2)[:,:,2:].reshape(B,-1)[:,:nb]
    A=np.zeros((B,n,n)); A[:,I,J]=bits; A[:,J,I]=bits
    ev=np.linalg.eigvalsh(A)
    d=A.sum(2); E=np.abs(ev).sum(1); s=E-(d.max(1)+d.min(1))
    ns=np.abs(ev).min(1)>1e-7
    notcomplete=d.min(1)<n-1
    # twin-free: all rows distinct
    keys=(A*(2.0**np.arange(n))).sum(2)
    ks=np.sort(keys,axis=1); twinfree=(np.diff(ks,axis=1)!=0).all(1)
    cnt+=B; nons+=ns.sum(); tf+=twinfree.sum()
    m1=ns&notcomplete; m2=twinfree&notcomplete
    viol_nons+=(m1&(s<=1e-9)).sum(); viol_tf+=(m2&(s<=1e-9)).sum()
    if m1.any():
        k=np.argmin(np.where(m1,s,1e9))
        if s[k]<min_nons[0]: min_nons=(s[k],lines[k].decode().strip())
    if m2.any():
        k=np.argmin(np.where(m2,s,1e9))
        if s[k]<min_tf[0]: min_tf=(s[k],lines[k].decode().strip())
buf=[]
for l in p.stdout:
    buf.append(l)
    if len(buf)==50000: proc(buf); buf=[]
if buf: proc(buf)
print(n,res,mod,'graphs',cnt,'nonsingular',nons,'twinfree',tf,'viol_nonsing',viol_nons,'viol_twinfree',viol_tf,'min_nons',min_nons,'min_tf',min_tf,flush=True)
