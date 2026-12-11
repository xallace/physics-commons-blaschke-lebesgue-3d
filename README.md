# Least volume of a three-dimensional body of constant width

Supporting material for a new-problem proposal to
[Physics Commons](https://openrsi.foundation/openrsi-physics/): the
three-dimensional Blaschke–Lebesgue problem (Bonnesen–Fenchel / Meissner conjecture).

## The problem in three lines

A convex body in space has constant width `w` if every pair of parallel supporting
planes is `w` apart, so a two-point measurement between parallel anvils reads `w` in
every direction. Let `m3` be the least volume of such a body for `w = 1`.
The conjecture says `m3 = V_M = pi (2/3 - (sqrt(3)/4) arccos(1/3)) = 0.419860045965...`,
the common volume of the two Meissner tetrahedra. It has been open since 1934.

## Status on 11 December 2026

| Lower bound on `m3` | Source | Date | Standing |
| --- | --- | --- | --- |
| `0.364916 = (pi/3)(3 sqrt(6) - 7)` | Chakerian, Pacific J. Math. 19 | 1966 | peer-reviewed |
| `0.380799 = 4 pi / 33` | Nishioka, J. Math. Anal. Appl. 566 | June 2026 | peer-reviewed |
| `0.411040 = (130838246407123 / 10^15) pi` | Hyra, manuscript on GitHub | 15 Aug 2026 | exact rational certificate, not peer-reviewed |
| `0.41275 = 1651/4000` | Jiang, arXiv:2610.13964 | 8 Sep 2026 | analytic preprint, not peer-reviewed |
| `0.4144 = 259/625` | lowrank/3d-blaschke-lebesgue | 16–29 Nov 2026 | Lean 4.35 formal proof, not peer-reviewed |

Upper bound: `V_M = 0.419860045965...` (Meissner tetrahedra). The open gap is
`0.00546`, which is 1.30 % of `V_M`.

## Files

| File | Purpose |
| --- | --- |
| `constants.py` | All constants of the proposal at 30 digits, the ordering of the bounds, and the metrology figures. |
| `meissner_check.py` | Builds both Meissner tetrahedra from their definition (an intersection of unit balls) and checks numerically that they have constant width 1 and volume `V_M`. |
| `results/constants_output.txt` | Full output of `constants.py`. |
| `results/meissner_check_output.txt` | Full output of `meissner_check.py`. |
| `log.md` | Work log: sources opened, commands run, numbers obtained. |

## Reproduce

```
python constants.py
python meissner_check.py
```

Python 3 with `mpmath` (for `constants.py`) and `numpy` (for `meissner_check.py`).
The recorded run used Python 3.13.11, mpmath 1.3.0 and numpy 2.5.4.
`meissner_check.py` takes two to three minutes on a desktop PC.

## What the numerical check shows, and what it does not

`meissner_check.py` uses no volume formula. For each body it finds the radial
function by bisection on the membership test, integrates it on two grids, and
measures the width as `h(n) + h(-n)` in 300 random directions.

| Body | Volume, grid 600 x 1200 | Reference | Width in 300 directions |
| --- | --- | --- | --- |
| Reuleaux tetrahedron | 0.422157679 | 0.422157733 | 1.000000000 to 1.024890691 |
| Meissner tetrahedron, kept edges share a vertex | 0.419860022 | 0.419860046 | 0.999999990 to 1.000000000 |
| Meissner tetrahedron, kept edges form a triangle | 0.419860022 | 0.419860046 | 0.999999990 to 1.000000000 |

For the Meissner tetrahedra the volume error is `6.3e-8` on the 300 x 600 grid and
`2.4e-8` on the 600 x 1200 grid. The Reuleaux tetrahedron is included as a
control: it is not of constant width, and the script finds widths up to 1.0249.

This is a floating-point check of published values. It is not a proof, and it
says nothing about whether a body of smaller volume exists.

## Not checked here

The lower bounds in the table are quoted from their sources. The Lean build of
`lowrank/3d-blaschke-lebesgue` was not re-run; its continuous-integration results
were read through the GitHub API (runs named "Complete unconditional Lean theorem"
report success at commits `cdbd1d1` on 16 November 2026 and `b928038` on
29 November 2026).

## Why a mechanical designer cares

Centreless grinding and lapping produce lobed parts of constant diameter, and a
two-point diameter measurement does not reveal them (Thalmann and Kündig, METAS).
The planar case is the three-lobed orbiform shown in the
[Banana Shaft Lab](https://xallace.github.io/iso14405-banana-shaft/), where the
answer is the Reuleaux triangle, 10.27 % short of the disc. In space the
conjectured answer is 19.81 % short of the ball; the best figure with a formal proof is 20.86 %.

## Sources

1. G. D. Chakerian, Sets of constant width, Pacific J. Math. 19 (1966) 13–21. https://doi.org/10.2140/pjm.1966.19.13
2. B. Kawohl and C. Weber, Meissner's mysterious bodies, Math. Intelligencer 33 (2011) 94–101. https://doi.org/10.1007/s00283-011-9239-y (author's version: http://www.mi.uni-koeln.de/mi/Forschung/Kawohl/kawohl/pub100.pdf)
3. H. Anciaux and B. Guilfoyle, On the three-dimensional Blaschke-Lebesgue problem. https://arxiv.org/abs/0906.3217
4. H. Anciaux and N. Georgiou, The Blaschke-Lebesgue problem for constant width bodies of revolution. https://arxiv.org/abs/0903.4284
5. R. Hynd, The density of Meissner polyhedra. https://arxiv.org/abs/2304.04035
6. B. Bogosel, Volume computation for Meissner polyhedra and applications. https://arxiv.org/abs/2310.17672
7. A. Arman, A. Bondarenko, A. Prymak and D. Radchenko, Small volume bodies of constant width with tetrahedral symmetries, SIGMA 21 (2025) 109. https://arxiv.org/abs/2406.18428
8. A. Nishioka, An improved lower bound for the three-dimensional Blaschke–Lebesgue problem from spectral and dual perspectives, J. Math. Anal. Appl. 566 (2027) 131038. https://arxiv.org/abs/2606.01754
9. Hyra, A certified geometric lower bound for the three-dimensional Blaschke–Lebesgue problem, manuscript dated 15 August 2026. https://github.com/Tencent-Hunyuan/Hyra-results/commit/984791ea502c0d3f29f0f95f72c00451d2c1abfa
10. Y. Jiang, A 0.41275 lower bound for the three-dimensional Blaschke-Lebesgue problem. https://arxiv.org/abs/2610.13964
11. lowrank/3d-blaschke-lebesgue, A self-contained proof of the 0.4144 constant-width volume bound, with a Lean 4.35 formalization. https://github.com/lowrank/3d-blaschke-lebesgue/tree/b92803823559576ecf6d487524c36a91d2e06740
12. B. Bogosel, Isoperimetric problems related to extremal diameter graphs in 3D: theoretical and numerical aspects. https://arxiv.org/abs/2608.26395
13. B. Duan and D. Zhang, On the n-dimensional Blaschke-Lebesgue problem. https://arxiv.org/abs/2610.38257
14. Local volume minimality of Meissner's bodies, Hexagon 2611.01235v1, contributed by A. Prymak. https://hexagonmath.org/2611.01235v1
15. R. Thalmann and D. Kündig, Which diameter matters?, MacroScale: Recent developments in traceable dimensional measurements. https://oar.ptb.de/files/download/681c517853218de84f08e68b
