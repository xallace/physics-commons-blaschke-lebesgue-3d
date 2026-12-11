# Work log

Prepared on 11 December 2026 by an AI agent (Claude, Anthropic, running in the Vector
desktop agent) on the proposer's computer, at the proposer's request. The proposer,
Walter Lehn, asked for a new open problem for Physics Commons that relates to his
engineering portfolio (https://github.com/xallace/xallace.github.io), approved the
choice, and approved publication. No agent transcript is published; this file lists
what was done.

## 1. Instructions and existing lists

- Read https://openrsi.foundation/openrsi-physics/join.txt (309 lines) and the issue
  form `.github/ISSUE_TEMPLATE/submit-problem.yml` of OpenRSI-Foundation/physics-commons.
- Downloaded `data/commons_founding.json` (1953 problems, file generated
  2026-12-04T11:44:02Z) and `data/commons.json` (85 problems).
- Listed all 514 issues of OpenRSI-Foundation/physics-commons with
  `gh issue list --state all`; 54 of them are new-problem proposals.

## 2. The portfolio

Read the README and the pages of the portfolio. Its subjects are ISO GPS tolerancing
and metrology, vehicle dynamics, machine elements (gears, bearings, clutches),
structural mechanics and topology optimisation, kinematics, and a fatigue study.
The Banana Shaft Lab (https://xallace.github.io/iso14405-banana-shaft/) shows a
three-lobed cross-section of constant width: its support function satisfies
h(theta) + h(theta + pi) = 2 R0, so a two-point micrometer reads the same diameter at
every angle. The problem chosen here is the three-dimensional extremal version of
that effect.

## 3. Duplicate check

Searched titles, statements, summaries and tags of both lists, and the issue tracker,
for: constant width, Blaschke, Reuleaux, Meissner, Bonnesen, convex body,
isoperimetric. No listed problem and no proposal concerns bodies of constant width.
(Matches for "Meissner" are superconductivity problems. Issues #168 and #214 contain
the words "constant width" or "width" in an unrelated sense.) The search of the issue
tracker for "Blaschke" and "Meissner" was repeated at 16:18 UTC, when the tracker
had 547 issues: no hits.

The Founding Collection also has no entry on trusses or topology optimisation, tyres
or rubber friction, gears, rolling bearings, or bodies of least resistance.

## 4. Candidates set aside

- Fewest faces of a homogeneous mono-monostatic or monostable polyhedron
  (arXiv:2609.07827, arXiv:2401.17906): precise and checkable in exact arithmetic,
  but a weaker link to the portfolio, and already the subject of a fast record race
  in another public registry.
- Newton's problem of least resistance for convex bodies: open, but the link to the
  portfolio (aerodynamic drag) is loose.
- Exact least-weight (Michell) trusses: closest to the topology-optimisation lab, but
  I found no single benchmark that the recent literature states to be open with a
  published numerical record.

## 5. Literature opened

Every source in the proposal was opened on 11 December 2026. arXiv records were read
on arxiv.org; the list of recent papers came from the arXiv API
(`export.arxiv.org/api/query`, search terms "Blaschke-Lebesgue", "Meissner bodies",
"constant width").

- Chakerian 1966 (PDF at msp.org): conjecture ("volume not less than ... .42"), bound
  (pi/3)(3 sqrt 6 - 7) ~ .365, Blaschke's identity 2V = bS - (2 pi/3) b^3, existence of
  a minimiser by the Blaschke selection principle, the planar theorem.
- Kawohl and Weber 2011 (author's PDF): history, construction of both Meissner bodies,
  V_M ~ 0.419860 d^3, rotated Reuleaux triangle 0.449461 d^3, Reuleaux tetrahedron
  width factor sqrt 3 - sqrt 2 / 2 ~ 1.025.
- arXiv:0906.3217, 0903.4284, 2304.04035, 2310.17672, 2406.18428, 2405.18501,
  2501.16940, 2606.01754, 2608.26395, 2610.13964 (abstract page and full PDF),
  2610.38257: abstract pages.
- Hyra manuscript: `AI4Science/3d_blaschke_lebesgue/paper.tex` in
  Tencent-Hunyuan/Hyra-results, commit 984791e of 17 August 2026.
- lowrank/3d-blaschke-lebesgue: `README.md`, `lean/README.md`, `lean/Challenge.lean`
  at commit b928038; workflow runs read with `gh api repos/.../actions/runs`.
  Run 43975908193 "Complete unconditional Lean theorem": completed, success, commit
  cdbd1d1, 16 November 2026. Run 46319411556 of the same workflow: completed, success,
  commit b928038, 29 November 2026. The Lean build itself was not re-run.
- Hexagon 2611.01235v1 (page and PDF): provenance statement says the proof is
  primarily AI-generated and not verified.
- Thalmann and Kuendig, "Which diameter matters?" (PDF in the PTB Open Access
  Repository): two-point diameter measurements do not reveal constant-diameter form
  deviations of centreless ground or lapped pin gauges.

One search result pointed to "arXiv:2611.01235" for the local-minimality note. That
arXiv number belongs to an unrelated astrophysics paper; the note is on
hexagonmath.org under its own number 2611.01235v1. The proposal cites the Hexagon page.

I could not open the landing page of the PTB repository for source 15, so its
publication year is not given.

Not opened, and therefore mentioned only through the sources that report them:
Bonnesen and Fenchel 1934; Meissner 1911; Meissner and Schilling 1912; Blaschke 1915;
Lebesgue 1914; Campi, Colesanti and Gronchi 1996; Bayen, Lachand-Robert and Oudet 2007;
Montejano and Roldan-Pensado 2017.

## 6. Numbers

`python constants.py` (mpmath 1.3.0, 40 digits) gives:

    V_M                          0.419860045965080223342130000968
    Chakerian                    0.36491612259500035
    Nishioka, 4 pi / 33          0.380799109526035544
    Hyra analytic                0.404120778796972941
    Hyra certified               0.411040473721188777
    Jiang, 1651/4000             0.41275
    lowrank, 259/625             0.4144
    gap V_M - 259/625            0.00546005  (1.30 % of V_M)
    1 - V_M / (pi/6)             19.8126 %
    1 - (259/625) / (pi/6)       20.8554 %
    1 - (4 pi/33) / (pi/6)       27.2727 %
    1 - A_Reuleaux / A_disc      10.2658 %

These agree with the values printed in the sources to all digits given there.

`python meissner_check.py` (numpy 2.5.4, Python 3.13.11, about 140 s) gives:

    Reuleaux tetrahedron   volume 0.422157570 / 0.422157679 (reference 0.422157733)
                           widths 1.000000000 to 1.024890691
    Meissner, kept edges share a vertex
                           volume 0.419859983 / 0.419860022 (reference 0.419860046)
                           widths 0.999999990 to 1.000000000
    Meissner, kept edges form a triangle
                           volume 0.419859983 / 0.419860022 (reference 0.419860046)
                           widths 0.999999990 to 1.000000000

Volumes are for the grids 300 x 600 and 600 x 1200; widths are for 300 random directions.

## 7. What went wrong on the way

- The first width test used only the points of the radial grid and reported widths
  down to 0.9993 for the Meissner bodies. The grid misses vertices and sharp edges by
  about one step, which biases the support function at first order. Adding the exact
  vertices and kept-edge points reduced the deficit to 2.7e-5, still above the
  tolerance. The final version refines each support value by a pattern search on the
  sphere of directions and reaches 1e-8.
- An earlier draft of the script text said that the quadrature converges at second
  order. The measured errors (6.3e-8 and 2.4e-8 on grids 300 x 600 and 600 x 1200) do
  not show a clean factor of four, so that sentence was removed.

## 8. Not done

- No attempt was made to improve any bound or to verify the proofs in sources 9, 10,
  11 and 14.
- No Lean code was compiled.
