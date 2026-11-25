#!/usr/bin/env python3
"""Independent re-verification of Mohar lower-side certificates (does not use the LP or its duals).

For a certificate (d, s1, s2, c0..c4, logs = [(p_j, y_j)]) define
    F(x) = c0 + c1 x + c2 x^2 + c3 x^3 + c4 x^4 - sum_j y_j L_j(x),   L_j(x) = log|p_j(x)|  (0 at roots of p_j).
For any graph with max degree <= d and average degree s in [s1, s2] (s1 >= 1/4), with X uniform on its eigenvalues:
    E X = 0, E X^2 = s, E X^3 >= 0, E X^4 >= 2 s^2 - s >= 2 s1^2 - s1, E L_j(X) >= 0 (integrality), X in [-d, d].
Requirements checked here:  y_j >= 0, c3 <= 0, c4 <= 0.  Then
    E F(X) <= c0 + max(c2 s1, c2 s2) + c4 (2 s1^2 - s1) =: B          (exact rational arithmetic on the float coefficients)
and if F >= 1[x < -sqrt(d-1)] - delta1 on [-d, d] (rigorous interval check, re-run here with the C verifier) and the
Galois-orbit condition holds up to delta2 (re-run here), then P(X < -sqrt(d-1)) <= B + delta1 + delta2.
A certificate PASSES iff that total is < 1/2.  A degree d is PROVED iff its certified intervals cover [d-1, d].
"""
import json, sys, glob, subprocess
from fractions import Fraction as Fr
sys.path.insert(0, '.')
src = open('certify.py').read().split("if __name__ == '__main__':")[0]; exec(src)   # roots_check (orbit condition)

def check_cert(d, r):
    c = [Fr(t) for t in r['poly']]; s1 = Fr(r['s1']); s2 = Fr(r['s2'])
    logs = [(p, Fr(y)) for p, y in r['logs']]
    signs_ok = all(y >= 0 for _, y in logs) and c[3] <= 0 and c[4] <= 0 and s1 >= Fr(1, 4)
    B = c[0] + max(c[2] * s1, c[2] * s2) + c[4] * (2 * s1 * s1 - s1)
    inp = f"{d} 1e-7\n" + " ".join(repr(float(t)) for t in r['poly']) + f"\n{len(logs)}\n" + \
          "".join(f"{float(y)!r} {len(p)-1} " + " ".join(str(int(v)) for v in p) + "\n" for p, y in r['logs'])
    out = subprocess.run(['./verify'], input=inp, capture_output=True, text=True, timeout=900).stdout.split()
    d1 = max(float(out[0]), 1e-7)
    import numpy as np
    d2, _ = roots_check(d, np.array(r['poly']), [(np.array(p, dtype=float), float(y)) for p, y in r['logs']])
    total = float(B) + d1 + d2
    return signs_ok, float(B), d1, d2, total

def check_degree(path):
    J = json.load(open(path)); d = J['d']; certs = sorted(J['certified'], key=lambda r: r['s1'])
    if J['failed']: return d, False, 'has failed intervals'
    cover = Fr(d - 1); worst = 0.0
    for r in certs:
        if Fr(r['s1']) > cover: return d, False, f'gap at s={float(cover)}'
        ok, B, d1, d2, tot = check_cert(d, r)
        if not ok: return d, False, f'sign condition violated on [{r["s1"]},{r["s2"]}]'
        if tot >= 0.5: return d, False, f'bound {tot} on [{r["s1"]},{r["s2"]}]'
        worst = max(worst, tot); cover = max(cover, Fr(r['s2']))
    if cover < d: return d, False, f'coverage ends at {float(cover)}'
    return d, True, f'max certified P(X<-sqrt(d-1)) = {worst:.8f} over {len(certs)} intervals'

if __name__ == '__main__':
    for path in sorted(glob.glob(sys.argv[1] if len(sys.argv) > 1 else 'cert3_d*.json'), key=lambda p: int(''.join(ch for ch in p.split('_d')[1] if ch.isdigit()))):
        d, ok, msg = check_degree(path)
        print(f"d={d}: {'PROVED' if ok else 'not proved'} - {msg}", flush=True)
