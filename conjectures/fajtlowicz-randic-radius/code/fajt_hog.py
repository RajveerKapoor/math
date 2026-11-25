import networkx as nx, numpy as np, math
worst={'R-r+1':(9,None),"R'-r+1/2":(9,None),'R-r (CH)':(9,None)}; cnt=0; fails={'faj':0,'star':0,'ch':0}
for line in open('all/hog_all.g6'):
    gid,n,g=line.split(); n=int(n)
    G=nx.from_graph6_bytes(g.encode())
    if n<2 or not nx.is_connected(G): continue
    cnt+=1
    deg=dict(G.degree())
    R=sum(1/math.sqrt(deg[u]*deg[v]) for u,v in G.edges()); Rp=sum(1/max(deg[u],deg[v]) for u,v in G.edges())
    r=nx.radius(G)
    ispath=(G.number_of_edges()==n-1 and max(deg.values())<=2)
    for key,val in (('R-r+1',R-r+1),("R'-r+1/2",Rp-r+0.5),('R-r (CH)',(R-r) if not (ispath and n%2==0) else 9)):
        if val<worst[key][0]: worst[key]=(val,gid)
    if R-r+1<-1e-9: fails['faj']+=1; print('FAJTLOWICZ FAIL',gid,n)
    if Rp-r+0.5<-1e-9: fails['star']+=1; print('STAR FAIL',gid,n)
    if not(ispath and n%2==0) and R-r<-1e-9: fails['ch']+=1; print('CAPOROSSI-HANSEN FAIL',gid,n)
print('connected graphs',cnt,'fails',fails)
for k,v in worst.items(): print(k,'min %.4f at graph %s'%v)
