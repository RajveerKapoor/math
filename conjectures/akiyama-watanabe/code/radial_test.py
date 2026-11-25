import networkx as nx, numpy as np, random
from cpsat_forest import max_induced_forest_cpsat, radial
from forest import max_induced_forest
tests=[('tetra',nx.complete_graph(4)),('octa',nx.octahedral_graph()),('icosa',nx.icosahedral_graph()),('cube',nx.cubical_graph()),('dodeca',nx.dodecahedral_graph())]
for name,M in tests:
    Q=radial(M); n=Q.number_of_nodes()
    a,st,ub=max_induced_forest_cpsat(Q)
    print(name,'radial n',n,'bipartite',nx.is_bipartite(Q),'planar',nx.check_planarity(Q)[0],'a',a,st,'ratio',round(a/n,4),'5n/8',5*n/8)
Q=radial(nx.complete_graph(4)); print('check bb on cube:',max_induced_forest(Q))
