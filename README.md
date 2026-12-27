# Erdős #167 (Tuza's conjecture) — PARTIAL

τ(G) ≤ 2ν(G) is proved here for

1. every graph with at most 12 vertices (computer-assisted), and
2. every graph, of any order, that embeds in a closed surface of Euler characteristic ≥ −4: orientable genus ≤ 3, non-orientable genus ≤ 6.

Also: a minimal counterexample embedded in a closed surface of Euler characteristic χ has at most −4χ − 2 vertices. Puleo (2015) has −6χ for orientable surfaces. The proof of a 2026 preprint on maximum average degree at most 15/2 (Zenodo 24429313) gives −4χ − 1, one more. If that preprint is correct, χ = −4 also follows from it, Lemma 4 of `PROOF.md` and a census through 11 vertices; the proof given here does not use it.

Tuza's conjecture itself stays open.

- `PROOF.md`: statements, proofs, and what is computed.
- `code/sweepA.c`, `code/sweepB.cpp`: two separately written checkers for the graphs on at most 12 vertices.
- `code/nine_verify.py`, `cert/nine_cert.json`: 43 certificates of reducibility (Lemma A) and their checker.
- `code/charges.py`, `code/pairs.py`: the finite bookkeeping in Theorems 2 and 3.
- `code/part.sh`: runs one part of the sweep with both checkers and compares their counts.
- `run_all.sh`: runs everything; needs Python 3, perl, a C/C++ compiler and nauty 2.9.3. `FULL=1` repeats the whole 12-vertex sweep and compares it with Pólya's formula.
- `logs/`: output of a short and a full run.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it, and there is no formal (Lean) proof.
