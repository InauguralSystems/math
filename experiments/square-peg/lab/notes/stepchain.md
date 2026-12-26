# The equal-step count on nested disk gaps

Status: Proof draft

## 1. Statement

Suppose a positive period-one Jordan traversal $\gamma$ has no square
in any order. Use the equal steps of [L201](stepgap.md), including
zero and negative turns. Write $\Omega$ for the interior and $d$ for
boundary clearance.

* On a contact arc $I$ the integer $\nu(I)$ can be computed with both
  outer vertices $S,Q$ on the open arc, or with either alone.
* For any fixed $U\in\Omega$ there is a point $X_*$ without an interior
  tangent disk whose gap in the accessible contacts of [L183](capchain.md)
  has odd $\nu$ at **every sufficiently small radius** $r$. The gaps
  shrink to $X_*$ and their endpoints touch a single disk of radius $r$.
  The prescriptions of L201 hold in every neighborhood of $X_*$.
* At the common disk center the same signed count can be read at
  every angular cut in $[\pi/2,2\pi)$. In particular some progression
  has its base through the center and both outer points on the gap at
  distances strictly above $\sqrt5 r$ from the center.

No identification with the rectangle integer $\mu$ is needed.
The argument also covers flat progressions, where the rays of the four
vertices need not surround an observer as in [L181 §3](midarc.md).

## 2. Angular estimates

Take $V=\gamma(p), R=\gamma(p+g)$, $0<g<1$, and
$$
 w=R-V,\quad S=V-e^{i\delta}w,\quad Q=R+e^{-i\delta}w,\qquad
                  -\pi/2<\delta<\pi/2 .
$$
Use the order $V,S,Q,R$ and lifts of L201 §2. Let $F(Z)$ be the real
increment of argument about $Z$ on the complementary arc $R$ to $V$.
Then $F(S)=F(Q)=\delta/2$. At an interior observer $O$ with $F(O)=c$
write $v=|V-O|, b=|R-O|, L=|w|$. Putting $O=0,R=b,V=ve^{ic}$ gives
$$
\begin{aligned}
 L^2&=v^2+b^2-2vb\cos c,\\
 |S-O|^2&=v^2+L^2+2\cos\delta\,(v^2-vb\cos c)-2vb\sin\delta\sin c .
\end{aligned}                                                     \tag{1}
$$
Exchange $v,b$ for $Q$. Thus at $c=\pi/2,3\pi/4,\pi$, respectively,
$$
 |S-O|^2>v^2+(v-b)^2,\qquad
 |S-O|^2>2v^2+b^2,\qquad
 |S-O|^2>v^2+(v+b)^2 .                                           \tag{2}
$$
Strictness uses $\cos\delta>0$. In units of $d(O)$ both outer distances
therefore exceed $1,\sqrt3,\sqrt5$, respectively.

For a contact $X$ start at $X$ and move along its inward radius to
the disk center. When $S=X$ or $Q=X$, $F$ starts below $\pi/4$
and cannot reach $\pi/2$ on this radius since $X$ stays nearest.
Along a further interior path to $O$ satisfying
$$
                           |Z-X|\le\sqrt3\,d(Z)                   \tag{3}
$$
we still have $F(O)<3\pi/4$ by (2).

## 3. A uniform exclusion along one earlier disk

Here we will use **only short forward spans**. Suppose $X$ is a
contact and $O_j\to X$ inside one fixed open interior disk $B(C,D)$
at $X$. Let $Y_j\to X$ be contacts whose centers can be joined to
$O_j$ as in (3) with $X$ replaced by $Y_j$. Then there are a common
$h_0>0$ and an index after which neither $S$ nor $Q$ can equal $Y_j$
at any selected hit with $0<g\le h_0$.

Otherwise take $j\to\infty$ and $g\to0$ along violations. The entire
forward span tends to $X$ by uniform continuity. For every point $T$
on that span the disk inequality gives
$$
 \frac{T-O_j}{|T-O_j|}\cdot \frac{C-O_j}{|C-O_j|}
       < \frac{|T-O_j|}{2|C-O_j|}=o(1)
$$
uniformly. Thus these directions lie in a single closed angular interval
of width at most $\pi+o(1)$. The forward argument increment about $O_j$
is at most that width, regardless of reversals. Since the full turn
is $2\pi$, we have $F(O_j)\ge\pi-o(1)$, contradicting §2.

## 4. Two outer clocks

Let $I=[A,B]$ be a proper positive contact arc. Use the negative degree
in $(p,-\delta)$ of L201 at a sufficiently small fixed gap. Denote the
readings restricted to $S\in I^\circ$, $Q\in I^\circ$ and both by
$\nu_S(I),\nu_Q(I),J(I)$. Let $E(X)$ count hits with $X$ strictly
between $S,Q$ in clock order, using the same sign. These are independent
of the small gap by L201 §3. As in L181 §1 we have
$$
 \nu_S(I)=J(I)+E(B),\qquad \nu_Q(I)=J(I)+E(A) .                 \tag{4}
$$
Indeed take the gap smaller than both complementary spans of $A,B$
so the middle arc cannot cross both ends.

Fix any contact $X$. Use the construction of L181 §4 to get neighboring
contacts $Y_j\ne X$ as in §3. Briefly, for shrinking radii $r_j$ choose
centers $O_j$ on the boundary of the allowed directions at $X$. Along
a converging subsequence of directions the late centers lie inside
one earlier disk. Perturb $O_j$ by less than $r_j/10$ to a center at
the same distance from $X$ but with smaller clearance. A nearest
contact $Y_j$ there differs from $X$ and satisfies (3) along the
segment to $O_j$, since $1.1/0.9<\sqrt3$.

Let $I_j$ be the short positive arc between $X,Y_j$ in whichever order
it runs. Choose a fixed small gap excluding both outer clocks at both
endpoints for all late $j$ and all smaller gaps by §3 and L201 §3.
At this fixed gap compactness keeps both outer clocks off $I_j$
altogether for large $j$, since they miss $X$. Hence the first three
readings in (4) vanish on $I_j$ by decreasing the gap. This proves
$E(X)=0$. In particular $J(I)=\nu_Q(I)=\nu_S(I)=\nu(I)$ for every $I$.

## 5. The nested gaps

Use $C_r$ as in L183 §1. On this set the arc integer vanishes between
sufficiently close contacts uniformly at fixed $r$. Indeed at a fixed
gap so short that all forward spans have diameter below $r$, the
compact set of selected $S$ clocks is disjoint from the compact set
of contact clocks in $C_r$ by L201 §3. The conclusion follows from
the positive separation if the set is nonempty, and is immediate
otherwise.

L183 §§1–2 give nested contact sets with vanishing complementary mesh
and each gap bounded by contacts of a common radius-$r$ disk. Apply
the finite summation and finite intersection argument of L183 §3
to $\nu$. Namely only finitely many gaps have nonzero value at each
radius. A fine finite net of contacts including the ends of all long
gaps gives the odd total as a sum over these gaps, and the same
calculation works inside any interval with ends in $C_r$. Thus for
any finite list of decreasing radii one can successively choose
nested odd closed gaps. Compactness gives a common point $X_*$ of
the finite unions of such closed gaps at all sufficiently small radii.

If $X_*$ were a contact it would be an endpoint for all small radii.
Choose a sequence of the common disk centers with directions from
$X_*$ converging. Once again one fixed earlier disk contains all late
centers. The other endpoints now satisfy §3 with constant paths.
The same fixed-gap argument as in §4 gives zero on the shrinking
arcs, a contradiction. Thus $X_*$ lies strictly in the unique gap
there at every small radius. These gaps are nested. Applying L201 §4
to them gives the local prescriptions.

## 6. Reading the count through the center

For the two contacts of a common disk with center $O$, let $D_\Gamma$
be signed distance, positive inside. On the full span interval
$0<g<1$ take the degree in $(p,-\delta,g)$ of
$$
            (D_\Gamma(S),D_\Gamma(Q),F(O)-c)                      \tag{5}
$$
with the L201 order and labels and $S,Q\in I^\circ$.
For $\pi/2\le c<2\pi$ this equals $\nu(I)$. Homotope the last output
to $h-g$ for a sufficiently small $h>0$. Its signs at the gap ends
agree by observer clearance. On the cut faces of either outer clock
both outputs are strictly negative by §2 and L201 §3. Square exclusion
clears both angular ends. On the remaining compact gap band the order
and labels persist. Eliminating the decreasing output gives the
negative two-dimensional degree, which is $J(I)$ by §4.

At $c=\pi$ the open base contains $O$, and (2) gives the distance
assertion. The proof does not use (5) at a sequence of observers
approaching a contact to infer uniform separation at the long-gap end.
That is precisely why §3 uses a short-span argument instead.
