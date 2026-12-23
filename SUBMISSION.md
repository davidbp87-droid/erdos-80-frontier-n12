# Submission text (ready, not submitted)

Problem: Erdős #80 (equivalently #600). Partial, computational only.

PARTIAL: exact frontier cells at twelve vertices. With M_k(n) as in your
#80 report (maximum edges of an n-vertex graph where every edge lies in a
triangle and in at most k triangles): M_2(12) = 36 and M_3(12) = 40,
extending the verified n = 11 frontier (submission cuy75w) in the two
columns that were new there. Also certified, with no novelty claim:
M_4(12) = 48 (K_{4,4,4}), M_8(12) = M_9(12) = 60 (K_12 minus a perfect
matching). For #600: e(12,3) = 37, e(12,4) = 41, e(12,5) = 49,
e(12,9) = e(12,10) = 61. Nothing asymptotic; cells k = 5,6,7 at n = 12
are not determined.

Witnesses: a 6-regular 36-edge graph with every edge in exactly two
triangles (k = 2); a 40-edge graph, degrees 6/7, book sizes 2-3 (k = 3).
Upper bounds: SAT unsatisfiability with DRAT certificates, split by the
maximum degree D (vertex 0 of degree D, N(0) = {1..D}, degrees ordered
within blocks — all WLOG by relabelling): E = 37, D = 7..11 for k = 2;
E = 41, D = 7..11 for k = 3; E = 49, D = 9..11 for k = 4; E = 61, D = 11
for k = 8, 9. All 15 DRAT proofs verify with drat-trim; CNFs regenerate
deterministically from a stdlib-only encoder; ./check.sh runs everything.

Controls: same encoding gives M_2(10) <= 26, M_2(11) <= 30, M_3(11) <= 36,
matching your reports and cuy75w. An early per-vertex bound valid only
for k = 2 was caught by a heuristic witness, corrected, and all k >= 3
cases rerun (details in README).

Limits: encoder not formally verified; DRAT checks the CNFs, not the
encoding argument. Novelty searched 23 Dec 2026 (your reports/submissions,
web, Zenodo): no n = 12 values found; that is a search miss, not proof.

Tools: Muse (Anthropic) chose the problem, wrote encoder/heuristic/
text and ran the computation; CaDiCaL 3.1.1 produced the proofs,
drat-trim checked them. No Lean, no human mathematician.

Repository: https://github.com/davidbp87-droid/erdos-80-frontier-n12 (commit ebc9c5e)
