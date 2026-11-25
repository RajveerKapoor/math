/* Route (i) extension within R_k = {reduced graphs with n- <= k}.
   For each input graph G (graph6, n<=30): enumerate b in {0,1}^n (Gray code). G+v (N(v)=b) is in R_k iff
     - reduced: b != row(u) for all u (G itself is assumed reduced), and
     - n-(G+v) <= k. By bordered inertia: if n-(G) < k always fine; else need b in col(A) (kernel projection 0) and b^T A^+ b <= 0.
   Output graph6 of each accepted G+v. argv[1]=k. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 31
int n; double a[MX][MX], V[MX][MX], ev[MX]; unsigned row[MX];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++){ row[i]=0; for(j=0;j<n;j++) a[i][j]=0; } int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){a[i][j]=a[j][i]=1; row[i]|=1u<<j; row[j]|=1u<<i;} bit--; } }
void jacobi(){ for(int i=0;i<n;i++) for(int j=0;j<n;j++) V[i][j]=(i==j);
  for(int sweep=0;sweep<100;sweep++){ double off=0; for(int p=0;p<n;p++) for(int q=p+1;q<n;q++) off+=a[p][q]*a[p][q]; if(off<1e-26) break;
    for(int p=0;p<n;p++) for(int q=p+1;q<n;q++){ if(fabs(a[p][q])<1e-300) continue; double th=(a[q][q]-a[p][p])/(2*a[p][q]); double t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)); double c=1/sqrt(t*t+1), s=t*c;
      for(int k=0;k<n;k++){ double akp=a[k][p], akq=a[k][q]; a[k][p]=c*akp-s*akq; a[k][q]=s*akp+c*akq; }
      for(int k=0;k<n;k++){ double apk=a[p][k], aqk=a[q][k]; a[p][k]=c*apk-s*aqk; a[q][k]=s*apk+c*aqk; }
      for(int k=0;k<n;k++){ double vkp=V[k][p], vkq=V[k][q]; V[k][p]=c*vkp-s*vkq; V[k][q]=s*vkp+c*vkq; } } }
  for(int i=0;i<n;i++) ev[i]=a[i][i]; }
void out(unsigned b){ /* graph6 of G+v, v = vertex n */ int N=n+1; char s[200]; int k=0; s[k++]=63+N; int bit=5, x=0;
  for(int j=1;j<N;j++) for(int i=0;i<j;i++){ int e = (j<n)? (row[i]>>j&1) : (b>>i&1); if(e) x|=1<<bit; bit--; if(bit<0){ s[k++]=63+x; x=0; bit=5; } }
  if(bit<5) s[k++]=63+x; s[k]=0; puts(s); }
int main(int argc,char**argv){ int K=atoi(argv[1]); char line[512]; double M[MX][MX], Z[MX][MX]; long acc=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]) continue; parse(line); 
    double A0[MX][MX]; for(int i=0;i<n;i++) for(int j=0;j<n;j++) A0[i][j]=a[i][j];
    jacobi(); int nn=0, n0=0; int zi[MX];
    for(int i=0;i<n;i++){ if(fabs(ev[i])>1e-9 && fabs(ev[i])<1e-5) fprintf(stderr,"AMBIGUOUS EIGENVALUE %g in %s\n",ev[i],line); if(ev[i]<-1e-9) nn++; else if(fabs(ev[i])<=1e-9) zi[n0++]=i; }
    for(int i=0;i<n;i++) for(int j=0;j<n;j++){ double s=0; for(int t=0;t<n;t++) if(fabs(ev[t])>1e-9) s+=V[i][t]*V[j][t]/ev[t]; M[i][j]=s; }
    for(int t=0;t<n0;t++) for(int i=0;i<n;i++) Z[t][i]=V[i][zi[t]];
    int free = nn<K;
    if(free){ for(unsigned b=0;b<(1u<<n);b++){ int tw=0; for(int u=0;u<n;u++) if(row[u]==b){tw=1;break;} if(!tw){ out(b); acc++; } } continue; }
    double y[MX]={0}, z[MX]={0}, q=0; unsigned b=0;
    for(unsigned long k=0;k<(1ul<<n);k++){
      if(k){ int i=__builtin_ctzl(k); double sg = (b>>i&1)? -1 : 1; q += sg*2*y[i] + M[i][i]; for(int j=0;j<n;j++) y[j]+=sg*M[j][i]; for(int t=0;t<n0;t++) z[t]+=sg*Z[t][i]; b^=1u<<i; }
      double zz=0; for(int t=0;t<n0;t++) zz+=z[t]*z[t];
      if(zz>1e-6) continue; if(q>1e-6) continue;
      int tw=0; for(int u=0;u<n;u++) if(row[u]==b){tw=1;break;} if(tw) continue;
      out(b); acc++; }
  }
  fprintf(stderr,"accepted extensions: %ld\n",acc); }
