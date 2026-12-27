#!/bin/sh
# Usage:  NAUTY=/path/to/built/nauty2_9_3  [FULL=1] [JOBS=4]  sh run_all.sh
# NAUTY: directory of nauty 2.9.3 after "./configure && make geng gtoolsW.o"
#   (https://pallini.di.uniroma1.it/nauty2_9_3.tar.gz, sha256 9fc4edae04f88a0f5883985be3b39cf7f898fd6cc96e96b9ee25452743cc1b5b)
# Also needs Python 3, a C and a C++ compiler, and perl (only for the time limits: TL seconds per program, default 5400).
# Without FULL=1 only part 0 of 40 of the n=12 sweep is run (about 2 minutes in all); its counts are compared between the
# two checkers.  FULL=1 runs all 40 parts (about 54 CPU minutes in all) and also compares the totals with Polya's formula.
set -e
cd "$(dirname "$0")/code"; : "${NAUTY:?set NAUTY to a built nauty 2.9.3 directory}"; JOBS=${JOBS:-4}
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT; GENG="$NAUTY/geng"; TL=${TL:-5400}; export W GENG TL NAUTY
lim(){ perl -e 'alarm shift; exec @ARGV or die "exec failed"' "$TL" "$@"; }
echo "== arithmetic of the pairs (n,e)";            lim python3 pairs.py
echo "== high-vertex types (Step 1)";                lim python3 charges.py
echo "== Lemma A certificates";                      lim python3 nine_verify.py
echo "== test of Lemma 4 on random embeddings";      lim python3 lemma_test.py 200
O="$NAUTY/gtoolsW.o $NAUTY/nautyW1.o $NAUTY/nautilW1.o $NAUTY/naugraphW1.o $NAUTY/schreierW.o $NAUTY/naurng.o"
compA(){ cc -O3 -march=native $2 -I"$NAUTY" -DMAXN=WORDSIZE -DWORDSIZE=32 -DOUTPROC=tuzaA -DSUMMARY=tuzaA_summary -o "$1" "$NAUTY/geng.c" sweepA.c $O; }
compA "$W/A"; compA "$W/A1" -DFACTOR_NUM=1; c++ -O3 -march=native -std=c++17 -o "$W/B" sweepB.cpp
maxe(){ echo $(( $1*($1-1)/2 - (7*$1+1)/2 )); }     # complement of a graph with at least 7n/2 edges
for n in 8 9 10 11; do m=$(maxe $n)
  echo "== n=$n, complement with at most $m edges"; sh part.sh $n $m 0 1
  python3 cmp.py $n $m "$W/$n.0.logA"; python3 cmp.py $n $m "$W/$n.0.logB"; done
echo "== control: with |X| <= |S| instead of 2|S| both checkers must complain"
"$W/A1" 8 0:4 2>/dev/null | grep -q HARD || { echo "control A did not fail"; exit 1; }
"$GENG" -q 8 0:4 > "$W/8.g6"; if "$W/B" 8 1 < "$W/8.g6" > "$W/8.ctl"; then echo "control B did not fail"; exit 1; fi
grep -q "NOT CERTIFIED" "$W/8.ctl" || { echo "control B stopped for another reason"; exit 1; }
echo "== control: a generator that stops early must be noticed (two FAILED lines expected)"
printf '#!/bin/sh\n"$NAUTY/geng" "$@" | head -n 1000\n' > "$W/cut"; printf '#!/bin/sh\n"$NAUTY/geng" "$@" | head -n 1000\nkill -9 $$\n' > "$W/die"
chmod +x "$W/cut" "$W/die"; mkdir "$W/c"; cp "$W/A" "$W/B" "$W/c"
for g in cut die; do if GENG="$W/$g" W="$W/c" sh part.sh 10 $(maxe 10) 0 1; then echo "control '$g' was not noticed"; exit 1; fi; done
if [ "$FULL" = 1 ]; then PARTS=$(seq 0 39); else PARTS=0; fi; M=$(maxe 12)
echo "== n=12, complement with at most $M edges, parts: $(echo $PARTS)"
for i in $PARTS; do echo "$i"; done | xargs -P "$JOBS" -I{} sh part.sh 12 $M {} 40
for i in $PARTS; do grep -h SUMMARY "$W/12.$i.logA"; grep -h "^n=" "$W/12.$i.logB"; done
if [ "$FULL" = 1 ]; then python3 cmp.py 12 $M "$W"/12.*.logA; python3 cmp.py 12 $M "$W"/12.*.logB; fi
echo "ALL CHECKS PASSED"
