import numpy as np, sys
best={}
for n in range(3,int(sys.argv[1])+1):
    h=n//2; gens=np.arange(1,h+1); j=np.arange(n)
    C=2*np.cos(2*np.pi*np.outer(gens,j)/n)
    if n%2==0: C[-1]=np.cos(np.pi*j)   # s=n/2 contributes once
    worst=-10**9; arg=None; tight=0
    for start in range(0,1<<h,1<<16):
        idx=np.arange(start,min(1<<h,start+(1<<16)))
        M=((idx[:,None]>>np.arange(h))&1).astype(np.float64)
        ev=M@C
        npos=(ev>1e-9).sum(1); nneg=(ev<-1e-9).sum(1)
        val=2*npos-nneg*(nneg+1)
        k=val.argmax()
        if val[k]>worst: worst=val[k]; arg=(int(idx[k]),int(npos[k]),int(nneg[k]))
        tight+=(val==0).sum()
    print(n,'max 2n+ - n-(n-+1) =',worst,'conn-set mask,n+,n- =',arg,'tight count',tight,flush=True)
