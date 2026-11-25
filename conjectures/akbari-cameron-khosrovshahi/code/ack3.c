/* Akbari-Cameron-Khosrovshahi: max order of reduced graphs (no isolated vertices, no twins) of rank r.
   For each nonsingular graph H on r vertices (graph6 on stdin): adj = det*H^{-1} (exact integers, verified H*adj = det*I).
   Candidates: nonzero b in {0,1}^r with b^T adj b = 0. Compatibility: b^T adj c in {0, det}. Seed rows are universal.
   Reduced graphs of rank r containing H as a basis  <->  cliques containing the seeds.  Output max clique size. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define R 16
#define MAXC 65536
typedef unsigned long long u64;
int r; long long A[R][R], adj[R][R], det;
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; r=p[0]-63; p++;
  for(i=0;i<r;i++) for(j=0;j<r;j++) A[i][j]=0; int x=p[0]-63;
  for(j=1;j<r;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){A[i][j]=A[j][i]=1;} bit--; } }
long long bareiss_det(){ long long M[R][R]; for(int i=0;i<r;i++) for(int j=0;j<r;j++) M[i][j]=A[i][j]; long long prev=1; int sign=1;
  for(int k=0;k<r-1;k++){ if(M[k][k]==0){ int p=-1; for(int i=k+1;i<r;i++) if(M[i][k]){p=i;break;} if(p<0) return 0; for(int j=0;j<r;j++){ long long t=M[k][j]; M[k][j]=M[p][j]; M[p][j]=t;} sign=-sign; }
    for(int i=k+1;i<r;i++) for(int j=k+1;j<r;j++) M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])/prev; prev=M[k][k]; }
  return sign*M[r-1][r-1]; }
int inv_adj(){ /* double inverse, scale, round, verify */ double a[R][2*R]; for(int i=0;i<r;i++){ for(int j=0;j<r;j++){ a[i][j]=A[i][j]; a[i][r+j]=(i==j);} }
  for(int c=0;c<r;c++){ int p=c; for(int i=c+1;i<r;i++) if(fabs(a[i][c])>fabs(a[p][c])) p=i; if(fabs(a[p][c])<1e-12) return 0;
    for(int j=0;j<2*r;j++){ double t=a[c][j]; a[c][j]=a[p][j]; a[p][j]=t; } double d=a[c][c]; for(int j=0;j<2*r;j++) a[c][j]/=d;
    for(int i=0;i<r;i++) if(i!=c){ double f=a[i][c]; if(f!=0) for(int j=0;j<2*r;j++) a[i][j]-=f*a[c][j]; } }
  for(int i=0;i<r;i++) for(int j=0;j<r;j++) adj[i][j]=llround(a[i][r+j]*det);
  for(int i=0;i<r;i++) for(int j=0;j<r;j++){ long long s=0; for(int t=0;t<r;t++) s+=A[i][t]*adj[t][j]; if(s!=(i==j?det:0)) return 0; }
  return 1; }
int nc; unsigned cand[MAXC]; u64 *NB; int nw; int best, cur; int stk[256], bestset[256];
#define nb(i) (NB+(size_t)(i)*nw)
int popc(u64*s){ int c=0; for(int i=0;i<nw;i++) c+=__builtin_popcountll(s[i]); return c; }
/* simple branch and bound with greedy colouring bound */
void expand(u64 *P,int size){ int cnt=popc(P); if(cnt==0){ if(size>best){ best=size; memcpy(bestset,stk,sizeof(int)*size);} return; } if(size+cnt<=best) return;
  /* colouring bound */
  int *order=malloc(sizeof(int)*nc), *colr=malloc(sizeof(int)*nc), k=0; u64 U[1024]; memcpy(U,P,sizeof(u64)*nw); int color=0;
  while(popc(U)){ color++; u64 Q[1024]; memcpy(Q,U,sizeof(u64)*nw);
    for(int w=0;w<nw;w++) while(Q[w]){ int b=__builtin_ctzll(Q[w]); int v=w*64+b; Q[w]&=Q[w]-1; U[w]&=~(1ULL<<b); order[k]=v; colr[k]=color; k++; for(int x=0;x<nw;x++) Q[x]&=~nb(v)[x]; } }
  for(int i=k-1;i>=0;i--){ if(size+colr[i]<=best) break; int v=order[i]; u64 NP[1024]; for(int x=0;x<nw;x++) NP[x]=P[x]&nb(v)[x]; stk[size]=v; expand(NP,size+1); P[v/64]&=~(1ULL<<(v%64)); }
  free(order); free(colr); }
int main(int argc,char**argv){ char line[256]; int gbest=0; long tot=0, ns=0; char bestg[256]="";
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]) continue; parse(line); tot++;
    det=bareiss_det(); if(det==0) continue; ns++; if(!inv_adj()){ fprintf(stderr,"adjugate verification failed %s\n",line); exit(1); }
    nc=0; unsigned seedmask[R]; for(int s=0;s<r;s++){ unsigned m=0; for(int t=0;t<r;t++) if(A[s][t]) m|=1u<<t; seedmask[s]=m; }
    /* non-seed candidates */
    for(unsigned b=1;b<(1u<<r);b++){ int isseed=0; for(int s=0;s<r;s++) if(seedmask[s]==b){isseed=1;break;} if(isseed) continue;
      long long q=0; for(int i=0;i<r;i++) if(b>>i&1) for(int j=0;j<r;j++) if(b>>j&1) q+=adj[i][j]; if(q==0) cand[nc++]=b; }
    if(argc<=2 && r+nc<=gbest) continue;
    nw=(nc+63)/64; if(nw==0) nw=1;
    NB=calloc((size_t)nc*nw+1,sizeof(u64)); for(int i=0;i<nc;i++){ long long y[R]; for(int j=0;j<r;j++){ long long s=0; for(int t=0;t<r;t++) if(cand[i]>>t&1) s+=adj[t][j]; y[j]=s; }
      for(int j=0;j<nc;j++) if(j!=i){ long long f=0; for(int t=0;t<r;t++) if(cand[j]>>t&1) f+=y[t]; if(f==0||f==det) nb(i)[j/64]|=1ULL<<(j%64); } }
    u64 P[1024]; memset(P,0,sizeof P); for(int i=0;i<nc;i++) P[i/64]|=1ULL<<(i%64); best=0; expand(P,0); free(NB);
    if(r+best>gbest){ gbest=r+best; strcpy(bestg,line); }
    if(argc>3 && r+best>=atoi(argv[1])){ int N=r+best; unsigned vec[300]; for(int s=0;s<r;s++) vec[s]=seedmask[s]; for(int i=0;i<best;i++) vec[r+i]=cand[bestset[i]];
      char g6[2000]; int k=0; g6[k++]=63+N; int bit=5,x=0;
      for(int j=1;j<N;j++) for(int i=0;i<j;i++){ long long f=0; long long y2[R]; for(int c=0;c<r;c++){ long long t=0; for(int u=0;u<r;u++) if(vec[i]>>u&1) t+=adj[u][c]; y2[c]=t; } for(int c=0;c<r;c++) if(vec[j]>>c&1) f+=y2[c];
        int e = (f==det); if(f!=0 && f!=det){ fprintf(stderr,"BAD FORM\n"); exit(1);} if(e) x|=1<<bit; bit--; if(bit<0){ g6[k++]=63+x; x=0; bit=5; } }
      if(bit<5) g6[k++]=63+x; g6[k]=0; puts(g6); }
    else if(argc>1 && argc<=3 && r+best>=atoi(argv[1])) printf("H=%s order=%d candidates=%d\n",line,r+best,nc); }
  fprintf(stderr,"rank r: graphs=%ld nonsingular=%ld  max order of reduced graph of rank r = %d (basis %s)\n",tot,ns,gbest,bestg); }
