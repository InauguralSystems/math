# A crossing of two rectangle families with different phases

Status: Proof draft

~~~sh
python3 -B anglecross.py examples/anglecross.json
python3 -B -m unittest test_anglecross
~~~

The [angle and diameter argument](notes/angledetour.md) gives
connectedness in the parameter plane. Here a single simple polygon
has a path in that plane which admits **no continuous choice** of
the rectangle vertices, even as unordered sets, and no continuous
choice of the normalized phase gap.

## Worked example

Use the [eight-vertex polygon](examples/anglecross.json) in its
listed counterclockwise order. It encloses area $A=319/32$.
At $J=5/4$ and the acute clockwise angle with
$(\cos\beta,\sin\beta)=(3/5,4/5)$ there are exactly two geometric
rectangles. Their vertex sets are the corners of
$[0,2]\times[0,1]$ and $[5/2,9/2]\times[0,1]$. One labeling of each
has $X$ at the lower left, $Z$ at the upper right, $W$ at the upper
left and $Y$ at the lower right.

| Quantity | Left rectangle | Right rectangle |
|---|---:|---:|
| Edges in order $X,Z,W,Y$, starting at zero | $0,6,7,1$ | $2,4,5,3$ |
| Clock Jacobian determinant | $-287/9$ | $-147/8$ |
| $dJ/d\beta$ | $-15/56$ | $5/8$ |
| $B=f(W)+f(Y)-f(X)-f(Z)$ | $10/3$ | $4$ |
| $g=\operatorname{dist}(B,A\mathbb Z)/A$ | $320/957$ | $128/319$ |

All corners lie strictly inside their edges. The nonzero determinants
give two smooth local families by the implicit function theorem.
Their slope difference is $-25/28$, so their projections cross
transversely at an isolated parameter. There are no other branches
arbitrarily close to this crossing. Otherwise by compactness a
sequence of extra realizations would limit to one of the two
rectangles, contradicting local uniqueness with its edges fixed.

For increasing angle, follow the right rectangle up to the crossing,
then switch to the left rectangle. The projected path is continuous
with a strict local maximum in $J$. In a sufficiently short open
interval on either side the corresponding rectangle is the only
geometric realization. The one-sided limits of the vertex sets
are disjoint, and the one-sided limits of $g$ differ. Thus neither
choice can be made continuous along this path. On **each separate
family** the primitive satisfies $dB=-J\,d\beta$, so the derivative
identity alone does not prevent switching in the projection.

This example concerns the local geometry of rectangle parameters.
It makes no assertion that every connecting path in L229 must switch
families or that a polygon could be a square-free Jordan curve.

## Certificate

Supply a simple counterclockwise rational polygon, positive squared
half-diagonal $J$ and rational cosine and sine of an acute angle.
The JSON keys are shown in the example. The program uses exact
fractions, including for JSON decimals.

For each ordered edge assignment, use four local affine clocks.
Writing $R$ for clockwise rotation through $\beta$, solve the four
real linear equations
$$
              X+Z-W-Y=0,\qquad W-Y-R(X-Z)=0.
$$
Only edge pairs with squared chord range containing $4J$ need be
considered. As in the [diameter checker](DIAMPHASE.md), compute the
squared norm range on the convex hull of the difference vectors.
Repeat this on the image under $X-Z$ of every feasible clock slice,
including singular slices. The image is the convex hull of the
images of its vertices, and the continuous squared norm takes every
intermediate value. Thus the range test here decides exactly whether
the prescribed $J$ occurs in that cell, since the rotation already
enforces equal diagonal lengths.

For a full-rank interior hit, differentiate the same system in
radians. The right hand side for the clock velocities is
$(0,-i(W-Y))$ in complex pairs. With dots denoting derivatives,
$$
 \dot J=\tfrac12(X-Z)\cdot(\dot X-\dot Z).
$$
Accumulate the primitive $f$ of $(x\,dy-y\,dx)/2$ from the initial
vertex, affinely along each edge. The checker also differentiates
$B$ from the clock velocities and verifies $\dot B=-J$.
This sign follows because the common midpoint terms cancel and
the second half-diagonal has angle $\arg(X-Z)-\beta$.

The output identifies simultaneous reversal $(Z,X,Y,W)$ by keeping
the lexicographically lesser of $X,Z$ first. These are the only
two labelings of a given rectangle at this acute clockwise angle.
The crossings list requires different slopes, different $g$ and
disjoint vertex sets. The isolated crossing flag additionally
requires exactly two regular branches and no singular or endpoint
cell at the specified parameter. A false flag leaves other kinds
of crossings open.
