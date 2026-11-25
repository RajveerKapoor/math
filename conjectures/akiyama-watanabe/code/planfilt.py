import networkx as nx, sys
out=open(sys.argv[2],'w')
for s in open(sys.argv[1]):
    s=s.strip()
    if s and nx.check_planarity(nx.from_graph6_bytes(s.encode()))[0]: out.write(s+'\n')
out.close()
