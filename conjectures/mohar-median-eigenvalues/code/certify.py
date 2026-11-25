#!/usr/bin/env python3
"""Rigorous LP certificate for the lower side of Mohar's median-eigenvalue conjecture at a given d.

Claim certified: for every graph G with max degree <= d whose average degree s lies in [s1, s2],
   #{eigenvalues < -sqrt(d-1)} < n/2,   hence the median eigenvalue lambda_{ceil((n+1)/2)} >= -sqrt(d-1).

Valid constraints on the eigenvalue distribution X (uniform over the n eigenvalues):
   E1=1, E[X]=0, s1<=E[X^2]<=s2, E[X^3]>=0 (triangles), E[X^4]>=2 s1^2 - s1 (walks; Jensen; needs s1>=1/4),
   supp X in [-d,d], and for integer polynomials p:  sum_{lambda: p(lambda)!=0} log|p(lambda)| >= 0
   (= log|Res(q,p)| for the monic integer factor q of the char. poly coprime to p).
Certificate (LP dual):  F(x) = sum_k c_k x^k  - sum_j y_j L_j(x)  with y_j >= 0 and the moment multipliers of the
   right signs, such that F(x) >= 1[x < -a] for all x in [-d,d]  (L_j(x) := log|p_j(x)|, and := 0 at roots of p_j).
   Then P(X<-a) <= E F(X) <= B := (bound computed from the multipliers and constraint right-hand sides).
Verification of F >= indicator: interval arithmetic (mpmath.iv) with adaptive bisection on [-d,d]; exact roots of every
   p_j are checked separately with high precision.  Any deficiency delta is added to B.  Success iff B + delta < 1/2.
"""
import sys, itertools, json
import numpy as np
from scipy.optimize import linprog
import mpmath as mp
from mpmath import iv

def L(p, x):
    v = np.polyval(p, x); out = np.zeros_like(x, dtype=float); m = np.abs(v) > 1e-12
    out[m] = np.log(np.abs(v[m])); return out

def lp(d, s1, s2, polys, x):
    a = np.sqrt(d - 1); N = len(x)
    c = -(x < -a).astype(float)
    Aeq = [np.ones(N), x]; beq = [1.0, 0.0]
    rows = [(x * x, s2, 'm2<=s2'), (-(x * x), -s1, 'm2>=s1'), (-(x ** 3), 0.0, 'm3>=0'), (-(x ** 4), -(2 * s1 * s1 - s1), 'm4')]
    rows += [(-L(p, x), 0.0, ('log', tuple(p))) for p in polys]
    Aub = np.array([r[0] for r in rows]); bub = [r[1] for r in rows]
    r = linprog(c, A_ub=Aub, b_ub=bub, A_eq=np.array(Aeq), b_eq=beq, bounds=(0, None), method='highs')
    return r, rows

def colgen(d, s1, s2, N, rounds, specs):
    a = np.sqrt(d - 1)
    x = np.unique(np.concatenate([np.linspace(-d, d, N), np.arange(-d, d + 1, dtype=float)]))
    polys = [np.array([1., 0, -(d - 1)])]
    pools = []
    for deg, R in specs:
        rng = np.arange(-R, R + 1)
        g = np.array(list(itertools.product(rng, repeat=deg)), dtype=float)
        for lead in (1, 2):
            pools.append((deg, np.hstack([np.full((len(g), 1), float(lead)), g])))
    for it in range(rounds):
        r, rows = lp(d, s1, s2, polys, x)
        val = -r.fun; w = r.x; idx = np.where(w > 1e-9)[0]; ax = x[idx]; aw = w[idx]
        if val < 0.5 - 5e-5 and it > 0: break
        best = []
        for deg, P in pools:
            V = np.zeros(len(P))
            for t, u in zip(ax, aw):
                pv = np.abs(P @ (t ** np.arange(deg, -1, -1)))
                V += u * np.where(pv < 1e-9, 0.0, np.log(np.maximum(pv, 1e-300)))
            for k in np.argsort(V)[:3]: best.append((V[k], P[k]))
        best.sort(key=lambda z: z[0]); added = 0
        for v, p in best[:5]:
            if v < -1e-7: polys.append(np.trim_zeros(p, 'f')); added += 1
        if not added: break
    r, rows = lp(d, s1, s2, polys, x)
    return r, rows, polys

def certificate(r, rows):
    u = r.eqlin.marginals; v = r.ineqlin.marginals      # v <= 0
    # F(x) = -u0 - u1 x - sum_k v_k A_k(x);  B = -u0 - sum_k v_k b_k
    B = -u[0] - sum(vk * row[1] for vk, row in zip(v, rows))
    poly = np.zeros(5)  # coefficients of x^0..x^4
    poly[0] += -u[0]; poly[1] += -u[1]
    logs = []
    for vk, row in zip(v, rows):
        name = row[2]
        if name == 'm2<=s2': poly[2] += -vk * 1.0
        elif name == 'm2>=s1': poly[2] += -vk * (-1.0)
        elif name == 'm3>=0': poly[3] += -vk * (-1.0)
        elif name == 'm4': poly[4] += -vk * (-1.0)
        else:
            if -vk > 1e-14: logs.append((np.array(name[1]), -vk))   # F gets  +(-vk)*(-L_j) = -y_j L_j  with y_j = -vk >= 0
    return B, poly, logs

def F_interval(Xi, poly, logs):
    # rigorous lower bound of F on interval Xi
    val = iv.mpf(0)
    for k in range(4, -1, -1):
        val = val * Xi + iv.mpf(poly[k])
    lo = val.a
    for p, y in logs:
        pv = iv.mpf(0)
        for coef in p: pv = pv * Xi + iv.mpf(float(coef))
        mx = max(abs(pv.a), abs(pv.b))
        lo = lo - iv.mpf(y) * iv.log(iv.mpf(mx)) if mx > 0 else lo
        lo = iv.mpf(lo).a
    return lo

def verify(d, poly, logs, maxdepth=60, ncoarse=4000, delta=mp.mpf('1e-6')):
    a = mp.sqrt(d - 1); worst = mp.mpf(0); bad = []
    stack = [(mp.mpf(-d) + mp.mpf(2 * d) * i / ncoarse, mp.mpf(-d) + mp.mpf(2 * d) * (i + 1) / ncoarse, 0) for i in range(ncoarse)]
    checked = 0
    while stack:
        lo_, hi_, dep = stack.pop(); checked += 1
        need = 1 if lo_ < -a else 0          # conservative: interval touching (-inf,-a) needs F>=1
        Xi = iv.mpf([lo_, hi_])
        lb = F_interval(Xi, poly, logs)
        if lb >= need - delta: continue
        if dep >= maxdepth or hi_ - lo_ < mp.mpf('1e-13'):
            deficit = need - lb
            if deficit > worst: worst = deficit
            bad.append((float(lo_), float(hi_), float(deficit))); continue
        mid = (lo_ + hi_) / 2
        # split exactly at -a if it lies inside
        if lo_ < -a < hi_:
            stack.append((lo_, -a, dep + 1)); stack.append((-a, hi_, dep + 1))
        else:
            stack.append((lo_, mid, dep + 1)); stack.append((mid, hi_, dep + 1))
    return max(worst, delta), bad, checked

def roots_check(d, poly, logs):
    """Exact-root (Galois orbit) condition.  An eigenvalue that is a root of an irreducible factor f of some p_j forces all
    roots of f to be eigenvalues with equal multiplicity w (char. poly in Z[x]).  All roots must be real (eigenvalues are real),
    otherwise f cannot occur.  At such roots the excluded terms L_i (for p_i vanishing there) are 0.  Contribution of such an
    orbit to (P(X<-a) - E F) is w * D_f with D_f = sum_r 1[r<-a] - sum_r Ft(r), and k*w <= 1 (k = deg f), so the total extra
    error is at most max_f max(0, D_f)/k.  Returns that maximum."""
    import sympy as sp
    X = sp.symbols('x'); a = sp.sqrt(d - 1); worst = 0.0; viol = []
    facs = {}
    for p, y in logs:
        P = sp.Poly([int(round(c)) for c in p], X)
        for f, e in sp.factor_list(P.as_expr())[1]:
            fp = sp.Poly(f, X)
            if fp.degree() >= 1: facs[str(fp.monic().as_expr())] = fp
    for key, fp in facs.items():
        k = fp.degree()
        if abs(fp.LC()) != 1: continue                  # non-monic irreducible factor: roots are not algebraic integers
        rts = sp.real_roots(fp)
        if len(rts) != k: continue                      # some root non-real: cannot be eigenvalues
        rvs = [sp.N(r, 60) for r in rts]
        if any(abs(rv) > d for rv in rvs): continue     # eigenvalues lie in [-d, d]
        D = 0
        for rv in rvs:
            Fv = sum(sp.Float(poly[i], 60) * rv ** i for i in range(5))
            for q, yq in logs:
                qv = sum(sp.Float(float(cq), 60) * rv ** (len(q) - 1 - t) for t, cq in enumerate(q))
                if abs(qv) > sp.Float('1e-45'): Fv -= sp.Float(yq, 60) * sp.log(abs(qv))
            D += (1 if rv < -a else 0) - Fv
        if D > 0:
            viol.append((key, float(D))); worst = max(worst, float(D) / k)
    return worst, viol

if __name__ == '__main__':
    d = int(sys.argv[1]); s1 = float(sys.argv[2]); s2 = float(sys.argv[3]); N = int(sys.argv[4]) if len(sys.argv) > 4 else 6001
    specs = [(1, max(12, d)), (2, max(10, d)), (3, 6), (4, 4), (5, 2)]
    r, rows, polys = colgen(d, s1, s2, N, 30, specs)
    B, poly, logs = certificate(r, rows)
    print(f"d={d} s in [{s1},{s2}]: LP value {-r.fun:.6f}  dual bound B={B:.6f}  #log-constraints used={len(logs)}", flush=True)
    import subprocess
    inp = f"{d} 1e-6\n" + " ".join(repr(float(t)) for t in poly) + f"\n{len(logs)}\n" + "".join(f"{float(y)!r} {len(p)-1} " + " ".join(str(int(round(c))) for c in p) + "\n" for p, y in logs)
    out = subprocess.run(['./verify'], input=inp, capture_output=True, text=True).stdout.split()
    worst = max(float(out[0]), 1e-6); checked = int(out[1]); bad = []
    rw, rviol = roots_check(d, poly, logs)
    tot = B + float(worst) + rw
    print(f"   interval check: {checked} intervals, max deficiency {float(worst):.3e} ({len(bad)} bad leaves); root check deficiency {rw:.3e}")
    print(f"   CERTIFIED BOUND: P(X<-sqrt(d-1)) <= {tot:.6f}  ->  {'PROVED (< 1/2)' if tot < 0.5 else 'not proved'}", flush=True)
    json.dump({'d': d, 's1': s1, 's2': s2, 'B': B, 'poly': list(map(float, poly)), 'logs': [[list(map(float, p)), y] for p, y in logs],
               'deficiency': float(worst), 'root_deficiency': rw, 'bound': tot}, open(f'cert_d{d}_{s1}_{s2}.json', 'w'))
