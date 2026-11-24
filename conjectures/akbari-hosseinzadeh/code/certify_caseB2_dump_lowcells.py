# same as certB2 but dumps (n,delta,a,b,lb) for every final cell with lb < THR
import numpy as np, sys
THR=float(sys.argv[3])
def r(x):
    x=np.asarray(x,float); out=np.full(x.shape,0.25); m=np.abs(x-1)>1e-9
    out[m]=(x[m]-1-np.log(x[m]))/(x[m]**2-1-2*np.log(x[m])); return out
def K(n,de,D,eps):
    rho=(de-1+np.sqrt((de+1.0)**2+4.0*n*eps))/2
    return r(np.minimum(rho,D+1.0))*np.maximum(0.0,(de-1)*(n-1-rho))
def inc(de,eps): return eps-np.log(de+eps)
out=open(sys.argv[4],'w'); nlow=0
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    de=np.arange(2,n-3); D=n-1-de; top=np.minimum(D-0.25,np.log(n)); ncell=8
    while True:
        t=np.linspace(0,1,ncell+1)[None,:]; grid=top[:,None]*t
        a=grid[:,:-1]; b=grid[:,1:]
        lb=inc(de[:,None],a)+K(n,de[:,None],D[:,None],b)
        mn=lb.min(1); bad=mn<=1e-9
        if not bad.any():
            ii,jj=np.where(lb<THR)
            for i,j in zip(ii,jj):
                out.write('%d %d %.17g %.17g %.6g\n'%(n,de[i],a[i,j],b[i,j],lb[i,j])); nlow+=1
            break
        # keep good rows' low cells too before refining
        good=~bad
        ii,jj=np.where((lb<THR)&good[:,None])
        for i,j in zip(ii,jj):
            out.write('%d %d %.17g %.17g %.6g\n'%(n,de[i],a[i,j],b[i,j],lb[i,j])); nlow+=1
        de=de[bad]; D=D[bad]; top=top[bad]; ncell*=2
out.close(); print('low cells',nlow)
