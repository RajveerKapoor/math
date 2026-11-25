/* stuck coronas (mindeg>=2, no R'-nonincreasing edge deletion): does there exist non-cut v with
   (a) dR >= 1/2, or (b) dR >= 0 and exists v' != v with N(v') subset of N(v) (v' not adjacent to v) or N(v') subset of N[v] (v' adjacent)? */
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
int connV(set V, set *a){ if(!V) return 1; int s=__builtin_ctz(V); set seen=1u<<s, fr=seen; while(fr){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=a[i]; nf&=V&~seen; seen|=nf; fr=nf;} return seen==V; }
double Rc(set V, set *a){ int d[MAXN]; for(int i=0;i<n;i++) d[i]=(V>>i&1)?__builtin_popcount(a[i]&V)+1:0; double R=0;
  for(int i=0;i<n;i++) if(V>>i&1){ R+=1.0/d[i]; for(int j=i+1;j<n;j++) if((V>>j&1)&&(a[i]>>j&1)) R+=1.0/(d[i]>d[j]?d[i]:d[j]); } return R; }
int main(){ char line[256]; long stuck=0, bad=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    set V=(1u<<n)-1; double R0=Rc(V,adj); int es=1;
    for(int i=0;i<n&&es;i++) for(int j=i+1;j<n&&es;j++) if(adj[i]>>j&1){ set b[MAXN]; memcpy(b,adj,sizeof(set)*n); b[i]&=~(1u<<j); b[j]&=~(1u<<i); if(connV(V,b) && Rc(V,b)<=R0+1e-12) es=0; }
    if(!es) continue; stuck++;
    int ok=0;
    for(int v=0;v<n&&!ok;v++){ set W=V&~(1u<<v); if(!connV(W,adj)) continue; double dr=R0-Rc(W,adj);
      if(dr>=0.5-1e-12) ok=1;
      else if(dr>=-1e-12){ for(int w=0;w<n&&!ok;w++) if(w!=v){ set Nw=adj[w], Nv=adj[v]|(1u<<v); if((Nw&~(1u<<v)&~Nv)==0 && (Nw&~(1u<<v))) ok=2; } } }
    if(!ok){ bad++; if(bad<=5) printf("NO MOVE %s\n",line); }
  }
  printf("stuck %ld without (M3)/(M4) move: %ld\n",stuck,bad);
}
