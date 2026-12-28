# A312 · What small coils cannot erase

Status: Proof draft

## 1. Use one labeled box

Use the slots, models and scale condition $\mu_i=o(s_i)$ of
[A311 §1](slidingcuts.md). Here we drop square exclusion on
the limiting arms. Keep the convergence on compact parameter
bands and simplicity of the limits unless specified otherwise.
Join the arm parameters to one signed coordinate across zero.
Write $g$ for the model and $\gamma$ for the patch after insertion.
On every fixed compact parameter interval,
$$
         \sup_{|t|\le M}
       \frac{|\gamma(rt)-g(rt)|}{r}\longrightarrow0 .
$$
Indeed a participating slot has $s_i-b_i\mu_i\le Mr$,
hence $s_i\le(1+o(1))Mr$, and the position change there is
at most $(b_i+1.01)\mu_i$. Slots bounded away from zero eventually
do not participate. This also holds after any subset of restorations.
No derivative estimate on an inserted part is available or needed.

In complex notation let $S\subset\mathbb C^4$ be the real
four-plane of labeled counterclockwise squares including constants,
$$
 S=\{(X,Y,Z,W):Z-Y=i(Y-X),\quad W=X+Z-Y\}.
$$
Let $Q$ be orthogonal projection onto $S^\perp$ in the ordinary
real inner product. Use the residual
$$
        F_G(t)=Q(G(t_X),G(t_Y),G(t_Z),G(t_W)).
$$
A limiting positive square has four distinct parameters. Choose
disjoint bounded parameter intervals about them such that their
images are separated. At the tip use a two-sided interval in the
signed coordinate.

Let $\Omega$ lie compactly in this product, open with no boundary
zeros. If $\deg(F_G,\Omega,0)\ne0$, every sufficiently late
rescaled patch on the converging subsequence contains a positive
square in $\Omega$. In fact the residual changes uniformly by less
than the positive boundary minimum. The straight homotopy therefore
preserves Brouwer degree, and a zero exists. Image separation
excludes a constant square. This is the signed version of
[L5](../../../../lemmas/topology/L05-isolated-parity.md).
A compact isolated group works as well in any bounded open
parameter region whose closure excludes coincidences and constant
squares. Counting all four cyclic shifts together can lose the
signed information by [L6](../../../../lemmas/topology/L06-chord-history.md).

Consequently a square-free patch cannot have such a limit. Even
square exclusion on the model alone suffices by the same argument.
Every isolated positive limiting square has degree zero, so in
particular every differentiable one is singular. Nonisolated
squares need not form smooth families. The degree statement uses
only uniform convergence and works at a nonsmooth tip.

## 2. The normal to a rank-three failure

At four regular points put $\tau_j=G'(t_j)$, let
$E=\prod_j\mathbb R\tau_j$, and set
$\epsilon=(-1,1,-1,1)$ in the order $X,Y,Z,W$. For vectors
$v,w$ of four plane velocities write
$$
       \Omega_0(v,w)=\sum_j\epsilon_j\det(v_j,w_j).
$$
This form vanishes on pairs in $S$. Indeed write a square as
$(m+a,m+ia,m-a,m-ia)$ and expand the four determinants.
It also vanishes on pairs in $E$. The kernel of $DF_G$ identifies
with $E\cap S$ by taking the actual velocities
$v_j=\tau_j\dot t_j$. For each such $v$ put
$$
            n(v)_j=\epsilon_j i v_j .
$$
Then $n(v)\in S^\perp$, and it annihilates the image of $DF_G$
because $\langle n(v),w\rangle=\Omega_0(v,w)$. This injective
map gives the whole cokernel by equality of dimensions. In
particular a rank-three square has just one obstruction direction,
up to scalar. Moving corner $j$ by $\xi$ contributes exactly
$\epsilon_j\det(v_j,\xi)$ to this linear obstruction.

Projection of $S$ onto its two opposite inputs is an
isomorphism. Thus the kernel has dimension at most two. At
rank two the two input speeds are free, and the clockwise rotation
to the outputs forces the input tangent lines to be perpendicular.
Indeed the output $W$ has coefficients $(1-i)/2,(1+i)/2$ at
$X,Z$ and these two images of the input lines must coincide.
A single nonzero square velocity can vanish at **at most one**
corner, since any two corners determine a square with fixed labels.
The case in which it moves all four is used in
[A314](weakdetour.md).

## 3. What degree zero means in one remaining variable

At rank three choose a linear parameter $u$ along the kernel
and three complementary coordinates $w$. Translate the root to
$(0,0)$. Normalize a cokernel vector $n$ to length one and
write $P$ for projection in $S^\perp$ onto $n^\perp$.
The coordinates
$$
                       (u,w)\longmapsto(u,y=P F_G(u,w))
$$
are a local $C^1$ diffeomorphism by the inverse function theorem.
In these coordinates the residual has components
$$
                  (y,h(u,y)),\qquad h=\langle n,F_G\rangle,
                  \qquad Dh(0,0)=0 .
$$
If the square is isolated, $h(u,0)$ is nonzero on either side
of zero near the root. Opposite signs give absolute degree one.
Indeed on a small product box one may first deform $h(u,y)$
to $h(u,0)$, then use the interval degree on the axis.
No nonzero second derivative is required. Hence for a square-free
patch both signs agree. Orient $n$ so that $h(u,0)>0$ on the
punctured interval. This is the side used for detours. For a
continuous family the sign must instead be obtained from the
approaching square-free models or additional data.
