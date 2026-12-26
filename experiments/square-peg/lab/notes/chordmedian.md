# The unique invariant chord level and a quantitative second side

Status: Proof draft

## 1. The length singled out by the cylinder

Let $\Gamma$ be a Jordan curve of diameter $D$, enclosing open area
$A$. Let $X$ denote its ordered pairs of distinct points with
involution $\iota$ exchanging the points. Write $f(P,Q)=|P-Q|$ and
let $\mathcal C$ be all nonempty compact connected subsets of $X$
invariant under $\iota$.

There is exactly one length $w>0$ whose level contains a member
of $\mathcal C$. Moreover
$$
  w=\max_{C\in\mathcal C}\min_C f
    =\min_{C\in\mathcal C}\max_C f.                               \tag{1}
$$
Thus $w$ is intrinsic to the curve. Changing the traversal by at
most $\epsilon$ in uniform distance changes $w$ by at most
$2\epsilon$ for the new curve, since the clock cylinder is fixed.
The arguments of [L286 §3](chordrange.md) show $w$ is at least
twice the inradius and at least every half-lap minimum over all
reparametrizations. Its chords cover the bounded domain. These facts
about $w$ use no rectangle or area test.

For the quantitative conclusion, write $\Delta(y)$ for the maximum,
over boundary pairs at distance at most $y$, of the **smaller of
the two intervening arc diameters**. Use zero for a coincident pair.
Then $\Delta$ is nondecreasing, $\Delta(0)=0$ and
$\Delta(y)\to0$ as $y\downarrow0$ by uniform continuity of the
traversal and its inverse. The maximum exists by continuity on the
compact clock square.

Let $Y(s)$ be the largest companion length of any rectangle with
side $s$, using zero if none occurs. It is attained when positive
by compactness. Then
$$
       \boxed{\displaystyle
       \min\{s,|w-s|\}\le \Delta(Y(s))
                   \qquad (0<s<A/D).}                           \tag{2}
$$
Consequently on each closed subinterval avoiding $0,w$ inside
this range the companions can be bounded away from zero uniformly.
For a bounded turning curve with $\Delta(y)\le B y$, every
$0<s<\min(w/2,A/D)$ has a companion at least $s/B$.
The lower bound degenerates at $w$ when it lies in the range.

## 2. Existence of the invariant level

By L286 §3 the cylinder $X$ has an angular coordinate and a height
coordinate, with the action given by an angular half turn and height
negation. Compactify the two ends by distinct points. The result is
a sphere with the antipodal action, as one sees by using an odd
increasing homeomorphism from the height line to the latitude
interval. The function $f$ extends continuously by zero at the
two poles. Its zero level has two components exchanged by $\iota$.

If no level had an invariant component, every level would split
into two disjoint compact sets exchanged by $\iota$ by the clopen
partition argument of [L282 §5](chordcylinder.md). Take disjoint
open neighborhoods exchanged by $\iota$. By compactness their
union contains the full inverse image of some open interval about
the level. Thus on each of these open bands we have a continuous
odd sign with values in $\{-1,1\}$.

Take a sufficiently fine uniform subdivision of $[0,D]$ that the
closed star of every vertex is in one such interval, using a Lebesgue
number. Use the piecewise linear hat functions of the subdivision.
Multiply each hat pulled back by $f$ by the odd sign of its chosen
band, extending the product by zero. Sum these continuous functions
over even vertices for the first coordinate and odd vertices for
the second. At most one hat of each parity is positive at a point,
and some hat is positive. This gives an odd map of the sphere into
$\mathbb R^2$ missing zero, contrary to Borsuk–Ulam.

The component so obtained lies at a positive level $w$. Every
$C\in\mathcal C$ intersects it by the cylinder separation proof in
L282 §5. This proves uniqueness of the length and both equalities
in (1), with the given component attaining each extremum.

## 3. Joining the fibers without approaching the diagonal

Fix $0<s<A/D$ and set $\delta=\Delta(Y(s))$. Suppose $\delta<s$,
as otherwise (2) already holds. Use the connected invariant component
$P_s$ of the record set from L286 §2. Its preimage $Z$ among ordered
chords of length $s$ is compact and invariant. It lies in the compact
band
$$
               B_s=\{(P,Q):s-\delta\le f(P,Q)\le s+\delta\}
                  \subset X.
$$

Every fiber over a record lies in a single component of $B_s$.
Indeed for two distinct chords $(P,Q),(P',Q')$ in one fiber the
rectangle they define gives $|P-P'|=|Q-Q'|\le Y(s)$. First move
$P$ to $P'$ along a boundary arc of diameter at most $\delta$,
keeping $Q$ fixed. Compare the length to $|P-Q|$. Then move $Q$ to
$Q'$ on such an arc, now comparing to $|P'-Q'|$. These comparisons
keep the entire path in $B_s$. The intermediate pairs only have
to be chords. They need not have a fixed length or a shared record.

In fact one component of $B_s$ contains all of $Z$. Otherwise a
clopen partition of $B_s$ separates two points of $Z$ since
components and quasicomponents agree in compact metric spaces.
Project the two parts restricted to $Z$. Their images are compact
and disjoint by the fiber property, contradicting connectedness of
$P_s$. The component containing $Z$ must be invariant, since its
image under exchange also contains $Z$. By (1) we obtain
$s-\delta\le w\le s+\delta$. This proves (2).

The proof does not show that the preimage $Z$ is connected at fixed
length. In particular it gives no continuous passage from a rectangle
with long companion to one with short companion.
