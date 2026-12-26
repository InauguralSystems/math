# Signed counts through a straight progression

Status: Proof draft

~~~sh
python3 stepgap.py examples/fourgood.json --details
python3 stepgap.py examples/stepgap.json --details
python3 -m unittest test_stepgap
~~~

The input is a positive simple polygon and a list of rational clock gaps
in edge units. We compare the [L201](notes/stepgap.md) signed reading
with two independent square counts. These polygons have squares.

## What the signs measure

At fixed gap use increasing first clock and decreasing $\delta$ in
L201 (1), and negate the local degree. The root parameter is
$X=u/(1+u)$ where $u=\tan((\pi/2-\delta)/2)$. Clearing $1-2X(1-X)$
gives the two multipliers with opposite real parts of magnitude
$2X(1-X)$ and common imaginary part $2X-1$.

For each of the four successive clock arcs, close by its straight return
and test winding about each of the other two points. For $\delta>0$
all eight readings are zero. For $\delta<0$ the arc $S$ to $Q$ must
read $+1$ at both $V,R$, with zero elsewhere. Indeed its lifted turns
there are $\pi-3\delta/2$, exceeding $\pi$ on this side of zero.
At zero itself close $Q$ back to $S$ through the midpoint of $VR$ minus
$i(R-V)$ to give exactly the return turn $-\pi$ at both poles.

The comparison is the signed square count at the positive end minus
the one at the reversed end, using only the appropriate labels and
spans below the cut. This follows by the boundary sum in L175 §5 with
both square faces present and oppositely oriented. At sufficiently
short spans the polygon is locally a graph, excluding all selected hits
by L201 §4. For the reverse square determinant, reflecting every
edge converts the equations to those of a positive square and reverses
both signed-distance tests, preserving the determinant sign.

## Straight components

A solver that discards three collinear vertices on one edge misses
contributions. First solve the straight equations $S=2V-R,Q=2R-V$
on every affine piece of the base clocks. Intersect the linear edge
incidences, segment bounds and clock inequalities as closed intervals.
The targets are distinct. At an isolated open-edge hit use the two
inward derivatives along the clock and rotation. Both rotational
velocities are $i(R-V)$ at the straight shape.

Write $h$ for the period minus the gap. If $3h<1$, each edge $j$
has a whole interval $[j+2h,j+1-h]$ of first clocks with the four
points on that edge in order $Q,R,V,S$. The labels agree throughout
by continuity from the interior of the interval. The complement of
the short edge segment from $Q$ to $S$ turns by $\pi$ at $V,R$
when followed from $S$ back to $Q$ along the positive polygon.

Its negative degree is
$$
  \mathbf1_{\text{right end reflex}}-\mathbf1_{\text{left end convex}}.
$$
To see this take coordinates along the edge with interior above.
With $V,R$ still on the edge the targets have a common height $y$
strictly decreasing in the rotation parameter near the flat position.
Perturb the signed-distance outputs to $(\epsilon,0)$ for small
$\epsilon>0$. No middle solution remains since both outputs there equal
$y$. Near the left end $S$ is over the open edge, so $y=\epsilon$.
The point $Q$ must meet the preceding edge at positive height, possible
exactly at a convex left turn. Its inward derivative along the clock
is then positive, giving negative degree after the overall minus.
Near the right end $Q$ is on the open edge, so $y=0$.
The point $S$ must pass beyond the end into the interior, possible
exactly at a reflex right turn. Its signed distance increases linearly
there by the local wedge geometry, giving the opposite contribution.
These neighborhoods isolate the component since a neighboring
noncollinear edge meets the edge line only at the vertex.

## Controls

At gap $57/10$ on the [six-edge input](examples/fourgood.json),
twelve circular hits sum to $+4$. Six intervals sum to $-2$ and an
isolated straight progression contributes $-1$, giving the predicted
$+1$. The [notched input](examples/stepgap.json) at gap $17/2$ has
positive and reversed square counts both $-1$ and six circular hits
summing to zero.

Unsupported coincidences such as other flat intervals, a zero-width
interval at a vertex, dependent target equations and multiple selected
roots stop the computation. No result on a single polygon establishes
an assertion about square-free curves.
