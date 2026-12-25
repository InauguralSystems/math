# Exact triangle controls

Run `python3 triangle_controls.py` to reproduce the 320 rows in `triangle_controls.csv`. Only standard Python libraries are required. Every calculation of a maximum uses rational arithmetic. The decimal column is for display. The two squares need not maximize the gap and the diagonal simultaneously.

Write H for the larger of the two shorter circular distances in traversal time between opposite vertices, measured in laps. Hmax is the maximum over all inscribed squares.

## Complete enumeration

Each triangle below has exactly two inscribed squares. A triangle side contains at least two corners by pigeonhole. They must be adjacent, since a line through opposite corners would place the other two in opposite half-planes, whereas the triangle lies in one closed half-plane. A square with one side on a given base must place both opposite vertices on the unique parallel chord at the correct height. If the base length is b and its altitude is h, that chord has length b(1−s/h) at height s. Equality with s gives s/h = b²/(b²+bh). Project the two ends orthogonally onto the base and check containment. Testing all three sides and removing duplicate squares therefore exhausts the possibilities. The script does this geometrically before comparing with the formulas below.

## Fixed right triangle and varying clock

Use the boundary of the triangle (0,0), (1,0), (0,1), starting at (0,0). Give the horizontal subsegment from x = 1/8 to 1/4 a traversal time of 1−δ. Give each of the four remaining straight segments δ/4. Move at constant speed within each segment. All clocks with 0 < δ ≤ 1/8 are injective on the parameter circle.

The square with a vertex at the origin has side 1/2. Its corner times are 0, 1−2δ/3, 1−3δ/8 and 1−δ/8. Hence H = 13δ/24. The other square has corners at (1/3,0), (2/3,1/3), (1/3,2/3), (0,1/3). Its times are 1−13δ/18, 1−5δ/12, 1−δ/3 and 1−δ/12. Hence H = 7δ/18. Consequently

    Hmax = 13δ/24,   Dmax² = 1/2.

For n = 1, …, 64 take δₙ = f + 2^(−n−3). The formulas hold for every n ≥ 1.

- For a fixed positive floor f ≤ 1/16, each segment's duration stays bounded away from zero. Matching the corresponding time knots by piecewise linear maps yields uniform convergence to the simple traversal at δ = f. The limiting Hmax equals 13f/24. Across choices of f this can be arbitrarily small, while it is strictly positive on each individual limit.
- For f = 0, Hmax tends to zero. The image stays the same simple triangle, including in Hausdorff distance. However, each fixed time t strictly between zero and one converges to ((1+t)/8,0), whereas t = 0 stays at (0,0). The discontinuous pointwise limit precludes uniform convergence. This is a counterexample when simplicity is imposed only on the image and the clock may degenerate.

At n = 64 the smallest positive floor tested, 2^−32, gives Hmax about 1.261166 × 10^−10. The floor-zero clock gives about 3.670476 × 10^−21. The largest physical square is unchanged in both cases.

## Uniform convergence to a retraced segment

Use A = (0,0), B = (1,0), C = (1,e) in that order. Assign segment durations proportional to 1, e, 1. Here e = 2^(−n−3). Every finite triangle is simple with diameter at least one. On the first edge x = (2+e)t. On the middle edge x = 1. On the final edge x = (2+e)(1−t). Thus the trajectory tends uniformly to (2 min(t,1−t),0), with horizontal error at most e/2 and vertical error at most e. The limiting map is two-to-one in the interior of its segment.

The axis-aligned square has side e/(1+e) and H = e/(1+e). Put W = 1+e+e². The second square has corners

    ((1+e²)/W,0),   (1,e²/W),   ((1+e)/W,e(1+e)/W),   (1/W,e/W).

Substituting the segment times gives opposite-corner gaps e(2+2e+e²)/((2+e)W) and e(2+e+e²)/((2+e)W). Both are below half a lap for 0 < e ≤ 1/4. The larger exceeds the axis-aligned gap by e²/((1+e)(2+e)W). Therefore

    Hmax = e(2+2e+e²) / ((2+e)(1+e+e²)) → 0,
    Dmax² = 2(e/(1+e))² → 0.

The numerical maximum H at n = 64 is about 6.776264 × 10^−21. This example has uniform convergence and nonvanishing diameter. Injectivity fails in the limit.

None of these controls drives Hmax to zero under both uniform convergence and an injective limiting traversal.
