import sys, json
from exch2 import cert_interval
d=int(sys.argv[1]); maxdepth=int(sys.argv[2]) if len(sys.argv)>2 else 8
todo=[(d-1.0,float(d),0)]; done=[]; fail=[]
while todo:
    s1,s2,dep=todo.pop(); res=cert_interval(d,s1,s2)
    if res['ok']: done.append(res); continue
    if dep>=maxdepth: fail.append((s1,s2,res['bound'])); continue
    m=(s1+s2)/2; todo+=[(s1,m,dep+1),(m,s2,dep+1)]
done.sort(key=lambda r:r['s1'])
json.dump({'d':d,'certified':done,'failed':fail},open(f'cert4_d{d}.json','w'))
mx=max((r['bound'] for r in done),default=None); md=max((r['deficiency'] for r in done),default=None); mr=max((r['root_def'] for r in done),default=None)
print(f"d={d}: {'PROVED' if not fail else 'NOT complete'} intervals={len(done)} max_bound={mx} max_interval_def={md} max_orbit_def={mr} failed={fail[:3]}",flush=True)
