# Area and first moments on ordered graph pairs

Status: Proof draft

Run `python3 cuspmeasure.py examples/cuspmeasure.json --details` from the lab. Supply a list `cases`, each with the same rational `banks` rows as [the ray checker](CUSPRAY.md). The lower graph must be 1-Lipschitz. Each cap is the entire strip between the two graphs over the given interval.

For [L188](notes/cuspmeasure.md) the checker extends the lower graph constantly and works on $x>X$. With $D=\max b-\min f$, both $x-X$ and $|f(x)-f(X)|$ are at most $D$ whenever either output is in the cap. Padding the interval by $2D$ at both ends therefore suffices. The omitted half-plane maps below the lower graph. The diagonal has area zero.

Each pair of affine pieces gives a rectangle or triangle of parameters. Clip it separately by the two inverse images of each cap trapezoid and by their intersections. Integrate constants and linear functions over the resulting convex polygons by triangle areas and vertex averages. The checker compares both weighted areas and both horizontal first moments against direct integration on the cap. It also integrates $x-X$ over the first preimage. When the density is nonnegative this last integral must be positive and the intersection must have strictly less mass than the cap.

The first case allows a slope drop from $2/3$ to $-1$. In the second, the ordered slopes $-1/3,1/2$ give density zero exactly. The last has ordered slopes $-1,1$ and density $-2$. Both signed areas are 36 there, although the negative parts have masses 24 and 12. This last comparison checks the cancellation that prevents a positive measure argument. The code checks affine examples and makes no inference about square exclusion on a limiting curve.
