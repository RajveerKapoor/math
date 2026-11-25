import numpy as np, sys, subprocess
n=int(sys.argv[1]); res=int(sys.argv[2]) if len(sys.argv)>2 else 0; mod=int(sys.argv[3]) if len(sys.argv)>3 else 1
pairs=[(i,j) for j in range(n) for i in range(j)]
I=np.array([p[0] for p in pairs]); J=np.array([p[1] for p in pairs])
nb=len(pairs); nbytes=(nb+5)//6
p=subprocess.Popen(['nauty-geng','-cq',str(n),'%d/%d'%(res,mod)],stdout=subprocess.PIPE)
bestR=(1e9,''); bestH=(1e9,''); cnt=0
def proc(lines):
    global bestR,bestH,cnt
    B=len(lines); cnt+=B
    arr=np.frombuffer(b''.join(l[1:1+nbytes] for l in lines),dtype=np.uint8).reshape(B,nbytes)-63
    bits=np.unpackbits(arr[:,:,None],axis=2)[:,:,2:].reshape(B,-1)[:,:nb]
    A=np.zeros((B,n,n)); A[:,I,J]=bits; A[:,J,I]=bits
    d=A.sum(2)
    W=A/np.sqrt(d[:,:,None]*d[:,None,:])
    R=W.sum((1,2))/2
    Hm=(A*2/(d[:,:,None]+d[:,None,:])).sum((1,2))/2
    # distances via repeated boolean matrix products
    D=np.where(A>0,1,np.inf); 
    for i in range(n): D[:,i,i]=0
    reach=(A>0)|np.eye(n,dtype=bool)[None]
    cur=reach.copy(); dist=np.where(reach,np.where(np.eye(n,dtype=bool)[None],0,1),99)
    for k in range(2,n):
        nxt=(cur.astype(np.int32)@A.astype(np.int32))>0
        nxt|=cur
        new=nxt&~cur
        dist[new]=k; cur=nxt
        if cur.all(): break
    ecc=dist.max(2); rad=ecc.min(1)
    s=R-(rad-1); t=Hm-(rad-1)
    k=np.argmin(s); 
    if s[k]<bestR[0]: bestR=(s[k],lines[k].decode().strip(),int(rad[k]))
    k=np.argmin(t)
    if t[k]<bestH[0]: bestH=(t[k],lines[k].decode().strip(),int(rad[k]))
buf=[]
for l in p.stdout:
    buf.append(l)
    if len(buf)==50000: proc(buf); buf=[]
if buf: proc(buf)
print(n,'graphs',cnt,'min R-(r-1)',bestR,' min H-(r-1)',bestH,flush=True)
