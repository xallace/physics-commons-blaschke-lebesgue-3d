"""Numerical check of the two Meissner tetrahedra (width 1).

The script builds both bodies from their definition, without using any volume
formula, and checks two published facts numerically:

  1. each body has constant width 1;
  2. each body has volume V_M = pi (2/3 - (sqrt(3)/4) arccos(1/3)) = 0.4198600459...

Construction (Meissner and Schilling 1912; see Kawohl and Weber 2011):
start from a regular tetrahedron with unit edges, intersect the four unit balls
centred at its vertices (the Reuleaux tetrahedron), keep one circular edge from
each of the three pairs of opposite edges, and intersect further with the unit
balls centred at all points of the three kept edges.

  kept edges meeting at one vertex  ->  the three rounded edges bound a face
  kept edges forming a triangle     ->  the three rounded edges meet at a vertex

This is a floating-point sanity check, not a proof.  The radial function is
only piecewise smooth, so the quadrature converges slowly; the script reports
two resolutions so the size of the error can be seen.  Widths are measured as
h(n) + h(-n), with the support function h refined by a pattern search.

Requires: Python 3 and numpy.  Run:  python meissner_check.py
"""

import math

import numpy as np

WIDTH = 1.0
MEISSNER_VOLUME = math.pi * (2.0 / 3.0 - math.sqrt(3.0) / 4.0 * math.acos(1.0 / 3.0))
REULEAUX_TETRAHEDRON_VOLUME = (
    8.0 / 3.0 * math.pi - 27.0 / 4.0 * math.acos(1.0 / 3.0) + math.sqrt(2.0) / 4.0
)

# Regular tetrahedron with unit edges and centroid at the origin.
VERTICES = np.array(
    [
        [1.0, 1.0, 1.0],
        [1.0, -1.0, -1.0],
        [-1.0, 1.0, -1.0],
        [-1.0, -1.0, 1.0],
    ]
) / (2.0 * math.sqrt(2.0))

ARC_RADIUS = math.sqrt(3.0) / 2.0
ARC_ANGLE = math.acos(1.0 / 3.0)


def circular_edge(first, second):
    """Edge of the Reuleaux tetrahedron joining VERTICES[first] and VERTICES[second].

    It lies on the two unit spheres centred at the other two vertices, hence on a
    circle of radius sqrt(3)/2 about their midpoint.  Returns (centre, a, b) with
    the edge parametrised as centre + ARC_RADIUS (cos t a + sin t b), 0 <= t <= ARC_ANGLE.
    """
    others = [index for index in range(4) if index not in (first, second)]
    centre = 0.5 * (VERTICES[others[0]] + VERTICES[others[1]])
    axis_a = (VERTICES[first] - centre) / ARC_RADIUS
    toward_second = (VERTICES[second] - centre) / ARC_RADIUS
    axis_b = toward_second - math.cos(ARC_ANGLE) * axis_a
    axis_b /= np.linalg.norm(axis_b)
    return centre, axis_a, axis_b


def inside(points, kept_edges, tolerance=0.0):
    """Membership test for the intersection of unit balls that defines the body."""
    limit = WIDTH * WIDTH + tolerance
    result = np.ones(len(points), dtype=bool)
    for vertex in VERTICES:
        offset = points - vertex
        result &= np.einsum("ij,ij->i", offset, offset) <= limit
    for centre, axis_a, axis_b in kept_edges:
        offset = points - centre
        along_a = offset @ axis_a
        along_b = offset @ axis_b
        # Farthest point of the full circle lies opposite the projection of the point.
        farthest_angle = np.arctan2(-along_b, -along_a)
        on_edge = (farthest_angle >= 0.0) & (farthest_angle <= ARC_ANGLE)
        farthest_squared = (
            np.einsum("ij,ij->i", offset, offset)
            + ARC_RADIUS * ARC_RADIUS
            + 2.0 * ARC_RADIUS * np.hypot(along_a, along_b)
        )
        # Off the edge the farthest edge point is an end vertex, already tested above.
        result &= ~on_edge | (farthest_squared <= limit)
    return result


def radial_function(directions, kept_edges, iterations=46):
    """Distance from the origin to the boundary along each unit direction (bisection)."""
    lower = np.zeros(len(directions))
    upper = np.full(len(directions), WIDTH)
    for _ in range(iterations):
        middle = 0.5 * (lower + upper)
        is_inside = inside(directions * middle[:, None], kept_edges)
        lower = np.where(is_inside, middle, lower)
        upper = np.where(is_inside, upper, middle)
    return 0.5 * (lower + upper)


def boundary_and_volume(kept_edges, polar_nodes, azimuth_nodes):
    """Gauss-Legendre in cos(theta) times the periodic midpoint rule in phi."""
    cosines, weights = np.polynomial.legendre.leggauss(polar_nodes)
    azimuths = (np.arange(azimuth_nodes) + 0.5) * (2.0 * math.pi / azimuth_nodes)
    cos_phi = np.cos(azimuths)
    sin_phi = np.sin(azimuths)
    volume = 0.0
    boundary_rows = []
    for cosine, weight in zip(cosines, weights):
        sine = math.sqrt(max(0.0, 1.0 - cosine * cosine))
        directions = np.column_stack(
            [sine * cos_phi, sine * sin_phi, np.full(azimuth_nodes, cosine)]
        )
        radii = radial_function(directions, kept_edges)
        volume += weight * (2.0 * math.pi / azimuth_nodes) * np.sum(radii**3) / 3.0
        boundary_rows.append(directions * radii[:, None])
    return np.vstack(boundary_rows), volume


def sharp_features(sharp_edges, samples_per_edge=4000):
    """Exactly known boundary points: the four vertices and points of the sharp edges.

    A radial grid misses vertices and sharp edges by about one grid step, which
    would bias the support function at first order; adding them removes the bias.
    """
    angles = np.linspace(0.0, ARC_ANGLE, samples_per_edge)
    rows = [VERTICES]
    for centre, axis_a, axis_b in sharp_edges:
        rows.append(
            centre
            + ARC_RADIUS * (np.outer(np.cos(angles), axis_a) + np.outer(np.sin(angles), axis_b))
        )
    return np.vstack(rows)


def tangent_basis(directions):
    """Two unit vectors spanning the tangent plane of the sphere at each direction."""
    helper = np.where(
        (np.abs(directions[:, 2]) < 0.9)[:, None],
        np.array([0.0, 0.0, 1.0]),
        np.array([1.0, 0.0, 0.0]),
    )
    first = np.cross(directions, helper)
    first /= np.linalg.norm(first, axis=1)[:, None]
    second = np.cross(directions, first)
    return first, second


def support_values(normals, boundary_points, feature_points, kept_edges, grid_step):
    """Support function h(n) = max of <n, y> over the body, for each unit normal n.

    The radial grid gives a starting point; a shrinking pattern search on the
    sphere of directions then refines it (the height <n, y> has a connected set
    of maximisers on a convex body).  Vertices and sharp edges are compared exactly.
    """
    best_index = np.argmax(boundary_points @ normals.T, axis=0)
    best_points = boundary_points[best_index]
    centre_directions = best_points / np.linalg.norm(best_points, axis=1)[:, None]
    best_heights = np.einsum("ij,ij->i", best_points, normals)

    offsets = np.linspace(-1.0, 1.0, 9)
    grid_s, grid_t = np.meshgrid(offsets, offsets)
    grid_s = grid_s.ravel()
    grid_t = grid_t.ravel()
    half_width = 2.0 * grid_step
    for _ in range(12):
        first, second = tangent_basis(centre_directions)
        candidates = (
            centre_directions[:, None, :]
            + half_width * grid_s[None, :, None] * first[:, None, :]
            + half_width * grid_t[None, :, None] * second[:, None, :]
        )
        candidates /= np.linalg.norm(candidates, axis=2)[:, :, None]
        flat = candidates.reshape(-1, 3)
        radii = radial_function(flat, kept_edges).reshape(len(normals), -1)
        heights = radii * np.einsum("ijk,ik->ij", candidates, normals)
        winner = np.argmax(heights, axis=1)
        rows = np.arange(len(normals))
        improved = heights[rows, winner] > best_heights
        best_heights = np.where(improved, heights[rows, winner], best_heights)
        centre_directions = np.where(
            improved[:, None], candidates[rows, winner], centre_directions
        )
        half_width *= 0.35

    feature_heights = (feature_points @ normals.T).max(axis=0)
    return np.maximum(best_heights, feature_heights)


def width_range(boundary_points, feature_points, kept_edges, grid_step, sample_count=300,
                seed=20261211):
    """Smallest and largest width h(n) + h(-n) over random unit directions n."""
    generator = np.random.default_rng(seed)
    normals = generator.normal(size=(sample_count, 3))
    normals /= np.linalg.norm(normals, axis=1)[:, None]
    widths = support_values(
        normals, boundary_points, feature_points, kept_edges, grid_step
    ) + support_values(-normals, boundary_points, feature_points, kept_edges, grid_step)
    return float(widths.min()), float(widths.max())


def main():
    all_edges = [
        circular_edge(first, second) for first in range(4) for second in range(first + 1, 4)
    ]
    bodies = {
        "Reuleaux tetrahedron (no kept-edge balls)": [],
        "Meissner body, kept edges share vertex 0": [
            circular_edge(0, 1),
            circular_edge(0, 2),
            circular_edge(0, 3),
        ],
        "Meissner body, kept edges form triangle 1-2-3": [
            circular_edge(1, 2),
            circular_edge(1, 3),
            circular_edge(2, 3),
        ],
    }
    references = {
        "Reuleaux tetrahedron (no kept-edge balls)": REULEAUX_TETRAHEDRON_VOLUME,
        "Meissner body, kept edges share vertex 0": MEISSNER_VOLUME,
        "Meissner body, kept edges form triangle 1-2-3": MEISSNER_VOLUME,
    }
    resolutions = [(300, 600), (600, 1200)]

    print("Reference volumes")
    print(f"  Reuleaux tetrahedron  {REULEAUX_TETRAHEDRON_VOLUME:.12f}")
    print(f"  Meissner tetrahedra   {MEISSNER_VOLUME:.12f}")
    worst_volume_error = 0.0
    worst_width_error = 0.0
    for name, kept_edges in bodies.items():
        print(f"\n{name}")
        reference = references[name]
        # Every edge of the Reuleaux tetrahedron is sharp; a Meissner body keeps three.
        features = sharp_features(kept_edges if kept_edges else all_edges)
        if not inside(features, kept_edges, tolerance=1.0e-12).all():
            raise SystemExit("FAIL: a vertex or kept-edge point lies outside the body")
        for polar_nodes, azimuth_nodes in resolutions:
            boundary, volume = boundary_and_volume(kept_edges, polar_nodes, azimuth_nodes)
            error = volume - reference
            print(
                f"  grid {polar_nodes:4d} x {azimuth_nodes:4d}:"
                f" volume {volume:.9f} (error {error:+.2e})"
            )
        # Widths are measured once, starting from the finer boundary grid.
        smallest, largest = width_range(
            boundary, features, kept_edges, grid_step=2.0 * math.pi / azimuth_nodes
        )
        print(f"  width in 300 random directions: from {smallest:.9f} to {largest:.9f}")
        worst_volume_error = max(worst_volume_error, abs(error))
        if kept_edges:
            worst_width_error = max(worst_width_error, abs(smallest - WIDTH), abs(largest - WIDTH))

    print(f"\nLargest volume error on the fine grid: {worst_volume_error:.2e}")
    print(f"Largest deviation of a Meissner width from 1 on the fine grid: {worst_width_error:.2e}")
    if worst_volume_error > 1.0e-6 or worst_width_error > 1.0e-6:
        raise SystemExit("FAIL: numerical check outside the expected tolerance")
    print("PASS: both Meissner bodies have constant width 1 and volume V_M to the stated accuracy.")


if __name__ == "__main__":
    main()
