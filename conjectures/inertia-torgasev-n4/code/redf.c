#include <stdio.h>
#include <string.h>
typedef unsigned long long set; int n; set G[64];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) G[i]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){G[i]|=1ULL<<j; G[j]|=1ULL<<i;} bit--; } }
int main(){ char line[512]; while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); int ok=1;
  for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n;j++) if(G[i]==G[j]){ok=0;break;} if(ok) puts(line);} }
