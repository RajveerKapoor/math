/* Rigorous check that F(x) = sum_{k=0..4} c_k x^k  -  sum_j y_j log|p_j(x)|  satisfies F(x) >= 1[x < -a] - delta on [-d, d].
   Interval arithmetic in double precision with outward rounding (every result widened by nextafter; log widened by 4 ulps,
   libm log being accurate to < 1 ulp).  Adaptive bisection; intervals straddling -a are split at a rigorous enclosure of -a.
   Input (stdin):  d delta
                   c0 c1 c2 c3 c4
                   m                (number of log terms)
                   y deg q_deg ... q_0     (m lines; integer coefficients, leading first)
   Output: max deficiency found on unresolved leaves (must be <= delta for success), number of intervals examined. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct { double lo, hi; } I;
static inline double dn(double x){ return nextafter(x, -INFINITY); }
static inline double up(double x){ return nextafter(x,  INFINITY); }
static inline I add(I a, I b){ I r = { dn(a.lo + b.lo), up(a.hi + b.hi) }; return r; }
static inline I mul(I a, I b){ double p[4] = { a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi }; double lo = p[0], hi = p[0];
  for (int i = 1; i < 4; i++){ if (p[i] < lo) lo = p[i]; if (p[i] > hi) hi = p[i]; } I r = { dn(lo), up(hi) }; return r; }
static inline I cst(double c){ I r = { c, c }; return r; }
int m; double y[64]; int deg[64]; double q[64][16]; double c[5]; double d, delta, a_lo, a_hi;
long nint = 0; double worst = 0;
double lowerF(double lo, double hi){
  I X = { lo, hi }; I v = cst(c[4]);
  for (int k = 3; k >= 0; k--) v = add(mul(v, X), cst(c[k]));
  double lb = v.lo;
  for (int j = 0; j < m; j++){
    I pv = cst(q[j][0]);
    for (int i = 1; i <= deg[j]; i++) pv = add(mul(pv, X), cst(q[j][i]));
    double mx = fmax(fabs(pv.lo), fabs(pv.hi));
    if (mx > 0){ double L = log(mx); for (int t = 0; t < 4; t++) L = up(L);   /* upper bound of log max|p| */
      double term = y[j] * L; term = up(term); lb = dn(lb - term); }
    /* if mx == 0 the polynomial vanishes identically on X: impossible for a nonzero polynomial on an interval of positive width */
  }
  return lb;
}
void rec(double lo, double hi, int dep){
  nint++;
  int need = (lo < a_hi) ? 1 : 0;            /* conservative: any interval reaching below -a (enclosure) needs F >= 1 */
  if (hi <= a_lo) need = 1;                 /* entirely left of -a */
  if (lo >= a_hi) need = 0;                 /* entirely right of -a: need F >= 0 */
  double lb = lowerF(lo, hi);
  if (lb >= need - delta) return;
  double mid0 = 0.5*(lo+hi); double fm = lowerF(mid0, mid0);   /* (enclosure lower end at the midpoint) */
  /* stop when the interval bound is within 10% (+1e-9) of the point value: refining cannot gain much more */
  if (dep >= 60 || hi - lo < 1e-13 || (need - lb) <= 1.1*(need - fm) + 1e-9){ double def = need - lb; if (def > worst) worst = def; return; }
  double mid;
  if (lo < a_lo && a_hi < hi) mid = a_lo; else if (lo < a_lo && a_lo < hi) mid = a_lo; else mid = 0.5 * (lo + hi);
  if (mid <= lo || mid >= hi) mid = 0.5 * (lo + hi);
  rec(lo, mid, dep + 1); rec(mid, hi, dep + 1);
}
int main(){
  if (scanf("%lf %lf", &d, &delta) != 2) return 1;
  for (int k = 0; k < 5; k++) if (scanf("%lf", &c[k]) != 1) return 1;
  if (scanf("%d", &m) != 1) return 1;
  for (int j = 0; j < m; j++){ if (scanf("%lf %d", &y[j], &deg[j]) != 2) return 1; for (int i = 0; i <= deg[j]; i++) if (scanf("%lf", &q[j][i]) != 1) return 1; }
  double a = sqrt(d - 1.0); a_lo = dn(dn(-a)); a_hi = up(up(-a));   /* enclosure of -a */
  int N = 20000; for (int i = 0; i < N; i++){ double lo = -d + 2*d*(double)i/N, hi = -d + 2*d*(double)(i+1)/N; if (i == N-1) hi = d; rec(lo, hi, 0); }
  printf("%.6e %ld\n", worst, nint);
  return 0;
}
