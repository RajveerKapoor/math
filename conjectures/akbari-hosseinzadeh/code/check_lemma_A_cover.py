import numpy as np, sys, subprocess
n=int(sys.argv[1]); res=int(sys.argv[2]) if len(sys.argv)>2 else 0; mod=int(sys.argv[3]) if len(sys.argv)>3 else 1
pairs=[(i,j) for j in range(n) for i in range(j)]
I=np.array([p[0] for p in pairs]); J=np.array([p[1] for p in pairs])
nb=len(pairs); nbytes=(nb+5)//6
p=subprocess.Popen(['nauty-geng','-cq',str(n),'%d/%d'%(res,mod)],stdout=subprocess.PIPE)
f=lambda x: x-1-np.log(x)
g=lambda x: x*x-1-2*np.log(x)
def r(x): return np.where(np.abs(x-1)<1e-9,0.25,f(x)/np.where(np.abs(x-1)<1e-9,1.0,g(x)))
st=dict(nons=0,ss=0,fail=0); ex=[]
def proc(lines):
    B=len(lines)
    arr=np.frombuffer(b''.join(l[1:1+nbytes] for l in lines),dtype=np.uint8).reshape(B,nbytes)-63
    bits=np.unpackbits(arr[:,:,None],axis=2)[:,:,2:].reshape(B,-1)[:,:nb]
    A=np.zeros((B,n,n)); A[:,I,J]=bits; A[:,J,I]=bits
    ev=np.linalg.eigvalsh(A)
    d=A.sum(2); D=d.max(1); de=d.min(1); m2=d.sum(1)
    ns=(np.abs(ev).min(1)>1e-7)&(de<n-1)
    l1=ev[:,-1]
    Ms=np.minimum(l1,n-de); br=(m2-n)-g(l1)
    bound=l1+n-1-np.log(l1)+r(Ms)*np.maximum(br,0)
    ok=bound>=D+de-1e-9
    st['nons']+=ns.sum(); st['ss']+=(ns&ok).sum(); rem=ns&~ok; st['fail']+=rem.sum()
    for k in np.where(rem)[0]:
        if len(ex)<6: ex.append((lines[k].decode().strip(),round(float(bound[k]-(D[k]+de[k])),3),int(D[k]),int(de[k]),round(float(l1[k]),3)))
buf=[]
for l in p.stdout:
    buf.append(l)
    if len(buf)==50000: proc(buf); buf=[]
if buf: proc(buf)
print(n,st,ex)
