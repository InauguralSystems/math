# L13 review · A square covering a given point

**Status — proof draft after a separate AI-assisted mathematical review.** Reviewed [revision 3dfdcb1](https://github.com/InauguralSystems/math/blob/3dfdcb13cdfa15799223f4721f65687f5ab97084164be498bee1f5d23a09cf62/experiments/square-peg/hull/Filled_Square_Draft.md). This is an argument for scrutiny. No external referee, formalization or priority claim is implied.

**Finding.** The proposed parity identity survives the review. The original homotopy argument compresses two boundary steps. Below is a second proof using one space of configurations. It also gives a stronger sufficient condition.

## The geometric test

Fix a point $O$ inside a Jordan curve $\Gamma$. Take two distinct boundary points $P,Q$ with $O$ strictly between them. They need not be the nearest hits on their rays. Complete the directed side on the left, with $J(x,y)=(-y,x)$,

$$
R=P+J(Q-P),\qquad S=Q+J(Q-P).
$$

The geometric order is $P,Q,S,R$. Write $d_X=\operatorname{dist}(X,\Gamma)$. An eligible chord has both $R,S$ strictly inside. Call it **balanced** here if $d_R=d_S$ too.

> **Sufficient condition.** If there is no balanced eligible chord through $O$, an inscribed square contains $O$ in its closed convex hull. Its side is at least $\sqrt2\,d_O$. More generally, it suffices to exclude any one prescribed value in $(0,1)$ of $d_R/(d_R+d_S)$ among eligible chords.

The original missed-observer hypothesis excludes all eligible chords. It therefore implies this hypothesis. The [triangle example](Triangle.md) separates the two conditions. The circle control there shows that a square can cover the observer even when the new test is inconclusive.

![A directed chord has two interior completions of different depths. A second square with all four vertices on the triangle contains the same observer.](triangle.png)

## Audit of the original proof

1. **Close the two sets before counting endpoints.** Over homotopy time use the closed square-containment condition and the closed triple condition $f_t(S)\le0$. With strict inequalities, those pieces of the zero curves can be noncompact. A vertex at $O$ cannot occur at a zero. A side through $O$ therefore has a unique positive direction for which the other vertices lie to the left. At a common event, transversality of the four evaluations restricted to this side stratum makes the side condition regular on the square zero curve. It also makes $f_t(S)$ regular on the triple zero curve. There is one endpoint on each piece. No sign choice is needed modulo two.
2. **Moving the triple domain.** At an endpoint with no inscribed edge through $O$, write $G=(f(P),f(Q),f(R))$ and $h=f(S)$. On a compact truncation there is a positive minimum $\eta$ of $\max(\lVert G\rVert_\infty,|h|)$. For changes below $\eta/3$ in the four entries, every contributing triple zero lies in the fixed set $h<-\eta/2$ measured with the original $h$. Excision to this set justifies stability of the count. The cutoffs can be chosen with a sign margin as below.
3. **Simultaneous perturbations.** After smoothing the scalar homotopy, small multiples of $1,x,y,x^2,xy,y^2$ with a common cutoff equal to one near all possible contacts suffice. In axes along each square, $1,X,Y,XY$ span arbitrary data at its four distinct corners. This gives surjectivity also for triples and on each relevant stratum. Parametric transversality applies simultaneously to the finite list of restrictions. This step is unnecessary in the alternative proof.

## A second proof by attaching a collar

### 1. Keep the side events in the same space

Translate $O$ to zero. Let $f$ be signed distance, negative on the bounded interior and positive outside the closed region. For the identity allow an exterior observer too, with $b=\mathbf1_{\{f(0)<0\}}$.

Let $X$ be the space of geometric squares of positive side containing zero in their **closed** hull, with the squares having a vertex at zero removed. The chart before taking cyclic orbits uses side length $s>0$, angle $\theta$ and center $s\,\mathrm{Rot}_\theta z$, with $z\in[-1/2,1/2]^2$. Delete the four fiber corners. A quarter turn of the frame rotates $z$ back a quarter turn and cyclically changes the corner labels. This free quotient is a four-manifold with smooth boundary. The four corner evaluations are a section of the rank-four bundle obtained by the same permutations of the coordinates. This convention counts one geometric square once.

A boundary point of $X$ has exactly one side through zero. Its orientation with the other corners on the left fixes the labels uniquely and smoothly. Thus

$$
\partial X \cong S^1\times(0,\infty)^2,\qquad P=ae,\quad Q=-ue,\qquad s=a+u.
$$

Attach $\partial X\times[0,\infty)$ at $v=0$. This extra parameter lets us follow a square after its side reaches the observer. Extend the bundle by pullback on this collar, using the boundary labels to order its entries as $P,Q,R,S$. Use the same order on the adjoining chart of $X$. For any $\lambda\in[0,1]$ extend the corner section by

$$
F_{f,\lambda}=(f(P), f(Q), f(R)+\lambda v, f(S)+(1-\lambda)v).
$$

At $v=0$ this agrees with the original section. The joined space has no boundary. The extended section is continuous, which suffices for the degree argument.

### 2. No zeros escape

For $b=0$, linearly interpolate $f$ to the constant 1. For $b=1$, interpolate to $g(x,y)=x^2+100y^2/121-1$. Both endpoints have the same strict sign on a small closed disk of radius $r>0$ at zero and are strictly positive outside a larger disk of radius $M$. These properties hold uniformly along the interpolation. Intermediate zero sets need no regularity.

On $X$, every zero has four vertices of norms between $r$ and $M$. The center is bounded by $M$. Containment gives a vertex within $s/\sqrt2$ of zero, by choosing the nearer endpoint on each coordinate axis. Thus $\sqrt2 r\le s\le\sqrt2 M$. The deleted vertices cannot be approached, since their norms would tend to zero.

On the collar, $f_t(P)=f_t(Q)=0$ forces $r\le a,u\le M$. The two other points lie in a fixed disk of radius $3M$. At a zero,

$$
v=-f_t(R)-f_t(S).
$$

This is uniformly bounded by continuity on a compact set, including at $\lambda=0,1$. Hence the combined zero set is compact over both parameters. This is the point at which collapse and escape to infinity are excluded.

### 3. Compute one mod-two degree

Use the local mod-two zero count for a rank-four real vector bundle over a four-manifold. For clarity, surround the compact projection of all homotopy zeros by a relatively compact smooth region with zero-free boundary. Approximate the section there smoothly and transversely, staying inside the positive boundary margin. Count its zeros modulo two. A transverse approximation of a homotopy, relative to transverse ends, has a compact one-dimensional zero set with only the two endpoint slices as boundary. Its boundary count is even. This proves well-definedness and invariance, and disjoint isolating regions give additivity by the same construction. No orientability is required. Changing a compact cutoff or a chosen neighborhood has no effect by excision.

At the constant there are no zeros. At the ellipse there is no zero on the collar. Indeed $1\le a,u\le 11/10$ at possible contacts, so both far vertices have norm at least $\sqrt5$ and both far evaluations are positive. On $X$ there is exactly one transverse square. To see this, write its vertices as $c\pm w,c\pm Jw$ and $A=\operatorname{diag}(1,100/121)$. The opposite differences give $4c^TAw=4c^TAJw=0$, fixing $c=0$ with full rank. For $w=\rho(\cos\theta,\sin\theta)$, the sum and difference of the remaining two equations at that center give

$$
\rho^2\operatorname{tr}(A)=2,\qquad
\rho^2(1-100/121)\cos(2\theta)=0.
$$

The radial and angular derivatives are nonzero at their respective roots. There is one orbit of directions modulo a quarter turn. This gives total degree $b$ for every $\lambda$.

### 4. Recover both conclusions

**Original parity identity.** Suppose there is no inscribed side through zero. The zero set misses the joining surface. Split it into the open part of $X$ and $v>0$ by excision. At $\lambda=0$, the collar equations are $G=0$ and $v=-h>0$. Their degree is the triple degree $W_{\rm edge}$ on $h<0$. Explicitly, isolate the compact participating triple zeros in a relatively compact open set with closure in $h<0$. On its product with a sufficiently large positive interval $(0,V)$, homotope $v+h$ to $v-1$ without zeros on its boundary, taking $V>1+\sup|h|$ there. A transverse triple zero then contributes once. If the participating set is empty the triple and collar counts both vanish. Therefore

$$
P_{\rm hull}\oplus W_{\rm edge}=b.
$$

**Stronger existence test.** For an interior observer the total degree is one. An actual square with zero on an edge already covers it, so this argument needs no genericity assumption. In the absence of any covering square all zeros lie at $v>0$. Each $0<\lambda<1$ then forces a chord with both added corners strictly inside and

$$
d_R=\lambda v,\qquad d_S=(1-\lambda)v.
$$

Taking $\lambda=1/2$ gives equal depths. The size estimate follows from the nearest-vertex bound in step 2. It is sharp on a circle observed at its center. An observer on an edge gives the stronger $s\ge 2d_O$ from its two endpoints.

### 5. A connected family is necessary if coverage fails

Fix $f$ and an interior observer with no covering square. In the compact set $K$ of zeros over $\lambda\in[0,1]$, at least one connected component meets both end slices. Otherwise, since components of a compact Hausdorff space equal its quasicomponents, a clopen subset of $K$ contains the first slice and misses the last. For each point in the first slice, finitely many clopen separations exclude the compact last slice. A finite union then covers the compact first slice.

Isolate this subset in a relatively compact open neighborhood in the parameter cylinder whose closure misses the remaining zeros. Its degree on each parameter slice is locally constant. Indeed, around a fixed parameter one can restrict to a fixed isolating neighborhood of the chosen fiber, since compactness prevents any other zeros from entering or escaping for nearby parameters. Empty fibers remain empty nearby. The degrees would be one at the first slice and zero at the last, a contradiction.

The projection to chords records the whole family, since $v=d_R+d_S>0$ and $\lambda=d_R/v$ recover both parameters when the two added corners are in the closed region. At one end $R$ is on the boundary and $S$ is interior. At the other end their roles reverse. Intermediate ratios give two strictly interior corners. This gives a connected set. Uniqueness, a continuous choice for each ratio and an end-to-end path do not follow.

## Scope and references

The next obstruction is concrete. For some interior observer one would need to exclude such a connected set, or just one of the prescribed ratios. No argument here achieves that on every Jordan curve. A balanced chord can coexist with a covering square. The [notched polygon](Notch.md) also shows why one cannot assume a unique spanning component. The [controls](Triangle.md) concern specific curves. They cannot verify the topological proof.

- [Original L13 argument](Filled_Square_Draft.md), [L5](../../../lemmas/topology/L05-isolated-parity.md) and [L9](../../../lemmas/geometry/L09-circumdisk-clearance.md).
- [Guillemin and Pollack, Differential Topology, Chapter 2, section 4](https://web.math.ucsb.edu/~bigelow/books/guillemin_pollack.pdf#page=94) for mod-two intersection and the boundary count. The localization and collar construction above are the steps applied here.
- [Vector bundles and the Euler class, section 7.3, exercises 7.3.3–7.3.5](https://umutvg.github.io/difftop.pdf#page=210) for smooth section transversality. The degree used here takes values modulo two.
