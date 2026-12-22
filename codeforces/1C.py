"""
C. Ancient Berland Circus
time limit per test - 2 seconds
memory limit per test - 64 megabytes

Nowadays all circuses in Berland have a round arena with diameter 13 meters, but in the past things were different.

In Ancient Berland arenas in circuses were shaped as a regular (equiangular) polygon, the size and the number of
angles could vary from one circus to another. In each corner of the arena there was a special pillar,
and the rope strung between the pillars marked the arena edges.

Recently the scientists from Berland have discovered the remains of the ancient circus arena.
They found only three pillars, the others were destroyed by the time.

You are given the coordinates of these three pillars. Find out what is the smallest area that the arena could have.

Input ->
The input file consists of three lines, each of them contains a pair of numbers –– coordinates of the pillar.
Any coordinate doesn't exceed 1000 by absolute value, and is given with at most six digits after decimal point.

Output ->
Output the smallest possible area of the ancient arena. This number should be accurate to at least 6 digits after
the decimal point. It's guaranteed that the number of angles in the optimal polygon is not larger than 100.

Examples ->
Input ->
0.000000 0.000000
1.000000 1.000000
0.000000 1.000000
Output ->
1.00000000

"""
import math
import sys


def angle_via_dot(p1, vertex, p2):
    ux, uy = p1[0] - vertex[0], p1[1] - vertex[1]
    vx, vy = p2[0] - vertex[0], p2[1] - vertex[1]

    dot = ux * vx + uy * vy
    mag = math.hypot(ux, uy) * math.hypot(vx, vy)
    if mag == 0.0:
        return 0.0

    cos_theta = max(-1.0, min(1.0, dot / mag))
    return math.acos(cos_theta)


def is_integer_multiple(angle, unit, eps=1e-4):
    ratio = angle / unit
    return ratio >= 0.5 and abs(ratio - round(ratio)) < eps


def solve_polygon_from_points(a, b, c, max_n=100):
    angles = {
        "A": angle_via_dot(b, a, c),
        "B": angle_via_dot(a, b, c),
        "C": angle_via_dot(a, c, b),
    }

    side_ab = math.hypot(b[0] - a[0], b[1] - a[1])
    side_bc = math.hypot(c[0] - b[0], c[1] - b[1])
    side_ca = math.hypot(a[0] - c[0], a[1] - c[1])

    twice_tri_area = abs(
        (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    )
    if twice_tri_area < 1e-12:
        raise ValueError("The three points are collinear and do not form a polygon.")

    radius = (side_ab * side_bc * side_ca) / (2.0 * twice_tri_area)

    min_area = None
    for n in range(3, max_n + 1):
        unit_angle = math.pi / n
        if all(is_integer_multiple(ang, unit_angle) for ang in angles.values()):
            min_area = 0.5 * n * (radius ** 2) * math.sin(2.0 * math.pi / n)
            break

    return min_area


if __name__ == "__main__":
    tokens = sys.stdin.read().split()
    coords = list(map(float, tokens[:6]))
    pts = [(coords[0], coords[1]), (coords[2], coords[3]), (coords[4], coords[5])]

    area = solve_polygon_from_points(pts[0],pts[1],pts[2])
    print(f"{area:.6f}")
