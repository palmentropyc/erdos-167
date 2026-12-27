/* sweepA.c -- output procedure for nauty's geng (compile with -DOUTPROC=tuzaA).
   geng produces the COMPLEMENT F of the graph G to be tested.  For every G we
   build a set S of edge-disjoint triangles and a 2-colouring of the vertices;
   X = set of monochromatic edges meets every triangle, so tau <= |X| and
   nu >= |S|.  Both are re-checked from the adjacency matrix by verify().
   Any G for which |X| <= 2|S| is not reached is printed (graph6-like dump). */
#include "gtools.h"
#include <stdint.h>
#ifndef FACTOR_NUM
#define FACTOR_NUM 2      /* control: compile with -DFACTOR_NUM=1 -> must fail */
#endif
typedef uint32_t u32;
#define P __builtin_popcount
#define LOW(x) __builtin_ctz(x)
static unsigned long long cnt[128], hard1, hard2, fails, total;
static u32 rs=2463534242u;
static inline u32 rnd(void){ rs^=rs<<13; rs^=rs>>17; rs^=rs<<5; return rs; }
typedef struct {int k; unsigned char t[40][3];} pack;

static void greedy(const u32*A,int n,const int*ord,pack*S){
  u32 R[32]; int i; S->k=0;
  for(i=0;i<n;i++) R[i]=A[i];
  for(i=0;i<n;i++){ int v=ord[i]; u32 N=R[v];
    /* greedy matching inside N using remaining edges */
    while(N){ int a=LOW(N); u32 c; N&=N-1; c=R[a]&N;
      if(c){ int b=LOW(c); N&=~(1u<<b);
        S->t[S->k][0]=v;S->t[S->k][1]=a;S->t[S->k][2]=b;S->k++;
        R[v]&=~((1u<<a)|(1u<<b)); R[a]&=~((1u<<v)|(1u<<b)); R[b]&=~((1u<<v)|(1u<<a)); } } }
}
static int inside(const u32*A,int n,u32 side){ int i,s=0; u32 all=(1u<<n)-1;
  for(i=0;i<n;i++) s+=P(A[i]&((side>>i&1)?side:(all&~side))); return s/2; }
static u32 localcut(const u32*A,int n,u32 side,int*val){ int ch=1,i; u32 all=(1u<<n)-1;
  while(ch){ ch=0; for(i=0;i<n;i++){ u32 own=(side>>i&1)?side:(all&~side);
      if(2*P(A[i]&own)>P(A[i])){ side^=1u<<i; ch=1; } } }
  *val=inside(A,n,side); return side; }

/* independent re-check, written only in terms of the adjacency relation */
static int verify(const u32*A,int n,const pack*S,u32 side){
  unsigned char used[32][32]; int i,j,x=0; memset(used,0,sizeof used);
  for(i=0;i<S->k;i++){ int a=S->t[i][0],b=S->t[i][1],c=S->t[i][2];
    if(a==b||b==c||a==c) return 0;
    if(!(A[a]>>b&1)||!(A[b]>>c&1)||!(A[a]>>c&1)) return 0;
    if(used[a][b]||used[b][c]||used[a][c]) return 0;
    used[a][b]=used[b][a]=used[b][c]=used[c][b]=used[a][c]=used[c][a]=1; }
  for(i=0;i<n;i++) for(j=i+1;j<n;j++) if((A[i]>>j&1) && ((side>>i&1)==(side>>j&1))) x++;
  return x<=FACTOR_NUM*S->k; }

void tuzaA(FILE*f,graph*g,int n){
  u32 A[32],all=(1u<<n)-1,best=0; int i,j,e=0,bv=1000,v; pack S,B; int ord[32];
  for(i=0;i<n;i++){ u32 r=0; for(j=0;j<n;j++) if(j!=i && !(g[i]&bit[j])) r|=1u<<j; A[i]=r; e+=P(r); }
  e/=2; total++; cnt[e]++;
  for(i=0;i<n;i++) ord[i]=i;
  greedy(A,n,ord,&B);
  best=localcut(A,n,0x555555u&all,&bv);
  if(bv>FACTOR_NUM*B.k){ hard1++;
    for(j=0;j<20000 && bv>FACTOR_NUM*B.k;j++){
      u32 c=localcut(A,n,rnd()&all,&v); if(v<bv){bv=v;best=c;}
      for(i=n-1;i>0;i--){ int k=rnd()%(i+1),t=ord[i];ord[i]=ord[k];ord[k]=t; }
      greedy(A,n,ord,&S); if(S.k>B.k) B=S; }
    if(bv>FACTOR_NUM*B.k){ hard2++;
      fprintf(f,"HARD n=%d e=%d nuLB=%d tauUB=%d compl:",n,e,B.k,bv);
      for(i=0;i<n;i++) for(j=i+1;j<n;j++) if(!(A[i]>>j&1)) fprintf(f," %d-%d",i,j);
      fprintf(f,"\n"); return; } }
  if(!verify(A,n,&B,best)){ fails++; fprintf(f,"VERIFY-FAIL\n"); }
}
void tuzaA_summary(nauty_counter nout,double cpu){ int e;
  fprintf(stderr,"SUMMARY graphs=%llu geng=%llu secondpass=%llu HARD=%llu VERIFYFAIL=%llu cpu=%.1f\n",total,(unsigned long long)nout,hard1,hard2,fails,cpu);
  for(e=0;e<128;e++) if(cnt[e]) fprintf(stderr,"E %d %llu\n",e,cnt[e]); }
