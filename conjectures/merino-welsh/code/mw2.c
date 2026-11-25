/* tau (matrix-tree), acyc (subset DP), strong orientations f(V) via
   2^{e(S)} = sum_{nonempty T subset S} (-1)^{c(T)+1} prod_{K comp of G[T]} f(K) * 2^{e(S\T)}, f defined on connected sets. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 32
typedef unsigned int set;
int n; set adj[MAXN];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) adj[i]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){adj[i]|=1u<<j; adj[j]|=1u<<i;} bit--; } }
double det(double *a,int k){ double d=1; for(int c=0;c<k;c++){ int p=c; for(int r=c+1;r<k;r++) if(fabs(a[r*k+c])>fabs(a[p*k+c])) p=r; if(fabs(a[p*k+c])<1e-300) return 0; if(p!=c){ for(int t=0;t<k;t++){double tmp=a[c*k+t];a[c*k+t]=a[p*k+t];a[p*k+t]=tmp;} d=-d;} d*=a[c*k+c]; for(int r=c+1;r<k;r++){ double f=a[r*k+c]/a[c*k+c]; for(int t=c;t<k;t++) a[r*k+t]-=f*a[c*k+t]; } } return d; }
static inline int ecount(set S){ int e=0; for(set J=S;J;J&=J-1){ int v=__builtin_ctz(J); e+=__builtin_popcount(adj[v]&S); } return e/2; }
int main(){ char line[512];
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); unsigned N=1u<<n;
    double L[MAXN*MAXN]; int k=n-1; for(int i=0;i<k;i++) for(int j=0;j<k;j++) L[i*k+j]=(i==j)?__builtin_popcount(adj[i]):((adj[i]>>j&1)?-1:0);
    double tau=det(L,k);
    double *a=malloc(sizeof(double)*N); a[0]=1;
    for(unsigned S=1;S<N;S++){ double s=0; for(unsigned I=S;I;I=(I-1)&S){ int ind=1; for(unsigned J=I;J&&ind;J&=J-1){ int v=__builtin_ctz(J); if(adj[v]&I) ind=0; } if(ind) s+=((__builtin_popcount(I)&1)?1:-1)*a[S&~I]; } a[S]=s; }
    double acyc=a[N-1];
    /* strong: f[S] for connected S; P[T] = prod over components of f(K) * (-1)^{c+1} computed on the fly */
    double *f=a; /* reuse memory */ unsigned char *conn=malloc(N); double *pw=malloc(sizeof(double)*(n*n/2+2)); pw[0]=1; for(int i=1;i<n*n/2+2;i++) pw[i]=pw[i-1]*2;
    int *ec=malloc(sizeof(int)*N); for(unsigned S=0;S<N;S++) ec[S]=ecount(S);
    for(unsigned S=1;S<N;S++){ int s0=__builtin_ctz(S); set seen=1u<<s0, fr=seen; while(fr){ set nf=0; for(set J=fr;J;J&=J-1) nf|=adj[__builtin_ctz(J)]; nf&=S&~seen; seen|=nf; fr=nf; } conn[S]=(seen==S); }
    double *h=malloc(sizeof(double)*N); /* h[T] = (-1)^{c(T)+1} prod f(K) */
    for(unsigned S=1;S<N;S++){
      if(conn[S]){ double sum=0; for(unsigned T=(S-1)&S;T;T=(T-1)&S){ sum+=h[T]*pw[ec[S&~T]]; } f[S]=pw[ec[S]]-sum; h[S]=f[S]; }
      else { /* h[S] = -h[K] * h[S\K]  where K = component of lowest vertex : (-1)^{c+1} prod f = - f(K) * [(-1)^{(c-1)+1} prod f(rest)] */
        int s0=__builtin_ctz(S); set seen=1u<<s0, fr=seen; while(fr){ set nf=0; for(set J=fr;J;J&=J-1) nf|=adj[__builtin_ctz(J)]; nf&=S&~seen; seen|=nf; fr=nf; }
        h[S]=-h[seen]*h[S&~seen]; f[S]=0; }
    }
    double strong=f[N-1];
    printf("%s n=%d tau=%.6g acyc=%.6g strong=%.6g max/tau=%.4g tau^1/n=%.4f acyc^1/n=%.4f strong^1/n=%.4f\n",line,n,tau,acyc,strong,(acyc>strong?acyc:strong)/tau,pow(tau,1.0/n),pow(acyc,1.0/n),pow(strong,1.0/n));
    free(a); free(conn); free(pw); free(ec); free(h);
  }
}
