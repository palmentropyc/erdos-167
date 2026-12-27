// sweepB.cpp -- second, separately written checker.  Reads graph6 lines (the COMPLEMENT F of the
// graph G to be tested) from stdin, e.g.  geng -q 12 0:24 r/m | ./sweepB 12
// Edges are bits of a 128-bit word. S = edge-disjoint triangles, X = monochromatic edges of a 2-colouring.
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
typedef unsigned __int128 B;
static inline int pc(B x){return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64));}
int main(int argc,char**argv){
  int n=atoi(argv[1]); int factor= argc>2?atoi(argv[2]):2;      // factor 1 is a control that must fail
  std::vector<std::vector<int>> id(n,std::vector<int>(n,-1)); int m=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++) id[i][j]=id[j][i]=m++;   // graph6 bit order
  B full=0; for(int k=0;k<m;k++) full|=(B)1<<k;
  std::vector<B> T; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)
    T.push_back(((B)1<<id[a][b])|((B)1<<id[a][c])|((B)1<<id[b][c]));
  std::vector<B> mono; std::vector<std::pair<int,int>> ord;
  for(int s=0;s<(1<<(n-1));s++){ int k=__builtin_popcount(s); ord.push_back({abs(2*k-n),s}); }
  std::sort(ord.begin(),ord.end());
  for(auto&o:ord){ B x=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(((o.second>>i)&1)==((o.second>>j)&1)) x|=(B)1<<id[i][j];
    for(B t:T) if(!(t&x)){puts("internal error");return 2;} mono.push_back(x); }  // every X meets every triangle
  std::vector<unsigned long long> cnt(m+1,0); unsigned long long tot=0,second=0,bad=0; char line[256];
  std::mt19937 rng(12345); std::vector<B> R=T; int need=(m+5)/6;
  while(fgets(line,sizeof line,stdin)){
    if(line[0]=='>'||line[0]=='\n') continue;
    if(line[0]-63!=n || (int)strcspn(line,"\n")!=1+need){fprintf(stderr,"bad line %s",line);return 3;}
    B F=0; for(int k=0;k<m;k++) if(((line[1+k/6]-63)>>(5-k%6))&1) F|=(B)1<<k;
    B G=full&~F; tot++; cnt[pc(G)]++;
    int best=0; B av=G; for(B t:T) if((t&av)==t){av&=~t;best++;}
    if(pc(G&~av)!=3*best){puts("internal error 2");return 2;}
    bool ok=false; for(B x:mono) if(pc(G&x)<=factor*best){ok=true;break;}
    if(!ok){ second++;
      for(int r=0;r<5000&&!ok;r++){ std::shuffle(R.begin(),R.end(),rng); int k=0; av=G; for(B t:R) if((t&av)==t){av&=~t;k++;}
        if(k>best){best=k; for(B x:mono) if(pc(G&x)<=factor*best){ok=true;break;}} }
      if(!ok){bad++; if(bad<=20) printf("NOT CERTIFIED %s",line);} } }
  printf("n=%d graphs=%llu second=%llu notcertified=%llu\n",n,tot,second,bad);
  for(int k=0;k<=m;k++) if(cnt[k]) printf("E %d %llu\n",k,cnt[k]);
  return bad?1:0; }
