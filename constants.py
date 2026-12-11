"""Constants of the three-dimensional Blaschke-Lebesgue problem (width w = 1).

Prints the published bounds on

    m3 = inf { Vol(K) : K in R^3 is a convex body of constant width 1 }

with 30 significant digits, checks their ordering in exact or high-precision
arithmetic, and derives the metrology numbers quoted in the proposal.

Requires: Python 3 and mpmath.  Run:  python constants.py
"""

from fractions import Fraction

from mpmath import acos, mp, mpf, pi, sqrt

mp.dps = 40


def as_mpf(fraction):
    return mpf(fraction.numerator) / mpf(fraction.denominator)


# Conjectured minimum: common volume of the two Meissner tetrahedra.
MEISSNER_VOLUME = pi * (mpf(2) / 3 - sqrt(3) / 4 * acos(mpf(1) / 3))

# The same value in the form printed by Jiang (arXiv:2610.13964, eq. 1.1).
MEISSNER_VOLUME_ALTERNATIVE = pi / 12 * (8 - 3 * sqrt(3) * acos(mpf(1) / 3))

# Lower bounds, in order of publication.  Rational multiples of pi are kept exact.
HYRA_CERTIFIED_FACTOR = Fraction(130838246407123, 10**15)
HYRA_ANALYTIC_FACTOR = Fraction(533032, 4143735)
JIANG_BOUND = Fraction(1651, 4000)
LEAN_BOUND = Fraction(259, 625)

LOWER_BOUNDS = [
    ("Chakerian 1966, (pi/3)(3 sqrt(6) - 7)", pi / 3 * (3 * sqrt(6) - 7)),
    ("Nishioka 2026, 4 pi / 33", 4 * pi / 33),
    ("Hyra 2026 analytic, (533032/4143735) pi", as_mpf(HYRA_ANALYTIC_FACTOR) * pi),
    ("Hyra 2026 certified, (130838246407123/10^15) pi", as_mpf(HYRA_CERTIFIED_FACTOR) * pi),
    ("Jiang 2026, 1651/4000", as_mpf(JIANG_BOUND)),
    ("lowrank 2026 (Lean 4), 259/625", as_mpf(LEAN_BOUND)),
]

BALL_VOLUME = pi / 6
ROTATED_REULEAUX_VOLUME = pi * (mpf(2) / 3 - pi / 6)
REULEAUX_TETRAHEDRON_VOLUME = mpf(8) / 3 * pi - mpf(27) / 4 * acos(mpf(1) / 3) + sqrt(2) / 4

# Two-dimensional case (Blaschke-Lebesgue theorem), for comparison.
DISK_AREA = pi / 4
REULEAUX_TRIANGLE_AREA = (pi - sqrt(3)) / 2


def show(label, value, digits=30):
    print(f"{label:<52s} {mp.nstr(value, digits)}")


def main():
    print("Three-dimensional Blaschke-Lebesgue problem, width w = 1")
    print("=" * 86)

    show("Ball of diameter 1, pi/6", BALL_VOLUME)
    show("Rotated Reuleaux triangle, pi(2/3 - pi/6)", ROTATED_REULEAUX_VOLUME)
    show("Reuleaux tetrahedron (not of constant width)", REULEAUX_TETRAHEDRON_VOLUME)
    show("Meissner tetrahedra V_M (conjectured minimum)", MEISSNER_VOLUME)
    agreement = abs(MEISSNER_VOLUME - MEISSNER_VOLUME_ALTERNATIVE)
    print(f"{'  two printed forms of V_M differ by':<52s} {mp.nstr(agreement, 3)}")

    print("\nLower bounds on m3 (each line: bound, share of V_M, remaining gap V_M - bound)")
    previous = mpf(0)
    for label, value in LOWER_BOUNDS:
        if not previous < value < MEISSNER_VOLUME:
            raise SystemExit(f"ordering violated at: {label}")
        share = value / MEISSNER_VOLUME * 100
        gap = MEISSNER_VOLUME - value
        print(f"  {label:<50s} {mp.nstr(value, 18):<22s} {mp.nstr(share, 6):>8s} %   {mp.nstr(gap, 6)}")
        previous = value

    best = as_mpf(LEAN_BOUND)
    print("\nBracket as of 11 December 2026")
    print(f"  {mp.nstr(best, 6)} < m3 <= {mp.nstr(MEISSNER_VOLUME, 15)}")
    print(f"  width of the bracket: {mp.nstr(MEISSNER_VOLUME - best, 6)}"
          f" ({mp.nstr((MEISSNER_VOLUME - best) / MEISSNER_VOLUME * 100, 4)} % of V_M)")

    # The two rational bounds are compared exactly; every comparison with V_M
    # was made at 40 significant digits in the loop above.
    if not JIANG_BOUND < LEAN_BOUND:
        raise SystemExit("expected 1651/4000 < 259/625")

    print("\nBlaschke's identity for constant width 1:  2 V = S - 2 pi / 3")
    show("  surface area of the Meissner tetrahedra", 2 * MEISSNER_VOLUME + 2 * pi / 3)
    show("  closed form pi (2 - (sqrt(3)/2) arccos(1/3))", pi * (2 - sqrt(3) / 2 * acos(mpf(1) / 3)))

    print("\nMetrology reading: material that a part of constant two-point size 1 can lack")
    print("  (relative to the round part of the same size)")
    planar = (1 - REULEAUX_TRIANGLE_AREA / DISK_AREA) * 100
    print(f"  plane (theorem):   1 - A_Reuleaux / A_disk      = {mp.nstr(planar, 6)} %")
    conjectured = (1 - MEISSNER_VOLUME / BALL_VOLUME) * 100
    print(f"  space (conjecture): 1 - V_M / V_ball             = {mp.nstr(conjectured, 6)} %")
    for label, value in LOWER_BOUNDS:
        ceiling = (1 - value / BALL_VOLUME) * 100
        print(f"  space (proved ceiling from {label.split(',')[0]:<28s}) <= {mp.nstr(ceiling, 6)} %")


if __name__ == "__main__":
    main()
