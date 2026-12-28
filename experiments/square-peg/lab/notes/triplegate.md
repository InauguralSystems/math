# Missing corners from one connected family of triples on each side

Status: Proof draft

## 1. What the contact degrees give

Suppose a Jordan curve $\Gamma$ contains no nondegenerate square in
any order. Use a positive parametrization $p$ of period one. Write
$$
 A=p(s),\quad B=p(s+h),\quad
 D=A+i(B-A),\quad C=B+i(B-A),\qquad 0<h<1 .
$$
We require $D\in\Gamma$. Thus $A,B,D$ are the three old corners
and $C$ is the missing one. Denote the open interior and exterior
by $I,E$.

**Claim.** There is one fixed cyclic order of $A,B,D$ along $p$
and, for each $J\in\{I,E\}$, a connected family of triples in that
order with $C\in J$ spanning every forward gap $h\in(0,1)$. In
arbitrarily thin collars on each side the missing corners of such a
family give the barrier of [L213](completiongate.md). This conclusion
requires no graph patch.

Suppose also that $\Gamma$ is locally a regular $C^1$ arc off one
point $q$. Each sufficiently small Jordan crosscut near $q$ joining
its two arms meets the missing corners of the family on its side.
In fact it gets hits from **two distinct triples** in that family,
with gaps tending to opposite ends of $(0,1)$ as the crosscuts
shrink. The two missing corners may coincide.

## 2. The same order on the two sides

For fixed $h$, let $t$ run on one of the two arcs from $s$ to
$s+h$ on the parameter circle, using increasing real time on each,
$$
 s\le t\le s+h\qquad\text{or}\qquad s+h\le t\le s+1.
$$
Orient the cylinder by $(s,t)$. Each choice fixes a cyclic order
at a root of $p(t)-D=0$. Use signed degree there, counting separately
according as $C\in I$ or $C\in E$. On any compact band of gaps the
two sets of roots are compact and disjoint. A root at an arc end
would force $A=B$, and a limit with $C\in\Gamma$ would give a
square. Thus each degree is constant in $h$ by isolation and
homotopy invariance, including for nonisolated roots.

By [L83, §§1–2](orders.md) exactly one arc has odd interior degree.
Indeed the two interior counts sum to the negative of the odd
winding of the signed-distance pair for $D,C$. For the arc
$s<t<s+h$ the count in L83 is written using the reversed base
and complementary gap. Translating the start time to $s+h$
preserves orientation.

The exterior degree on **each** arc is the negative of the interior
one. In [L131, (8)](outside.md) this is the $z$ reading with
$(U,P,Q,R)=(D,A,B,C)$, retaining just the traversal order. Here
is a direct check on the constant-gap circles, without requiring
support points. Forget which side contains $C$. Divide the residual
by the nonzero complex number $B-A$ to obtain
$$
                  \frac{p(t)-A}{B-A}-i .
$$
This change preserves the degree. Approximate the residual on the
compact cylinder by a smooth map transverse to zero, with the
error small enough to keep boundary values nonzero throughout the
homotopy. Near each of its finitely many zeros the multiplying
factor can be deformed to a constant through nonzero values. A
nonzero complex scalar preserves orientation. The factor need not
have a logarithm on the whole cylinder. The two boundary circles now have
constant values $-i$ and $1-i$ in some order. Their winding numbers
are zero, so the unrestricted degree vanishes, as in
[L83, §5](orders.md). It is the sum of the two strict counts. Fix
the odd order for the rest of the argument.

## 3. Keeping the triples connected

Fix a side $J$. On any band $[a,b]\subset(0,1)$ the compact set of
selected roots in $(h,s,t\bmod 1)$ has a connected component meeting
both end levels. Otherwise it splits into two disjoint compact sets,
one containing all roots at $a$ and the other all roots at $b$.
This uses equality of components and quasi-components on compact
spaces and a finite subcover of each end. On an isolating neighborhood
of the first set the degree changes from odd to zero, impossible.
The argument works on a fixed cylinder by using the fraction of
the chosen arc as the third parameter.

We give the nested construction of [L77, §4](suffix.md) with both
ends retained. A continuum spanning a band contains a subcontinuum
spanning any closed subband of positive width and lying in it.
Indeed, apply the compact splitting argument to its intersection
with the subband. A split separating the end levels would disconnect
the original continuum on adjoining the parts below and above.

For $n\ge4$ choose a crossing continuum on $[1/n,1-1/n]$ and
successively choose nested subcrossings with $n$ replaced by
$n-1,\ldots,4$. Pass to a diagonal subsequence as $n\to\infty$
so the continua on each fixed band converge in Hausdorff distance.
The limits are nested compact connected sets of roots meeting both
ends of their respective bands. Their union is connected and spans
all gaps. Let $F_J$ be the **component** containing this union in
the selected root set over $(0,1)$. This choice matters because
$F_J$ is closed relative to that set, hence compact on compact bands.

For any $0<b\le1/3$, repeat the subcrossing and limit construction
**inside** $F_J$ on the bands $[1/n,b]$ for $1/n<b$. Crossings exist
by restricting the spanning continua just obtained. This gives a
connected subset of $F_J$ spanning $(0,b]$ and confined to it.
Likewise there is a connected subset spanning $[1-b,1)$. In
particular these two ends belong to a single family on the chosen
side. The gap is determined by $A,B$, and $p$ is an embedding,
so the family can equivalently be viewed in the space of actual
triples.

## 4. Collars and crosscuts

As $h\to0$ or $h\to1$, uniform continuity gives $|B-A|\to0$.
All four points coalesce along any convergent subsequence. In
particular, choosing $b$ small places all the missing corners on
the first end in any prescribed collar. Take the closure of their
image under the map to $C$. This compact connected set meets
$\Gamma$ and contains a point at positive distance from $\Gamma$
at gap $b$. Every limit off $\Gamma$ still comes from a triple in
$F_J$, by compactness on compact bands. This proves the barrier
claim even if the trace has positive area.

Now suppose $q$ is the only possible failure of local regularity.
All four corners converge to $q$ at either gap end. Indeed, near
any regular point the secants lie in a double cone of half-angle
less than $\pi/4$, by continuity of the tangent. The two
perpendicular segments $AB,AD$ cannot both lie in that cone.
Here regularity is a condition on the local arc. A smooth parameter
that stalls at a singularity by itself gives no such cone.

Use a Schönflies chart taking the closed side to a closed unit
disk, adding the point at infinity first for the exterior.
Let $\zeta$ be the image of $q$. A crosscut is a simple arc with
one endpoint on each punctured arm and open part in $J$. If it
lies in a sufficiently small ball about $q$, the chart sends it
and the short boundary arc through $\zeta$ into an arbitrarily
small ball about $\zeta$. For the boundary arc this follows by
continuity of the inverse parametrization. Together they bound
a cap of the disk in the same ball, by convexity of the ball.
The cap contains a relative neighborhood of $\zeta$ on the open
disk side, by the Jordan crosscut theorem.

Take both connected ends of §3 with $b=1/3$. On each end choose one
missing corner at its closed gap endpoint. In disk coordinates these
two chosen points lie outside every sufficiently small cap. The
image of each connected end also accumulates at $\zeta$, so it
enters the cap. By connectedness each image meets the open
crosscut. The two gap bands are disjoint. As the crosscut shrinks,
hits cannot stay on a compact band, where $C$ stays a positive
distance from $\Gamma$. Thus one gap tends to zero and the other
to one. Taking the smaller neighborhood for the two sides gives
a uniform assertion for both. No length bound or smoothness of
the crosscut was used.

## 5. Where the inference stops

Projecting first to a connected set of missing corners, as in
[L213, §7](completiongate.md), loses information about which triples
realize its points. We continued the zeros in triple space before
projecting. Connectedness still gives no continuous choice of a
triple as a function of the gap or of the missing corner.

The cut must join opposite arms near the tip. A cut with both ends
on one arm need not separate the tip from the fixed points used in
§4. Even for opposite arms the argument gives no assurance that
the three old corners survive deletion of the tip arc. It gives no
control of their alternating primitive sum. The equal-area test
with two smooth crossings in L213 and the phase test of
[L217](tipcircle.md) are separate assertions.
