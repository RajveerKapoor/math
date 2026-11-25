#include <stdio.h>
#include <string.h>
typedef unsigned long long set; int n; set G[64];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) G[i]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){G[i]|=1ULL<<j; G[j]|=1ULL<<i;} bit--; } }
int main(){ char line[512]; long red=0,tc=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); set split=0; int ok=1;
    for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n;j++){ set x=G[i]^G[j]; if(!x){ok=0;break;} if(!(x&(x-1))) split|=x; }
    if(!ok) continue; red++; if(split==((1ULL<<n)-1)){ tc++; if(tc<=5) printf("twin-critical: %s\n",line);} }
  fprintf(stderr,"reduced=%ld twin-critical=%ld\n",red,tc); }
