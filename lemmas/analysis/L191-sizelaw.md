# L191 · Four corners with size

Status: Proof draft

Depends on: L143

## Statement

Fix a Riemann map $f$ from the unit disk onto a bounded Jordan domain, with interior base point $f(0)$. It induces the boundary parametrization $t\mapsto f(e^{2\pi i t})$. Fix four angular offsets $0,a,b,c$ distinct modulo $2\pi$ and an annulus $0<r_-<|z|<r_+<1$. Put
$$
 A=f(z),\qquad B=f(e^{ia}z),\qquad C=f(e^{ib}z),\qquad D=f(e^{ic}z).
$$
Write $\Delta=B-A$, $P=D-A-i\Delta$ and $Q=C-A-(1+i)\Delta$. Suppose $P$ has no zeros on either boundary circle of the annulus.

Contour integrals on the two circles determine the monic polynomial whose roots are the side vectors $\Delta$ at simultaneous zeros of $P,Q$ in the annulus, counted with the multiplicity of $P$. For any $L>0$ they determine the nonnegative sum
$$
             \sum_{\rm joint}\log^+(|\Delta|/L).
$$
It is positive exactly when some square with those marks has side greater than $L$.

## Argument

Count the first triangles as in L143, subtracting the inner winding from the outer one. For a count $N$, integrate $(Q+t\Delta)^j$ against $dP/(2\pi i P)$ on the oriented boundary for $1\le j\le N$. These power sums recover $\prod(w-Q-t\Delta)$ over the first triangles by Newton's identities. Substitute $w=tX$. Each factor with $Q=0$ contributes $t(X-\Delta)$ and each remaining factor has nonzero constant term. Making the first nonzero coefficient in $t$ monic in $X$ gives the side polynomial. Apply the circle mean formula to its factors.

## Scope

Separate triangle counts and their scalar means at both cuts can agree while the joint answers differ. A square can also first appear on the original boundary at the specified offsets. Section 6 of the proof gives a separate formula for the largest boundary side using two ordered limits of moments. Positivity of that limit for all Jordan curves remains open in this argument.

The [conformal study](../../experiments/square-peg/conformal/README.md) collects size and speed tests. Its [independent symbolic checker](../../experiments/square-peg/conformal/check_square_size.py) reconstructs the side polynomial from matrix traces and checks the nonquarter residues. On the uniform circle reversing the two boundary limits gives zero instead of two for the squared side.

[Full proof, A168](../../experiments/square-peg/lab/notes/sizelaw.md) · [Exact checks](../../experiments/square-peg/lab/SIZELAW.md)
