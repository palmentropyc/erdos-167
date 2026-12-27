# Erdős #167 (Tuza's conjecture): graphs on at most 12 vertices, and graphs on surfaces of Euler characteristic at least −4

For a finite simple graph G, ν(G) is the largest number of edge-disjoint triangles and τ(G) the least number of edges meeting every triangle. Tuza's conjecture is τ(G) ≤ 2ν(G) for every G. It stays open.

## Results

**Theorem 1 (computer-assisted).** τ(G) ≤ 2ν(G) for every graph with at most 12 vertices.

**Theorem 2 (uses Theorem 1 only for n ≤ 9).** Let G be a counterexample to Tuza's conjecture all of whose proper subgraphs satisfy it, and suppose G embeds in a closed surface of Euler characteristic χ. Then χ < 0 and |V(G)| ≤ −4χ − 2. (Hence, for each surface, only graphs with at most −4χ − 2 vertices have to be checked.)

**Theorem 3 (uses Theorem 1 and one small finite check).** τ(G) ≤ 2ν(G) for every graph that embeds in a closed surface of Euler characteristic at least −4, that is, in an orientable surface of genus at most 3 or a non-orientable surface of genus at most 6. There is no bound on the number of vertices.

## What was known (sources opened)

- G. J. Puleo, *Tuza's conjecture for graphs with maximum average degree less than 7* (arXiv:1308.2211v3; European J. Combin. 2015), called [P]. It proves the case mad < 7, deduces that a smallest counterexample of orientable genus γ ≥ 2 has at most 12(γ−1) = −6χ vertices (Prop. 3.3), and settles genus 2 by computer. The bound is stated for orientable surfaces; the inequalities 7n ≤ 2e ≤ 6n − 6χ behind it give n ≤ −6χ for a minimal counterexample on any closed surface. The paper says that the computation "quickly becomes intractible" for higher genus.
- W. Cames van Batenburg, J. Goedgebeur, G. Joret, *Large independent sets in triangle-free cubic graphs: beyond planarity* (arXiv:1911.12471v2; Advances in Combinatorics 2020:7), called [CGJ].
- A. Kandasamy, arXiv:2610.15269 (preprint): the case Δ ≤ 10, which contains all graphs on at most 11 vertices. Submission 356dmt on erdosproblemaday.com: a census through 11 vertices.
- Zenodo 10.5281/zenodo.24429313 (preprint, November 2026; it uses Kandasamy's preprint), called [Z]. The theorem is the case mad ≤ 15/2. Its proof, not the theorem as stated, shows that a minimal counterexample has 2e/n > 15/2. With e ≤ 3n − 3χ this gives n ≤ −4χ − 1, one more than Theorem 2, by another route.
- R. Shi, `Tuza_Sparse.tex` in github.com/shiruilin2026/tuza-conjecture (12 December 2026, unrefereed; its README says that the proofs still need independent verification), called [S]. It claims the case mad ≤ 1831/233 ≈ 7.858. Its proof bounds the average degree of a *first failure*: a graph for which τ ≤ 2ν fails, or τ = 2ν holds although some triangle component is neither K₄ nor K₅, while no subgraph with fewer edges has this defect. A minimal counterexample need not be a first failure, but it contains one.
- F. Botler, C. G. Fernandes, J. Gutiérrez, *On Tuza's conjecture for triangulations and graphs with small treewidth* (arXiv:2002.07925v2), called [BFG]. Lemma 4.4 there takes an independent set of the dual graph of a planar triangulation as a triangle packing and gets at least a third of the faces from Brooks' theorem. Lemma 4 below uses the same idea on other surfaces, with 3/8 in place of 1/3.

**What would follow from the two density preprints.** These remarks are conditional and are not used in any proof below. The arithmetic is in `pairs.py`.

- *χ = −3, if [Z] is correct:* n ≤ 11, and Kandasamy's theorem covers those graphs.
- *χ = −4, if [Z] is correct:* a minimal counterexample with n ≥ 12 has (n, e) among (12, 46–48), (13, 49–51), (14, 53), (14, 54), (15, 57). For each of them Lemma 4 and (E) below give τ ≤ 2ν, and a census through 11 vertices covers the rest. So [Z], Lemma 4 and that census together also give the case χ = −4 of Theorem 3. In general 4e ≥ 15n + 1, Lemma 4 and (E) give 2ν − τ ≥ (4e − 11n + 12χ − 1)/4 ≥ n + 3χ, so under [Z] a minimal counterexample would have n ≤ −3χ − 1, which is stronger than Theorem 2 for χ ≤ −2.
- *χ = −4, if the density bound of [S] is correct:* a counterexample contains a first failure H, with τ(H) ≥ 2ν(H) and, by [S], connected and of minimum degree at least 5. The proof of Lemma 4 then applies to H, except that a cubic exceptional graph has to be excluded by f ∉ {14, 22}. The pairs (n, e) of H are (9, 36), (10, 40–42), (11, 44), (11, 45) and (12, 48); the first is K₉, with τ = 16 and ν = 12, and for the others Lemma 4 and (E) give τ < 2ν. So this would also give the case χ = −4.

Theorems 1, 2 and 3 below use none of the 2026 preprints.

## Tools

Call a counterexample *minimal* if every proper subgraph satisfies Tuza's inequality. Let G be minimal, n = |V|, e = |E|.

**(P)** By [P], Lemmas 2.2, 2.6, 2.7 and 2.8: G has no reducible set, δ(G) ≥ 5, and 2e ≥ 7n. We write σ = 2e − 7n ≥ 0. G is connected, and no edge-disjoint decomposition G = G₁ ∪ G₂ into proper subgraphs exists in which every triangle of G lies in G₁ or in G₂ (τ and ν would add up).

**(C)** By [CGJ], Theorem 7: a triangle-free graph D with maximum degree at most 3 that contains none of six graphs F₁₁, F₁₄⁽¹⁾, F₁₄⁽²⁾, F₁₉⁽¹⁾, F₁₉⁽²⁾, F₂₂ (the index is the number of vertices) as a subgraph has α(D) ≥ 3|D|/8. The graphs on 14 and 22 vertices are cubic; those on 11 and 19 vertices have a unique vertex of degree less than 3 (both facts are stated in [CGJ] after Conjecture 5). All six are 2-connected, so that vertex has degree 2.

**(E)** The Edwards–Erdős bound (stated for instance in the abstract of arXiv:1112.3506): a connected graph has a bipartite subgraph with at least e/2 + (n−1)/4 edges. Deleting the other edges leaves no triangle, so τ ≤ e − ⌈e/2 + (n−1)/4⌉.

## Proof of Theorem 1

Take a counterexample with at most 12 vertices and with |V| + |E| minimum. It is minimal, so 7n/2 ≤ e ≤ n(n−1)/2 by (P), which forces n ≥ 8. So G is one of the graphs with

(n, e) : (8, 28), (9, 32–36), (10, 35–45), (11, 39–55), (12, 42–66).

There are 1, 20, 4577, 1 850 130 and 3 123 639 542 isomorphism classes. For each one the program finds edge-disjoint triangles S and a 2-colouring of the vertices with at most 2|S| monochromatic edges. The monochromatic edges meet every triangle, so τ ≤ 2|S| ≤ 2ν. ∎

*What is computed.* The complements (at most 24 edges when n = 12) are generated by nauty 2.9.3 `geng`. The number of graphs for each pair (n, e) was compared with Pólya's enumeration and agrees in every case. Two separately written checkers were used: `sweepA.c`, compiled into geng, and `sweepB.cpp`, which reads graph6 and works with edge bit sets. Each verified every graph in the list, and for every part of the list the two programs read the same number of graphs for each number of edges.

## The embedding lemma

**Lemma 4.** Let G be a minimal counterexample, embedded in a closed surface of Euler characteristic χ with every face an open disc. Put f = e − n + χ and t = 3n − 3χ − e. Then t ≥ 0, at most t faces are not triangles, and ν(G) ≥ ⌈3(f − t)/8⌉.

*Proof.* Every face has a boundary walk of length at least 3, and Σ(|F| − 3) = 2e − 3f = t. So at most t faces have length greater than 3, and at least f − t faces are triangles. A face of length 3 is bounded by a triangle of G and uses one side of each of its three edges.

Let D be the graph whose vertices are the triangular faces, two being adjacent when they share an edge. An edge has two sides, so Δ(D) ≤ 3, and triangular faces that are not adjacent in D are edge-disjoint. Hence ν(G) ≥ α(D).

*D is triangle-free.* Two triangular faces cannot share two edges ab, bc: the two corners at b would close up around b and give deg b = 2. Now let F₁, F₂, F₃ be pairwise adjacent, F₁ = abc and F₂ = abd with common edge ab, d ≠ c. Both sides of ab are used, so F₃ contains another edge of F₁, say bc, and it contains ad or bd. The edges bc and ad have four distinct ends, so F₃ = bcd. The corners of F₁, F₂, F₃ at b close up, so deg b = 3. Both cases contradict δ(G) ≥ 5.

*D contains none of the six graphs.* Suppose the triangular faces in a set R span a subgraph of D containing one of them, with vertex set R. If it is cubic, all faces adjacent to faces of R are in R. The surface is connected, so R is the set of all faces, f ∈ {14, 22} and every face is a triangle. Then 7n ≤ 2e = 3f ≤ 66, so n ≤ 9, which Theorem 1 excludes. If it has 11 or 19 vertices, all its vertices but one already have their three neighbours inside R, so exactly one edge ab of G has a face of R on one side and a face outside R on the other. Going around the vertex a, the corners pass between R and its complement an even number of times, and each change happens at an edge at a of that kind. There is exactly one such edge, a contradiction.

So (C) gives α(D) ≥ 3|D|/8 ≥ 3(f − t)/8. ∎

For planar triangulations the inequality ν ≥ α(D) and the bound f/3 are in [BFG, Lemma 4.4].

**Cellular embeddings.** If a connected graph embeds in a closed surface of Euler characteristic χ, it embeds with all faces open discs in one of Euler characteristic χ' ≥ χ: while some face is not a disc, cut along a non-contractible simple closed curve inside that face, cap the holes with discs and keep the component containing G. Each step increases the Euler characteristic of that component.

## Proof of Theorem 2

Embed G with disc faces, with Euler characteristic χ' ≥ χ. By (P) and t ≥ 0, 7n ≤ 2e ≤ 6n − 6χ', so χ' < 0. Write n = −4χ' − j and suppose j ≤ 1. Lemma 4 has f − t = 2e − 4n + 4χ' = 2n + σ − j, so

2ν ≥ 2⌈3(2n + σ − j)/8⌉ ≥ (6n + 3σ − 3j)/4, and by (E) τ ≤ ⌊(6n + σ + 1)/4⌋.

If 2σ ≥ 3j + 1 then τ ≤ 2ν. Otherwise j = 0, σ = 0 or j = 1, σ ≤ 1. In the first case 4 | n and both bounds equal 3n/2. In the second case n ≡ 3 (mod 4), and σ ≡ n (mod 2) gives σ = 1; with n = 4m + 3, 2ν ≥ 2⌈3n/4⌉ = 6m + 6 and τ ≤ 6m + 5. So τ ≤ 2ν always, a contradiction. Hence n ≤ −4χ' − 2 ≤ −4χ − 2. And χ ≤ χ' < 0. ∎

## Proof of Theorem 3

Suppose there is a counterexample that embeds in a surface with χ ≥ −4, and take one with |V| + |E| minimum. It is minimal. By Theorem 1, n ≥ 13. Embed G with disc faces and Euler characteristic χ' ≥ −4. By Theorem 2, 13 ≤ n ≤ −4χ' − 2, so χ' = −4 and n ∈ {13, 14}. Here e ≤ 3n + 12. Comparing Lemma 4 with (E) for each e (`pairs.py`) leaves two cases:

- n = 13, e = 46, σ = 1: f = 29, t = 5, ν ≥ 9;
- n = 14, e = 49, σ = 0: f = 31, t = 5, ν ≥ 10.

**Step 1: no vertex of degree at most 6.** We use the discharging of [P], Lemma 2.8. A vertex u *subsumes* v if N[u] ⊇ N[v]. By [P, Lemma 2.7(a),(b)] the vertices of degree at most 6 ("low" vertices) are independent, and G[N(v)] for a low v is a complete graph minus 0 or 1 edges or, for degree 6, minus a perfect matching (then v is *thin*). Start with charge d(v). A degree-5 vertex receives 2/3 from each vertex subsuming it, a thin vertex 1/6 from each neighbour, and a non-thin degree-6 vertex 1/4 from each vertex subsuming it. All final charges are at least 7. Call final charge minus 7 the *excess*. The excesses are non-negative and add up to 2e − 7n = σ ≤ 1.

*Low vertices.* A degree-5 vertex with neighbourhood K₅ has excess 5 + 10/3 − 7 > 1. So every degree-5 vertex has neighbourhood K₅ − xy, exactly 3 subsuming vertices and excess 0. A non-thin degree-6 vertex has 4 subsuming vertices (excess 0) or 6 (excess 1/2). Thin vertices are not subsumed, and their 6 neighbours have degree at least 8 by [P, 2.7(b),(d)]. Vertices of degree 7 subsume no low vertex, and those of degree 8 subsume no degree-5 vertex [P, 2.7(c),(e)].

*High vertices.* Let u have degree k ≥ 8, subsume p₅ degree-5 and p₆ non-thin degree-6 vertices, and have q thin neighbours. Its excess is k − 7 − 2p₅/3 − p₆/4 − q/6. Restrictions: for k = 8 there are at most 4 low neighbours [P, 2.7(h)], and at most 3 if u subsumes one, v, because |N[u] \ N[v]| = 2 and N(v) has no low vertex; for k = 9 there are at most 5 low neighbours, p₅ + p₆ ≤ 3, and if p₅ + p₆ = 3 there are no other low neighbours [P, 2.7(f),(h)]; for k ≥ 10 there are at most k − 6 low neighbours if u subsumes one [P, 2.7(g)].

*Lemma A (finite check).* No vertex u of degree 9 subsumes three degree-5 vertices v₁, v₂, v₃ whose neighbourhoods are K₅ minus an edge. By the restriction for k = 9, N(u) = {v₁, v₂, v₃} ∪ Q with |Q| = 6, and N(vᵢ) = {u} ∪ Qᵢ with Qᵢ ⊂ Q, |Qᵢ| = 4, and one missing pair inside Qᵢ. Up to relabelling Q there are 43 such configurations. For each, `nine_cert.json` gives a set V₀ ⊆ {v₁, v₂, v₃} with triangles S and edges X showing that V₀ is reducible in the sense of [P, Definition 2.1]. `nine_verify.py` checks the three conditions of the definition for all 83 070 labelled configurations. Only edges known to be present are used, so other adjacencies inside Q do not matter.

*Lemma B.* No three degree-5 vertices v₁, v₂, v₃ with neighbourhoods K₅ − xᵢyᵢ have the same three subsuming vertices w₁, w₂, w₃. Here N(vᵢ) = {w₁, w₂, w₃, xᵢ, yᵢ}. Take

S = {v₁w₂w₃, v₁w₁x₁, v₂w₁w₃, v₂w₂x₂, v₃w₁w₂, v₃w₃x₃},
X = {w₁w₂, w₁w₃, w₂w₃, w₁x₁, w₂x₂, w₃x₃} ∪ {vᵢxᵢ, vᵢyᵢ : i = 1, 2, 3}.

The six triangles are edge-disjoint, |X| = 12 = 2|S|, X contains the six S-edges outside V₀ = {v₁, v₂, v₃}, and a triangle at vᵢ avoiding the edges vᵢxᵢ, vᵢyᵢ uses an edge of w₁w₂w₃. So V₀ is reducible, a contradiction.

*Counting.* By Lemma A the only high type of excess 0, (k, p₅, p₆, q) = (9, 3, 0, 0), does not occur. The other types have excess at least 1/6, so if low vertices exist there are at most 6 high vertices. Double counting gives Σp₅ = 3n₅ and Σq = 6·#thin, and Σp₆ = 4 or 6 per non-thin degree-6 vertex. Running over all multisets of types with total excess at most 1 (`charges.py`, exact fractions) leaves three possibilities for the high vertices:

1. *Three of type (10, 4, 0, 0), with four degree-5 vertices.* Each of the three subsumes all four, which contradicts Lemma B.
2. *Six of type (9, 2, 0, 3), with four degree-5 and three thin vertices.* The six neighbours of a thin vertex have degree at least 8, so they are exactly the set U of these six vertices, and G[U] = K₂,₂,₂. Each u ∈ U has 4 neighbours in U, 3 thin ones and 2 of degree 5, which makes 9. A degree-5 vertex v subsumed by u has N(v) ⊂ N[u] without low vertices, so N(v) ⊂ U. Five vertices of K₂,₂,₂ miss two edges, but G[N(v)] misses at most one. Contradiction.
3. *Four of type (8, 0, 3, 0), with three non-thin degree-6 vertices v₁, v₂, v₃.* All excess is used, so each vᵢ has exactly 4 subsuming vertices, the four high vertices u₁, …, u₄, and N(vᵢ) = {u₁, …, u₄, xᵢ, yᵢ} with xᵢyᵢ ∉ E. The set N[u₁] has 9 elements and contains the seven vertices vᵢ, uⱼ and all xᵢ, yᵢ, so {xᵢ, yᵢ} = {x, y} for every i, and N[uⱼ] = {v₁, v₂, v₃, u₁, …, u₄, x, y}. So only x and y join these seven vertices to the rest, and xy is not an edge. Since n > 9, G splits into two edge-disjoint proper subgraphs, and every triangle lies in one of them. This contradicts (P).

Hence δ(G) ≥ 7.

**Step 2: larger cuts.** Take a partition (A, B) of V(G) with the most crossing edges. Every vertex v has at least ⌈d(v)/2⌉ ≥ 4 crossing edges, so the cut has at least 4·max(|A|, |B|) edges.

- n = 13: the cut has at least 28 edges, so τ ≤ 46 − 28 = 18 ≤ 2ν.
- n = 14: σ = 0 and δ ≥ 7, so G is 7-regular, and the cut has at least 28 edges. If it had exactly 28, then |A| = |B| = 7 and every vertex would have 4 crossing edges, so G[A] would be 3-regular on 7 vertices, which is impossible. So the cut has at least 29 edges and τ ≤ 49 − 29 = 20 ≤ 2ν.

Both cases contradict τ > 2ν. ∎

## What is proved, what is computed

- By hand, from the cited theorems: Lemma 4, Theorem 2, Lemma B, Step 2, and the exclusion of the three cases in Step 1.
- By computer, exact: Theorem 1 (3.1·10⁹ graphs, two checkers), Lemma A (43 certificates, checked by a separate program), the enumeration of types in Step 1 and the list of pairs (n, e).
- Test only, not used in the proof: `lemma_test.py` checks the statements about D in Lemma 4 on 200 random triangulated surfaces with a few edges deleted.

## Limits

The conjecture stays open. For χ = −5 the same bounds leave 13 pairs (n, e), and for χ = −6 (orientable genus 4) 37 pairs; those were not settled. The proof depends on [P] and [CGJ] as published; they were read for the statements used, not re-proved.
