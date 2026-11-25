# rigorous re-check of low-margin cells with mpmath interval arithmetic
from mpmath import iv, mpf
iv.dps=40
def r_iv(x):  # x interval > 1 ; r = (x-1-ln x)/(x^2-1-2 ln x); r decreasing so for a lower bound use the upper end of x
    return (x-1-iv.log(x))/(x*x-1-2*iv.log(x))
worst=None
for line in open('lowcells.txt'):
    n,de,a,b,lb=line.split(); n=int(n); de=int(de); D=n-1-de
    a=iv.mpf(a); b=iv.mpf(b)
    inc=a-iv.log(de+a)                       # increasing part at left end
    rho=(de-1+iv.sqrt((de+1)**2+4*n*b))/2    # rho at right end
    Ms=rho if (rho.b < D+1) else iv.mpf(D+1) # min(rho, D+1); intervals here are tight
    if rho.a < D+1 < rho.b: Ms=iv.mpf([rho.a, D+1])
    # r decreasing: lower bound r(Ms) >= r(Ms.b)
    rlow=r_iv(iv.mpf(Ms.b))
    k=rlow*max(iv.mpf(0),(de-1)*(n-1-rho))
    val=inc+k
    lo=val.a
    worst=lo if worst is None or lo<worst else worst
    print(n,de,'float lb',lb,'interval lb',iv.nstr(val,12))
print('MIN rigorous lower bound over low cells:',worst)
