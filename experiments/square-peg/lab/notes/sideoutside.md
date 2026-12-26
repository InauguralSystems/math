# The lifetime of the exterior equals the lifetime on its boundary

Status: Proof draft

## 1. Statement

For the displacement object $E$ of [L298](chordtime.md), or of
[L302](exteriorchord.md) for an arbitrary Jordan curve, let
$b(U)$ denote the translation lifetime of the restriction to
$U\times\mathbb R$ in the displacement and time variables.
On closed spaces use the actual inverse image and the structural
maps given by convolution in time. Write $B(s)=b(\{|u|=s\})$.

For every $s>0$,
$$
       b(\{|u|>s\})=b(\{|u|\ge s\})=B(s).                        \tag{1}
$$
In particular $B$ is **nonincreasing** from the closed-domain
area $A$ to zero. More generally for any bounded open neighborhood
$U$ of zero,
$$
           b(\mathbb R^2\setminus\overline U)\le b(\partial U).
                                                                    \tag{2}
$$
Thus for the derivative selection of [L301](sideslope.md),
whenever $B'(s)\ne0$ in the interior, the actual companion is
$-B'(s)$. Its integral, using zero at the remaining points, is
exactly $A$ on every Jordan curve.

## 2. Cutting off the structural map

The argument is in the ordinary category over real time and
uses [L309 (5)](sideratio.md). That rank calculation holds for
the limiting object itself. Indeed in L298 and L302 the limiting
action from the round object is a translation-linear equivalence.
The central restriction still detects the structural map at every
$0\le c<A$. To see this, the distance from that restriction to
$J=\mathbf k_{[0,A)}$ is zero by restriction of the smooth
comparisons and [L300 §2](sideintegral.md). Its lifetime is $A$
since interleaving distance bounds the lifetime difference.
Also $\tau_{0,A}(E)=0$ by equivalence.

Take $b(\partial U)<c<A$. On $\overline U$ the map
$\tau_{0,c}(E)$ restricts to zero on $\partial U$. Hence
by the localization triangle and closed adjunction it lifts
there to the extension by zero of its target from $U$.
More explicitly, write $i:\overline U\hookrightarrow\mathbb R^2$
and $j:U\hookrightarrow\mathbb R^2$, with time passive. Use
the triangle
$$
 j_!j^*T_cE\longrightarrow i_*i^*T_cE
       \longrightarrow (i_{\partial U})_* i_{\partial U}^*T_cE
       \xrightarrow{+1}.
$$
The composite from $E$ to the last displayed object via the
structural map and restriction vanishes. A lift to the first
object, followed by its map to $T_cE$, is a global morphism
agreeing with $\tau_{0,c}(E)$ at zero. By the one-dimensional
calculation it **is** $\tau_{0,c}(E)$ globally. In particular
the structural map vanishes on the exterior. Let $c$ decrease
to the boundary lifetime. When the latter is $A$ the conclusion
is automatic. This proves (2).

For a disk of radius $s$ this gives $B(v)\le B(s)$ for all
$v>s$ by restriction. By continuity the open exterior lifetime
is at least $\lim_{v\downarrow s}B(v)=B(s)$ as well. For the
closed exterior use containment in every open exterior at
radius $s-\epsilon$ for small positive $\epsilon$. This proves
(1), including radii at and beyond the diameter. Absolute
continuity and the endpoints from L300 give the stated integral.

One can already deduce monotonicity for the scalar limits by
the same argument on each smooth curve separately. The version
above gives actual factorizations on the limiting object.
