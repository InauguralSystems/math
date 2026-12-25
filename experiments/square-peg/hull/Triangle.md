# L13 controls · When the two observer tests disagree

[Review and proof draft](Review.md) · [Rational checks](review_checks.py) · [Nonuniqueness example](Notch.md)

## A triangle separates the two sufficient conditions

Take the triangle $x\ge0,\ y\ge0,\ 4x+3y\le24$ and $O=(2,4)$. For an interior point the distance to its boundary is the least of $x,y,(24-4x-3y)/5$, by the three half-plane constraints.

![An eligible chord through O has unequal depths. A tilted inscribed square contains O.](triangle.png)

In the left diagram take $P=(30,48)/11$ and $Q=(0,3)$. They straddle $O$. Completing on the left gives $R=(45,18)/11$ and $S=(15,3)/11$, with depths $6/11$ and $3/11$. This is an eligible chord, so the original missed-point test cannot certify $O$.

**Every eligible chord through this observer has $d_R>d_S$.** Here is the full direction check. Denote the vertical, horizontal and slant edges by $X,Y,H$. The two contacts cannot lie on the same edge since $O$ is interior. The cases below allow edge endpoints.

- **$X,Y$.** The only possible direction goes from $(0,p)$ to $(q,0)$, translating by $(p,q)$. The reverse moves outside both edges. Here $p>4$ because the segment straddles $O$. The translate of the first point has slant reading $4p+3(p+q)>24$.
- **$Y,H$.** From $(p,0)$ to $(q,r)$ on $H$ the shift is $(-r,q-p)$. To enter the triangle one needs $q>p$, hence $p<2$ and $r>4$. The first translated point has negative abscissa. In the reverse direction the shift must have positive vertical component to move off $Y$, and its horizontal component is $r>0$. This takes the slant contact outside.
- **$X,H$.** Starting on $X$ would require a positive horizontal shift, and the vertical shift is positive too. That takes the slant contact outside. Thus $P=(q,p+tq)$ lies on $H$ and $Q=(0,p)$ on $X$. The line has slope $t$. The shift is $(tq,-q)$, so $t>0$. The line through $O$ and the slant equation give

$$
p=4-2t,\qquad q=\frac{12+6t}{4+3t}.
$$

The ordinate of $S$ is $p-q>0$, so $(4+3t)(p-q)=2(2-3t)(1+t)>0$ implies $t<2/3$. Consequently $d_S\le p-q$. Both rectangular coordinates of $R=(q(1+t),p-q+tq)$ exceed $p-q$ since $q>2$ and $p<4$. The remaining distance also exceeds it,

$$
\frac{q(3-4t)}5-(p-q)=
\frac{2(2-t)(4-3t)}{5(4+3t)}>0.
$$

This exhausts the cases. The equal-depth test applies where the original test did not. Independently, the right diagram shows the exact inscribed square with vertices

$$
(72,0)/37,\quad (168,72)/37,\quad(96,168)/37,\quad(0,96)/37.
$$

Its side is $120/37$. From its last vertex, the projections of $O$ onto the two inward side directions are $14/185$ and $452/185$, strictly between zero and $600/185$. The observer is close to an edge but strictly inside. The [script](review_checks.py) checks both squares identified by the independent diagonal enumerator. The direction argument above establishes exclusion over a continuum of slopes. The script checks its cleared polynomial identities exactly.

## A balanced chord does not rule out coverage

On the unit circle use $O=(0,4/5)$. The diamond with vertices on the coordinate axes contains $O$ strictly. Meanwhile the chord from $(3/5,4/5)$ to $(-3/5,4/5)$ completes at $(\pm3/5,-2/5)$. Both points have squared radius $13/25$, so the depths are equal and positive. The condition in the draft is sufficient. It is not necessary.

## Moving across an actual square edge

Use the triangle with vertices $(0,0),(25,0),(10,15)$ and the three observers

$$
O_i=(175/22,225/22)+i(75,-75)/11000,\qquad i=-1,0,1.
$$

| Position | Inside bit | Open square covers | Marked triple contacts | Edge bit |
|---|---:|---:|---:|---:|
| $-1$ | 1 | 1 | 2 | 0 |
| $0$ | 1 | One side contact | Boundary case | Excluded |
| $+1$ | 1 | 2 | 1 | 1 |

The two parities change together. At the middle point the closed-square conclusion is already true. The triple solver flags a boundary contact and the script checks it by a separate containment calculation. In general, a solver rejection alone is inconclusive. For instance an unmarked vertex contact can trigger its conservative endpoint guard before the fourth point is classified.

## Continuous families

On the boundary of $[-1,1]^2$ with observer at the origin, the quarter turns of $(1,t)$ form a covering square for every $-1<t<1$. The finite enumerator must flag a continuum. An ordinary point count here would be meaningless. The reader returns $W_{\rm edge}=0$ on this fixture. The general degree argument, if accepted, concerns the whole family.

## Clearance in the seven-sided example

For the [seven-sided polygon](../envelope/Envelope_Notes.md) and $B=(1,24/25)$, orthogonal projection clamped to each closed edge gives

$$
d_B^2=436941641/841000000>(18/25+3/4000)^2.
$$

A tube of maximum-coordinate radius $1/2000$ reduces the Euclidean distance bound by at most $\sqrt2/2000<3/4000$. Thus $d_B>18/25$ for every curve in the tube. If the curve is Jordan and encloses $B$, the existing [chord exclusion](../envelope/README.md) applies there. With the L13 draft this would give a square containing $B$ with side greater than $18\sqrt2/25$, improving the earlier $0.69\sqrt2$ estimate. The distance calculation itself is independent of L13.

## Replay and limitations

Run `python3 review_checks.py` in this directory. It needs only Python 3.10+ with assertions. To regenerate the diagram run `python3 triangle_figure.py` with Matplotlib. The picture uses rounded display coordinates. All numerical assertions use integer or rational arithmetic. The triangle was identified by exploratory direction sampling, then checked analytically. These targeted examples were chosen during review and are separate from the original 500 comparisons.
