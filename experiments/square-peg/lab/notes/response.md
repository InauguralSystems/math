# Bounding a change in directed action by approximate square sides

Status: Proof draft

## 1. Allowing the support to approach zero

Let $\Gamma$ be any Jordan curve and $C$ a smooth regular Jordan
curve at Hausdorff distance at most $\delta$ from $\Gamma$. Use the
physical length units of the two curves throughout. With
$\psi(u)=|u|^2/2$, take a smooth real function $f$ of compact
support away from zero in the displacement plane. It need not be
radial. Write
$$
 G=\|\nabla f\|_\infty,\qquad
 \Delta_C(f)=\lambda_C[\psi+f]-\lambda_C[\psi]
$$
for the gradient bound and the change of the **smooth** extension
level of [L307 §2](sideextension.md) and [L311 §2](sidevariation.md).
The gradient norm is Euclidean. Under a dilation by $a>0$ the
perturbation becomes $a^2 f(u/a)$, so $G$ scales as length and
$\Delta_C$ as area.

For $e\ge0$ let $M_\Gamma(e)$ be the maximum $|u|$ over vectors
$u$ and $P,Q,R,S\in\Gamma$ satisfying
$$
 \max\{|Q-P-u|,\ |R-S-u|,\ |S-P-iu|\}\le e .                     \tag{1}
$$
Here $i$ is positive quarter rotation. Repetition is allowed.
We have
$$
 \boxed{\displaystyle
 |\Delta_C(f)|\le G\,M_\Gamma(G+2\delta).}                        \tag{2}
$$
One may even restrict the vectors in the maximum to any closed
set containing the support of $f$, using zero for an empty test.

Without restriction $M_\Gamma(0)$ is the largest inscribed square
side or zero if absent. Indeed (1) at zero yields vertices
$P,P+u,P+u+iu,P+iu$. The maximum exists by compactness, since
$|u|\le\operatorname{diam}\Gamma+e$. The nested compact tests as
$e\downarrow0$ give $M_\Gamma(e)\downarrow M_\Gamma(0)$.

Consequently if $C_j\to\Gamma$ in Hausdorff distance and
$G_j=\|\nabla f_j\|_\infty>0$ tends to zero, then
$$
 \boxed{\displaystyle
 \limsup_j\frac{|\Delta_{C_j}(f_j)|}{G_j}\le M_\Gamma(0).}         \tag{3}
$$
The supports may vary and approach zero. A positive lower bound on
this limsup gives at least that much square side on the target.
When all supports lie in one compact set missing zero, even a
nonzero response infinitely often suffices. Indeed in the absence
of a square using a vector there, the restricted test is empty for
all sufficiently small errors by compactness, giving exact equality
of the two levels as in L311.

No convergence of the levels on different models is required, even
if the trace of $\Gamma$ has positive area. A zero response alone
does not establish absence of squares. The argument supplies no
perturbation forcing a positive limsup.

## 2. Reading the derivative on a fixed model

Let $A_C$ be the enclosed area. Use $g_v=\psi+vf$ and
$b(v)=\lambda_C[g_v]$ for $0\le v\le1$. By the padding argument
of L311 §2 the levels lie in $[0,A_C]$ and $b$ is Lipschitz
with constant at most $\|f\|_\infty$. At each interior level
L311 (2) gives two ordered chords with
$$
 u_i=u_o=u\ne0,\qquad p_i-p_o=u+v\nabla f(u),\qquad
 b(v)=\Lambda_i-\Lambda_o+g_v(u).
$$
Here $i,o$ as subscripts mean input and output, and $p$ is the
midpoint multiplied by $-i$. This application on a fixed smooth
model needs only the interior level and $g_v(0)=0$. In particular
it does not presume a common interior margin over the sequence.

For clarity, the speed calculation of [L314 §2](dualshort.md)
works also when the two chords have different perpendicular
bisectors. On the manifold of four endpoint clocks with nonzero
chords and $0<v<1$, set
$$
 F=u_i-u_o,\qquad H=\Lambda_i-\Lambda_o+g_v(u_i).
$$
The smooth forward actions of [L298 §6](chordtime.md) have
$d\Lambda=-p\cdot du$. At each displayed match,
$$
 dH-f(u)\,dv
 =(-p_i+\nabla g_v(u))\cdot du_i+p_o\cdot du_o
 =-p_o\cdot dF .
$$
Apply [L300 §3](sideintegral.md) with parameter $v$, output $H$,
constraints the two components of $F$, and coefficient $f(u)$.
Outside a null set of parameter values every such match gives
$b'(v)=f(u)$. No continuous choice of the four clocks is needed.
At either endpoint level $0,A_C$, the derivative vanishes wherever
it exists for $0<v<1$, by extremality.

## 3. Moving only the vertices

Label the output chord $P_C\to Q_C$ and input $S_C\to R_C$.
Since the two displacements agree, the midpoint difference is
$S_C-P_C$. Thus
$$
 Q_C-P_C=R_C-S_C=u,\qquad S_C-P_C=iu+iv\nabla f(u).
$$
This allows a component of $S_C-P_C$ parallel to $u$. Replacing
each endpoint with a nearest point on $\Gamma$ changes each
difference by at most $2\delta$. Keeping the same $u$ gives (1)
with $e=vG+2\delta$. Where the derivative is nonzero, $u$ must
belong to the support of $f$. As $f(0)=0$, integration along
the straight segment from $0$ to $u$ yields
$$
 |b'(v)|=|f(u)|\le G|u|\le G M_\Gamma(G+2\delta)
$$
at almost every such parameter. The bound also holds at zero
derivatives. Integrate over $[0,1]$ to obtain (2).

## 4. A rational upper bound on a polygon

Run from the lab

    python3 -B response.py examples/box.json --gradient 1/100 --delta 1/100 --inner 6/5 --parts 2

The polygon is the target $\Gamma$. Supply upper bounds on $G$
and $\delta$ in the same units as its coordinates. Optional inner
and outer radii must enclose the perturbation support. The example
gives error $3/100$ and squared action change at most zero.

[response.py](../response.py) covers each of the four points
independently by closed edge boxes, optionally splitting each edge
into equal parts. Any admissible $u$ lies in the intersection of
the boxes for $Q-P$, $R-S$ and $-i(S-P)$, each expanded by $e$
in both coordinates. The fourth point is free to share an edge
with any other vertex. The program intersects the squared norm
range of this box with the squared support radii. It discards a
group of edge choices only when the intersection is impossible
or its upper endpoint cannot improve the current bound.
Multiplying the largest remaining upper endpoint by $G^2$ bounds
the squared action change. All comparisons use rational arithmetic.

This is an outer bound. A surviving box need not contain a solution.
The program does not verify the supplied error estimates, compute
extension levels, or certify a positive response.
[The regressions](../test_response.py) check the geometry,
differential identity and finite bounds.
