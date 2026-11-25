/* Exact inertia of adjacency matrices (graph6, n<=24): characteristic polynomial by Faddeev-LeVerrier in __int128 (exact; division by k is exact
   because coefficients are integers), then n0 = multiplicity of root 0, n+ = sign changes of coefficients, n- = sign changes of p(-x)
   (Descartes' rule is exact for real-rooted polynomials). Overflow guard: aborts if any |entry| exceeds 2^120.
   argv[1]=K, argv[2]=N, argv[3]=C : prints "g6 n+ n0 n-" for graphs with n- <= K and n+ >= N-4-C  (use C=99 to print all). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef __int128 I; int n; I A[24][24];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) for(j=0;j<n;j++) A[i][j]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){A[i][j]=A[j][i]=1;} bit--; } }
I lim; 
int main(int argc,char**argv){ int K=atoi(argv[1]), N=atoi(argv[2]), C=atoi(argv[3]); char line[512]; lim=((I)1)<<120; long tot=0,kept=0;
  static I M[24][24], T[24][24]; I c[25];
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]) continue; parse(line); tot++;
    /* p(x)=sum c[k] x^(n-k), c[0]=1. M_1 = I; c_k = -tr(A M_k)/k ; M_{k+1} = A M_k + c_k I */
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) M[i][j]=(i==j); c[0]=1;
    for(int k=1;k<=n;k++){
      for(int i=0;i<n;i++) for(int j=0;j<n;j++){ I s=0; for(int t=0;t<n;t++) if(A[i][t]) s+=M[t][j]; T[i][j]=s; }
      I tr=0; for(int i=0;i<n;i++) tr+=T[i][i];
      if(tr % k){ fprintf(stderr,"non-integer coefficient?! %s\n",line); exit(1); }
      c[k]=-tr/k;
      for(int i=0;i<n;i++) for(int j=0;j<n;j++){ M[i][j]=T[i][j]+(i==j?c[k]:0); if(M[i][j]>lim||M[i][j]<-lim){ fprintf(stderr,"overflow risk %s\n",line); exit(1);} } }
    int n0=0; for(int k=n;k>=0&&c[k]==0;k--) n0++;
    int np=0,nn=0; I prev=0, prevm=0;
    for(int k=0;k<=n;k++){ if(c[k]==0) continue; I v=c[k]; I vm = ((n-k)%2)? -v : v;
      if(prev!=0 && ((prev<0)!=(v<0))) np++; if(prevm!=0 && ((prevm<0)!=(vm<0))) nn++; prev=v; prevm=vm; }
    if(np+nn+n0!=n){ fprintf(stderr,"inconsistent inertia %s %d %d %d\n",line,np,n0,nn); exit(1); }
    if(nn<=K && np>=N-K-C){ kept++; printf("%s %d %d %d\n",line,np,n0,nn); } }
  fprintf(stderr,"exact: total=%ld kept=%ld\n",tot,kept); }
