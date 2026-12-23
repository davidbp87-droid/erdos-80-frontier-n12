# Erdős #80 (and #600): exact frontier cells at twelve vertices

David Balsa <davidbp87@gmail.com>, 23 December 2026. AI-assisted (Muse);
no human mathematician has checked this. **Partial result only** — the
asymptotic questions of Erdős #80 / #600 are untouched.

## Definitions

For a graph `G`, the *book size* of an edge is the number of triangles
containing it. Following the notation of the erdosproblemaday.com working
reports on #80 and #600, let

> `M_k(n)` = maximum number of edges of an `n`-vertex graph in which every
> edge lies in at least one triangle and in at most `k` triangles.

Erdős #80 asks to estimate the largest book forced in dense graphs where
every edge is in a triangle; #600 asks the inverse threshold question, with
`e(n,r) = M_{r-1}(n) + 1`. The exact frontier was known through `n = 9`
(#80 working report, Aug 2026), `n = 10` (#600 working report, Jul 2026),
and `n = 11`: `M_k(11) = 0,21,30,36,40,42,45,48,50,55` for `k = 0..9`
(erdosproblemaday.com submission cuy75w, VERIFIED 22 Dec 2026; only
`M_2(11)=30` and `M_3(11)=36` were new there — `k=1` is OEIS A400028 and
the dense cells are Yan–Zhan book Turán numbers, arXiv:2010.09973).

## Results (computer-assisted, DRAT-certified)

| k | M_k(12) | witness | upper-bound certificate |
|---|---------|---------|--------------------------|
| 2 | **36** | 6-regular, every edge in exactly 2 triangles | no 37-edge example: cases D=7..11 |
| 3 | **40** | degrees 6/7, book sizes 2–3 | no 41-edge example: cases D=7..11 |
| 4 | **48** | K_{4,4,4} | no 49-edge example: cases D=9..11 |
| 8 | **60** | K_12 minus a perfect matching | no 61-edge example: case D=11 |
| 9 | **60** | same | no 61-edge example: case D=11 |

Equivalently for #600: `e(12,3)=37`, `e(12,4)=41`, `e(12,5)=49`,
`e(12,9)=e(12,10)=61`.

Novelty, as far as searches on 23 Dec 2026 (erdosproblemaday.com reports
and submissions, general web, Zenodo) could tell: `M_2(12)=36` and
`M_3(12)=40` are new — they are the first cells past the verified `n=11`
frontier in the two columns that were new there. No novelty is claimed for
`k=4,8,9` (the witnesses are classical; the values may follow from known
book-Turán results we did not fully survey). Cells `k=0,1,5,6,7,10` at
`n=12` are **not** determined here (`M_0=0`, `M_10=66` are trivial;
`M_1` is OEIS A400028 territory).

## Method

Upper bounds are SAT unsatisfiability proofs. For target `(n,k,E)` and a
case `D`, `encode.py` (pure Python stdlib) writes a CNF for:

- edge variables `x_uv`; triangle variables `t_uvw <=> x_uv & x_uw & x_vw`;
- if `x_uv` then `1 <= sum_w t_uvw <= k` (at-least-one clause plus
  `(k+1)`-subset clauses);
- at least `E` edges (sorting network over negated edge variables);
- redundant implied constraints: `K_{k+3}`-free clauses, and per vertex
  `ceil(d_v/2) <= T_v <= k*d_v/2` where `T_v` is the number of triangles at
  `v` (the link of `v` has minimum degree >= 1 and maximum degree <= k on
  `N(v)`; encoded by sorting-network threshold comparisons);
- case split / symmetry breaking: vertex 0 has maximum degree `D` and
  `N(0) = {1..D}` (without loss of generality by relabelling), every
  `d_i <= D`, and degrees are nonincreasing inside the neighbour block
  `{1..D}` and inside the non-neighbour block `{D+1..n-1}` (also WLOG by
  relabelling within blocks).

A graph with at least `E` edges has maximum degree at least
`ceil(2E/n)`, so the listed `D` ranges cover all possibilities
(e.g. `E=37, n=12` forces `D>=7`; `E=61` forces `D=11`).

Each CNF in `certs/` was solved UNSAT by CaDiCaL 3.1.1, producing the
accompanying DRAT proof; every proof was checked with `drat-trim`
(`s VERIFIED`, all 15 cases). Lower bounds are the explicit graphs in
`witnesses.json`, checked by `verify.py`.

Controls: the same encoding reproduces the known UNSAT boundaries
`M_2(10)<=26` (E=27, D=6..9), `M_2(11)<=30` (E=31, D=6..10) and
`M_3(11)<=36` (E=37, D=7..10) — the last two matching the verified
`n=11` frontier. (An early version of the per-vertex bound, `T_v<=d_v`,
is valid only for `k=2`; a heuristic 39-edge `k=3` witness exposed it,
the bound was corrected to `T_v<=k*d_v/2`, and all `k>=3` cases were
rerun. The `k=2` certificates are unaffected.)

## Reproduce

```
python3 verify.py                      # witnesses
python3 encode.py 12 3 41 7 /tmp/x.cnf # regenerate a CNF (deterministic)
gzip -dc certs/n12k3E41D7.cnf.gz | cmp - /tmp/x.cnf
gzip -dc certs/n12k3E41D7.drat.gz > /tmp/x.drat
drat-trim /tmp/x.cnf /tmp/x.drat       # expect: s VERIFIED
./check.sh                             # all of the above, all 15 cases
```

`check.sh` needs `drat-trim` on PATH (https://github.com/marijnheule/drat-trim)
or set `DRAT_TRIM=/path/to/drat-trim`. Any DRAT checker should do.
SHA-256 hashes of all certificate files are in `certs/SHA256SUMS`.

## Limits

The encoding is not formally verified; its correctness rests on the
argument above plus the controls. DRAT checking verifies the CNFs are
UNSAT, not that the CNFs say the right thing — that part needs a human
(or adversarial) read of `encode.py`, which is short and stdlib-only.
Nothing here bears on the asymptotic #80/#600 questions or any prize.
