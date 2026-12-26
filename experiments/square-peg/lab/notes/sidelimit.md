# The initial derivative measures loops of separated pairs

Status: Proof draft

## 1. A geometric formula

For a Jordan domain $\Omega$ define
$$
 L(\Omega)=\sup_{P,Q}\min_v |Q(v)-P(v)|,                          \tag{1}
$$
where $P,Q:S^1\to\Omega$ are loops with $P(v)\ne Q(v)$ and the
winding number of $Q-P$ around zero is **odd**. The two points
are allowed to move in the open disk. Equivalently one can use
the closed disk, since one can push it slightly into its interior
in Schoenflies coordinates without changing the winding of a
fixed separated pair of loops. Opposite points on rotating circles
give $L\ge2r_{\rm in}$.

For a Jordan curve of area zero bounding area $A$, take the
function $B$ of [L298](chordtime.md) from any one of its area
charts. Then
$$
              \boxed{\displaystyle B'(0+)=-L(\Omega).}          \tag{2}
$$
In particular this derivative is independent of the chart. In
the notation of [L287](chordmedian.md),
$$
                     w\le L(\Omega)\le D.                       \tag{3}
$$

To check the first inequality of (3), take the invariant
continuum of boundary chords at $w$. For every $0<d<w$ the
continuum lies in an invariant path component of the open set
of ordered boundary pairs with distance $>d$. Join one pair to
its reverse there and follow the exchanged path back. The two
changes of argument of the chord vector are the same odd
multiple of $\pi$, so the resulting loop has odd winding. Use
the closed-disk description of (1). The other bound follows
from the diameter. In fact $L$ is also bounded above by the
least width of the convex hull, since the difference vector
of any such loop visits every direction.

The proof of (2) will calculate when a morphism in the
linearized problem of [L303](sideinitial.md) vanishes. The
angular variable contributes a degree test. The calculation
uses $\mathbf k=\mathbb F_2$ throughout.

## 2. The map to be lifted

Normalize $A=\pi$. First fix one smooth chart $\phi_N$. Use
L303 §§3–5 and its notation $\mathbb D$, $h$, $\widetilde W$,
$U$, $V$. In particular $h(\theta,p)=i\phi_N(ip)\cdot e$ for
$e=e^{i\theta}$ and $p\in\overline{\mathbb D}$. For a fixed
$d>0$ test the shift
$$
                   T=\pi-ds
$$
as $s$ tends to zero. On the band $3\pi/4<t<5\pi/4$ use
$x=(t-\pi)/s$ in its open interval $J$. For small $s$ the
graphs of the following functions lie strictly inside $J$ with
a common margin.
$$
            b(\theta,p)=h(\theta,p),\qquad
            a(\theta,q)=h(\theta,q)-d .
$$
By L303 the source of the translation on this band is the
fiber of $\mathbf k\to V$ and its target is $T_T U$.
Here
$$
 V=R\pi_{p*}\mathbf k_{\{x\ge b,\ p\in\overline{\mathbb D}\}},
 \qquad
 T_T U=R\pi_{q*}\mathbf k_{\{x\ge a,\ q\in\mathbb D\}}[2] ,
$$
where the projections to $S^1\times J$ are from products with
**closed** disks. The open disk sheaf is extended by zero.
The map $\mathbf k\to V$ is canonical restriction. Indeed its
group of degree-zero choices is $\mathbf k$ by contractibility
of the vertical fibers over the connected parameter and disk,
and the map is nonzero at the top of the band by L303 §5.

The intersection of source and target supports lies inside
the band for all small $s$. Factoring at $T/2$ as in L303 §5,
the translation on the band is the inclusion of the fiber into
$\mathbf k$ followed by the natural restriction $\mathbf k\to
T_T U$ from the full open disk, using integration in compact
supports for the identification with $\mathbf k$. Consequently
the translation vanishes globally if and only if this last
class lies in the image of
$$
      \operatorname{Hom}^0(V,T_T U)\longrightarrow
                         \operatorname{Hom}^0(\mathbf k,T_T U).   \tag{4}
$$
This is just the exact Hom sequence of the fiber.


## 3. Computing (4)

Set
$$
 M=S^1\times\overline{\mathbb D}_p\times\overline{\mathbb D}_q,
 \qquad O=M^\circ,\qquad K=\{a\ge b\}\subset M .
$$
Under natural identifications (4) is
$$
                 H^4_K(M;\mathbf k_O)\longrightarrow
                 H^4(M;\mathbf k_O)=\mathbf k,                  \tag{5}
$$
the map forgetting support. The class to be lifted is the
nonzero class. We detail this computation, including the
open-disk convention. All functors below are derived.

Apply proper adjunction for $\pi_p$. For its extraordinary
inverse image the relative dualizing complex is
$\mathbf k_{\mathbb D_p}[2]$, the orientation complex of
the disk extended by zero at the boundary. This follows from
the local relative homology of a closed disk at interior and
boundary points, or product Verdier duality. Pull the $q$
projection back by proper base change. By the projection
formula, computing the Hom complex on the left of (4) now gives
$$
 R\Gamma_{\{x\ge b\}}\left(M\times J;\
       \mathbf k_{O\times J}\otimes\mathbf k_{\{x\ge a\}}\right)[4].
                                                                    \tag{6}
$$
Indeed Hom from the closed epigraph of $b$ gives sections
with that support, commuting with the proper $q$ projection
by the support triangle. Precomposition by $\mathbf k\to V$
first forgets this support and then integrates in $p$ by the
counit for $\pi_p$. After forgetting support the latter map
is an isomorphism, since compactly supported integration on
the open $p$ disk shifted by two is an isomorphism and $a$
is independent of $p$.

For the support triangle of (6) the two unrestricted terms,
before the shift, are sections over $x\ge a$ and over
$a\le x<b$. Use **ordinary** sections in $x$. The first
projects to $M$ as a product with a half-open interval by
linear rescaling, the second projects in the same way to
$\{a<b\}$. The coefficient on each is pulled back from
$\mathbf k_O$. The product projection with contractible
interval fiber takes such a pullback back to the original
sheaf, naturally by the unit. This follows also by exhausting
the interval by compact subintervals and using proper base
change on each. Thus the arrow is restriction from $M$ to
$\{a<b\}$ and its fiber is $R\Gamma_K(M;\mathbf k_O)$.
This gives (5). The natural class from the full disk on the
right of (4) is nonzero by restriction to a high $x$ slice.
The target has dimension one since $O$ is a circle times
an open four-ball.

## 4. Duality and the winding number

Take $d$ a regular value of
$h(\theta,q)-h(\theta,p)$ on all strata of $M$ given by
the two disk boundaries. Such values are dense by Sard.
Then $K$ is a compact manifold with corners, with new face
$a=b$ transverse to the old boundary strata. Poincaré–Lefschetz
duality identifies (5) with
$$
                  H_1(K;\mathbf k)\longrightarrow H_1(M;\mathbf k).
                                                                    \tag{7}
$$
One verification is to identify $H^*(M;\mathbf k_O)$ with
cohomology relative to $\partial M$. In the support triangle
the restriction to $M\setminus K$ computes the corresponding
relative group there. A collar of the new face compatible with
the old faces allows replacement of the open complement by
$\{a\le b\}$ up to homotopy of pairs. Excision gives the group
on $K$ relative to **all** its boundary, with the map to $M$
given by extension. Capping with the respective fundamental
classes gives (7). This also handles an empty new face.

Since $M$ retracts to its angular circle, (7) is nonzero just
when $K$ contains a loop of odd angular degree. Indeed one-cycles
are generated by loops. For such a loop, take
$$
             P=\phi_N(ip),\qquad Q=\phi_N(iq).
$$
The condition on $K$ is $i(Q-P)\cdot e\ge d>0$. Thus
$e$ and $i(Q-P)/|Q-P|$ are homotopic as maps to the circle,
by normalizing their straight interpolation. It follows that
$Q-P$ has odd winding and $|Q-P|\ge d$. Conversely any loop
of pairs in the smooth closed disk with those properties lifts
by the inverse chart and $e=i(Q-P)/|Q-P|$. This proves both
directions, including the possible backtracking of the angle.


## 5. Taking the derivative

Write $\Omega_N=\phi_N(\mathbb D)$ and $L_N=L(\Omega_N)$.
At every fixed regular $0<d<L_N$ the translation at $T$
therefore vanishes on $\widetilde W$ for all sufficiently
small $s$. For regular $d>L_N$ it is nonzero. By monotonicity
of vanishing in the translation length these give, respectively,
$$
 \frac{\pi-b(\widetilde W)}s\ge d,\qquad
 \frac{\pi-b(\widetilde W)}s\le d .
$$
In this formula $b(\widetilde W)$ denotes the lifetime as in
L303, unrelated to the graph function in §2. Use regular values
approaching $L_N$ from both sides and the $O_N(s^2)$ comparison
of L303 (6). We have proved
$$
                  \lim_{s\downarrow0}
                     \frac{\pi-B_N(s)}s=L_N .
$$

For the limiting chart $\phi$, $|L_N-L(\Omega)|\le
2\|\phi_N-\phi\|_\infty$. Indeed transport each loop by the
orientation-preserving chart change. Winding is unchanged by
an ambient isotopy from the identity, available by the
Alexander trick for a compactly supported plane homeomorphism.
The two distances change by at most the stated amount, in both
directions. By L303 (3) the difference of the two difference
quotients for $B$ and $B_N$ is bounded independently of small
$s$ by $2\limsup_j\|Q_j-Q_N\|_\infty\to0$. This proves (2).
Rescaling lengths rescales both sides of (2) equally.

The construction of L303 (3) uses uniformly converging plane
charts. We make no derivative assertion at zero for the
positive-area exterior models of L302. An initial derivative
also gives no intermediate value property for the later slopes.
