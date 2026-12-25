### What the bit measures

Fix $O$ off a Jordan curve $\Gamma$. Let $f$ be the distance to the curve with negative sign inside and positive sign outside, $b=\mathbf1_{f(O)<0}$ and $d=|f(O)|$. For a square of center $M$ and circumradius $r$ consider the open disk $|O-M|<r$. A square with $|O-M|=r$ already certifies success. Otherwise define $P(O)$ as the mod-2 degree counting geometric squares whose circumdisks contain $O$. Each square is counted once, in any order of contacts around the curve. The literal odd/even count applies to isolated transverse squares. Degree is used for more general zero sets.

Every square whose closed circumdisk contains $O$ has side at least $\sqrt2\,d$. For $z=|O-M|\le r$, a nearest vertex has squared distance at most $r^2+z^2-\sqrt2rz\le r^2$, by choosing its direction within $45^\circ$ of $O-M$.

### How to read the bit without first finding the squares

Translate $O$ to zero. Write $J$ for counterclockwise rotation by $90^\circ$, $e_\theta=(\cos\theta,\sin\theta)$, and take $a,u>0$.

$$
A=a e_\theta,\qquad D=u e_{\theta+3\pi/4},\qquad
B=A+J(A-D),\qquad C=D+J(A-D).
$$

These points are a square on a circle through $O$. The four polar angles advance by $45^\circ$ from $A$ to $D$. The radii in that order are $a,\sqrt2a+u,a+\sqrt2u,u$. Conversely every square with $O$ on its circumcircle and off its vertices has this labeling exactly once. Start with the first vertex counterclockwise after $O$ on that circle and apply the inscribed-angle theorem.

On $S^1\times(0,T)^2$ for sufficiently large $T$, take the mod-2 degree at zero of

$$
(f(A),f(D),f(C))\quad\text{on the open part where } f(B)<0.
$$

Call it $W$. Zeros cannot reach $a=0$ or $u=0$ since $O$ is off the curve. They cannot escape at $T$ beyond the bounding radius. A zero with $f(B)=0$ is the boundary square already handled. Thus the degree is defined without a differentiability assumption. In a regular case, count the three-contact placements for which the missing corner is inside, then retain their parity.

**Proposed identity.** $P(O)=b\oplus W$. A value of one forces an actual square. A zero may mean that many squares cover $O$.

### Proof draft by paired boundary counts

Use placements $(M,r,\alpha)$ with $|M|\le r$, $r$ between positive cutoffs, and $\alpha$ modulo a quarter turn. The four evaluations of $f$ at $M+r e_{\alpha+j\pi/2}$ are cyclically permuted at the angular seam. They define a section of a rank-four real vector bundle. Counting its zeros mod 2 after a small transverse perturbation defines $P$ on the four-dimensional placement domain. The angular quotient avoids counting the same square four times.

Interpolate the defining scalar function to a positive constant for $b=0$, or to $x^2+(y/1.1)^2-1$ for $b=1$. A common strict sign persists near the origin, and all functions are positive outside a fixed large ball. Intermediate zero sets need not be curves. A zero of the placement section has $r$ bounded above by using two opposite corners, and bounded below since the disk covers the origin and all corners lie within $2r$ of it. The triple count has analogous bounds from $A,D$ and the opposite points $A,C$. Thus artificial cutoffs can all be chosen beyond possible zeros, throughout the interpolation.

In a generic interpolation the placement zeros trace a compact one-dimensional manifold. Its boundary consists of the two endpoint counts and crossings of $|M|=r$. The triple zeros with $f(B)\le0$ trace a second compact one-dimensional manifold. Its additional endpoints are exactly the same crossing events, each once by the labeling above. Locally the chart is smooth in both directions away from a vertex at zero. Every compact one-manifold has even boundary cardinality. Adding the two relations mod 2 cancels the common events.

For continuous input, first approximate the scalar homotopy uniformly on the relevant compact region by a smooth one, preserving the sign margins and exclusion of endpoint boundary squares. Perturb by space-time bump functions. At any possible zero the evaluated points are distinct, so independent small bumps at them give independent variations of the three or four scalar evaluations. A finite cover and parametric transversality give simultaneous regularity in the interiors, on the common boundary and at both endpoint slices. Compactness and the boundary margins make the degrees independent of sufficiently small perturbations. In particular nonzero degree forces a zero of the original continuous section. This is a proof draft, without formal verification or a priority claim.

At the positive reference both counts vanish. At the ellipse reference there is no triple since $|C|\ge1+\sqrt2>1.1$. The one square is centered. Indeed, mapping the ellipse linearly to a circle takes an inscribed parallelogram to a centered rectangle. On the ellipse, the two orthogonal radii must be equal, selecting a diagonal direction of $45^\circ$ modulo $90^\circ$. It is transverse since opposite differences independently fix the two center coordinates, the sum fixes scale, and the angular equality has a simple root. Thus $P\oplus W=b$ at the reference and at the original curve.

### Consequences and checks

* For an interior $O$, consider the directions of points at radius at least $(1+\sqrt2)d$. If no two such directions differ by $45^\circ$, a square of side at least $\sqrt2 d$ exists. Indeed a counted triple needs $C$ at that distance and $B$ inside at that distance, hence another boundary point even farther out along the ray through $B$. A boundary square works directly. A single narrow sector of distant excursions is allowed, regardless of length or folding. This is a directional adaptation of the annulus argument.
* For a continuous positive radial graph around an interior $O$, let $r_j$ denote its radius at $\theta+j\pi/4$. Set $F=r_1-\sqrt2r_0-r_3$ and $G=r_2-r_0-\sqrt2r_3$. A common zero constructs a boundary square. Otherwise $W$ is the winding modulo two of $(F,G)$, by eliminating the unique radial hits at $A,D$ and counting $G=0,F>0$. The winding survives uniform radial error $\delta$ if $\min_\theta\max(|F|,|G|)>(2+\sqrt2)\delta$. With folds, the nearest intersections alone can give a false result.
* If a square-free Jordan curve existed, it would need $W=b$ at **every** off-curve observer. Finding a contradiction to that global condition remains open in this approach. At a single observer it can hold even when the square exists.

### Context

Benjamin Matschke's [On the Square Peg Problem and Its Relatives](https://arxiv.org/pdf/1001.0186), Theorem 1.3 and Lemma 2.5, provides the annulus bound and parity argument for separated families. The formulas here for a variable observer and the two-arc degree test are proposed deductions. For the background on mod-2 degree, see John Milnor, [Topology from the Differentiable Viewpoint](https://web.math.ucsb.edu/~bigelow/books/MilnorDiff.pdf). The computations below check finite regular polygon cases only.
