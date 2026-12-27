#!/bin/sh
# One part of the sweep with both checkers.  Usage: sh part.sh n maxe p N   (environment: W, GENG, TL)
# Fails if any of the three programs fails, dies or passes TL seconds, if a graph is left without a certificate,
# or if the two checkers did not read the same number of graphs for every number of edges.
n=$1; m=$2; p=$3; N=$4; t="$W/$n.$p"; err(){ echo "FAILED n=$n part $p/$N: $1"; exit 1; }
lim(){ perl -e 'alarm shift; exec @ARGV or die "exec failed"' "$TL" "$@"; }
lim "$W/A" $n 0:$m $p/$N > "$t.outA" 2> "$t.logA" || err "checker A stopped"
test ! -s "$t.outA" || err "checker A left a graph"
grep -q "HARD=0 VERIFYFAIL=0" "$t.logA" || err "checker A has no clean summary"
{ lim "$GENG" -q $n 0:$m $p/$N; echo $? > "$t.stat"; } | lim "$W/B" $n > "$t.logB" || err "checker B stopped"
test "$(cat "$t.stat")" = 0 || err "geng stopped with status $(cat "$t.stat")"
grep -q "notcertified=0" "$t.logB" || err "checker B left a graph"
grep '^E ' "$t.logA" > "$t.cntA"; grep '^E ' "$t.logB" > "$t.cntB"; test -s "$t.cntA" || err "no counts"
cmp -s "$t.cntA" "$t.cntB" || err "the two checkers read different numbers of graphs"
