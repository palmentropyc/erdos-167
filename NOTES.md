# Notes, #167

## Prior-work searches (27 December 2026)
- erdosproblemaday.com/problem/167 and its 14 submissions (27 December): read; the last one, vbeqsw, is on circulant graphs with at most 43 vertices. Closest: 356dmt (census n ≤ 11). None of the 14 submissions treats surfaces.
- ops/zfile.py 167 (Zenodo by file name, since September 2026): 107 records, 15 with a matching file name, none of them about Tuza's conjecture.
- Zenodo 10.5281/zenodo.25042547 (abstract read): fractional version, τ ≤ (15/8)ν* on surfaces of Euler characteristic ≥ 0. For those surfaces the integer inequality is already in Puleo's case mad < 7. It does not treat negative Euler characteristic.
- github.com/shiruilin2026/tuza-conjecture, commit 1a37944d (12 December 2026): README, and in Tuza_Sparse.tex the abstract, the introduction and the first lemmas on a first failure, the degree lemma, and the statement and end of the proof of the 1831/233 theorem. Its certificates were not run. No mention of surfaces in Tuza_Sparse.tex.
- arXiv:2002.07925v2 (Botler, Fernandes, Gutiérrez): Section 4 read from Theorem 4.1 to Proposition 4.7; Lemma 4.4 takes independent sets of the dual graph as triangle packings.
- ops/ghprior.sh 167 with 'eleven vertices' and 'Tuza genus': no result on 12 vertices or on surfaces. A repository of the same day treats circulant graphs with up to 43 vertices.
- GitHub code search "Tuza" + "12 vertices" / "genus" / "Euler characteristic": nothing relevant.
- ops/prior.py (DataCite; OpenAlex answered 429 every time): "Tuza's conjecture genus surface" 0, "Tuza conjecture embeddable graphs Euler characteristic" 0, "triangle packing covering toroidal graphs genus" 0, "Tuza conjecture twelve vertices" 1 (Schubr, local reductions towards Δ = 11, not a proof of that case), "Tuza's conjecture" 184 records, reduced to 47 titles, all read as titles; those on density or degree also as abstracts.
- arXiv: "Tuza" + triangles (47 titles); "Tuza" with genus, surface, embedded: nothing relevant.
- Web search on Tuza and surfaces: nothing.
- research.luminaryoddities.org front page and the plasma-ai/erdos index README: no entry found for this problem; the README of plasma-ai/erdos-167 could not be read.

## Relation with the density preprints of 2026
Not used in the proofs. If the preprint on mad ≤ 15/2 (Zenodo 24429313) is correct:
- its proof gives 2e/n > 15/2 for a minimal counterexample, so n ≤ −4χ − 1;
- χ = −3: n ≤ 11, covered by Kandasamy's preprint or by the census of 356dmt;
- χ = −4: the pairs with n ≥ 12 are (12, 46–48), (13, 49–51), (14, 53–54), (15, 57); Lemma 4 and the Edwards–Erdős bound close all nine, and n ≤ 11 is covered by the census. So χ = −4 follows from that preprint, Lemma 4 and a census to 11 vertices. An earlier version of these notes said that it did not; that was wrong.
- with Lemma 4 it would give n ≤ −3χ − 1 in general.
The density bound 1831/233 of the GitHub repository is proved there for a first failure of a joint assertion (inequality and equality case), not for every minimal counterexample. With Lemma 4 it would also give χ = −4.
What remains new without any of these: Theorems 1, 2 and 3 from published theorems (Puleo; Cames van Batenburg, Goedgebeur, Joret; Edwards) and our computations.

## Doubts
- Lemma 2.7 of Puleo is used in full strength in Step 1. Statements were read in the arXiv version 3; the proofs were read only in part.
- The definition of "thin" lost an overline in the text extraction of the PDF; it is the complement of G[N(v)] that contains a matching of size 3, as Lemma 2.7(a) shows.
- Lemma A is a finite check. Two configurations with a K5 neighbourhood were not reducible by subsets of the three degree-5 vertices; they do not occur when 2e − 7n ≤ 1.
- Completeness of the list of graphs rests on nauty. The totals for each number of edges agree with Pólya's formula.

## Not done
- n = 13 needs about 3.6·10^12 graphs with this method.
- χ = −5: 13 pairs (n, e); χ = −6: 37 pairs. Stronger cut bounds for near-7-regular graphs would be the next step.

## Final runs (27 December 2026)
- Short run from a clean copy, JOBS=4: exit 0, 1 min 56 s.
- FULL=1 JOBS=4 from a clean copy: exit 0, 11 min 42 s (54 CPU minutes).
- Negative tests: a generator cut after 60,000,000 graphs in the n = 12 part makes the run stop with exit 1, both when it ends normally (the counts of the two checkers differ) and when it is killed (its status is read). With a time limit of 1 second the run stops. `lemma_test.py` with a wrong independence number fails also under `python3 -O`.

## Further searches (27 December 2026, evening)
- `ztitle.py 167` (328 records read): one relevant, Zenodo 25323030 (split graphs, and another problem); only its abstract was read. Not about surfaces.
- `ghtree.py 167`, ten public collections: 1337isnot1337/solved-conjectures has results/erdos-167-fan-gain (a criterion of Jandhyala), results/tuza-conjecture (gluing along small interfaces, claw-free anti-Gallai graphs) and results/tuza-single-spine-triangles; Mandrilsquad1441 has circulant graphs. I read the README files and searched the text of issues 312, 2215 and 2380 and of results/tuza-conjecture/PROOF.md for surfaces, genus, average degree and minimal counterexamples: nothing on surfaces or on a census of small orders.
