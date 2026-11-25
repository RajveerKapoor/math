/* Locally irregular edge colouring: colour edges with k colours so that in each colour class adjacent vertices have different degrees.
   For each input graph (graph6, n<=32): find min k in {1,2,3} or report >3. If >3, test k=4..6 and report (colourable or not). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,m,eu[600],ev[600],adjm[32][32],deg[32],K; int col[600]; int dc[32][8]; int rem[32];
int inc[32][32], ninc[32]; /* incident edge indices */
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++; m=0;
  memset(adjm,0,sizeof adjm); int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){adjm[i][j]=adjm[j][i]=1;} bit--; } }
int order[600]; long nodes;
int check_vertex(int v){ /* v complete: for every coloured edge vw with w complete, check */
  for(int t=0;t<ninc[v];t++){ int e=inc[v][t]; int w=eu[e]==v?ev[e]:eu[e]; if(rem[w]) continue; int c=col[e]; if(dc[v][c]==dc[w][c]) return 0; }
  return 1; }
int rec(int i,int maxc){ if(++nodes>50000000) return -1;
  if(i==m) return 1; int e=order[i], u=eu[e], v=ev[e];
  int lim = maxc+1<K ? maxc+1 : K-1;
  for(int c=0;c<=lim;c++){ col[e]=c; dc[u][c]++; dc[v][c]++; rem[u]--; rem[v]--;
    int ok=1; if(!rem[u]) ok=check_vertex(u); if(ok&&!rem[v]) ok=check_vertex(v);
    if(ok){ int r=rec(i+1, c>maxc?c:maxc); if(r){ dc[u][c]--; dc[v][c]--; rem[u]++; rem[v]++; return r; } }
    dc[u][c]--; dc[v][c]--; rem[u]++; rem[v]++; }
  col[e]=-1; return 0; }
int colourable(int k){ K=k; memset(dc,0,sizeof dc); for(int v=0;v<n;v++) rem[v]=deg[v]; nodes=0; return rec(0,-1); }
int main(int argc,char**argv){ char line[1024]; long tot=0, need[8]={0}, unk=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]) continue; parse(line); tot++;
    m=0; memset(ninc,0,sizeof ninc); for(int v=0;v<n;v++) deg[v]=0;
    /* edge order: BFS from vertex 0, edges in order of discovery to finish vertices early */
    int vis[32]={0}, q[32],h=0,t=0; q[t++]=0; vis[0]=1;
    while(h<t){ int u=q[h++]; for(int w=0;w<n;w++) if(adjm[u][w]){ if(!vis[w]){vis[w]=1;q[t++]=w;} } }
    int pos[32]; for(int i=0;i<t;i++) pos[q[i]]=i;
    for(int a=0;a<t;a++) for(int b=0;b<a;b++){ int u=q[b],w=q[a]; if(adjm[u][w]){ eu[m]=u; ev[m]=w; inc[u][ninc[u]++]=m; inc[w][ninc[w]++]=m; deg[u]++; deg[w]++; order[m]=m; m++; } }
    /* edges sorted by later endpoint position already (a outer loop) */
    int r=0,k;
    k=3; r=colourable(3);
    if(r==1){ need[3]++; continue; }
    if(r<0){ unk++; printf("UNDECIDED k=%d %s\n",k,line); fflush(stdout); continue; }
    for(k=4;k<=6;k++){ r=colourable(k); if(r!=0) break; }
    if(r==1){ need[k]++; printf("NEEDS %d COLOURS %s n=%d m=%d\n",k,line,n,m); }
    else { need[7]++; if(argc>1) printf("not decomposable (<=6) %s\n",line); }
    fflush(stdout); }
  fprintf(stderr,"graphs=%ld  (k=1:%ld k=2:%ld) at-most-3:%ld  needs4:%ld needs5:%ld needs6:%ld  not-decomposable-with-6:%ld undecided:%ld\n",tot,need[1],need[2],need[3],need[4],need[5],need[6],need[7],unk); }
