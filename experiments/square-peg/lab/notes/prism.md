# A72 · Three contact counts on one strict diagonal component

Status: Proof draft

Suppose a positive Jordan traversal $p$ with boundary $\Gamma$ and interior $\Omega$ has no square in any order. For ordered diagonal endpoints $U=p(u)$ and $Q=p(q)$ put
$$
 P=P_+(u,q)=\tfrac12(1+i)U+\tfrac12(1-i)Q,\qquad R=P_-(u,q)=U+Q-P.
$$
Thus $U,P,Q,R$ are in positive geometric order. Use the open set of **strict diagonals** on which $P,R\in\Omega$. Denote its components by $H$ and write $H^*$ for the component with endpoints interchanged. As in [A71](balance.md), $H^*\ne H$. A path to the swapped pair followed by its transpose would wind oddly in the cylinder, contrary to [A67](observer.md) since the whole path lies in $T_+$.

We track the contact $P\in\Gamma$, $R\in\Omega$ by its incidence from $H$. Prescribe in turn the three directed time gaps
$$
                    x=UP,\qquad z=PQ,\qquad y=UQ .
$$
Here the letters name the three tests and do not require one particular chronological order. The count $x_H$ tests $Q$ entering $\Omega$ on the moving side $UP$. The count $z_H$ tests $U$ entering on the moving side $PQ$. The count $y_H$ tests $P$ entering on the moving diagonal $UQ$. All three use an inward collar for $P$, detailed below. The two side counts are the inside contributions of [A68](itinerary.md), with transposition for its negative sign.

## 1. A matched pair

There are signed integer identities
$$
 x_H+z_H+y_H=0,\qquad y_H+y_{H^*}=0,\qquad
            \sum_H x_H=W,\qquad \sum_H z_H=-W .                 \tag{1}
$$
The first equation holds separately for each chronological order $UPQ$ and $UQP$. Only finitely many components have a nonzero count. In particular one **fixed unordered pair** $\{H,H^*\}$ has odd sums in both side tests, of opposite signs. Indeed $W$ is odd by [A60](orders.md).

Interchange the names of the two components so $x_H$ is odd. There are two possibilities.

1. The other leg count $z_H$ is odd in the **same** component. Both tests put $P$ on the boundary in the limit.
2. The count $z_{H^*}$ is odd instead. Read on $H$ itself, these two sides are $UP$ and $RU$, with different limiting boundary vertices $P$ and $R$. Both diagonal counts $y_H,y_{H^*}$ are odd. In this case $H$ itself contains a connected family spanning the whole diagonal gap with the two interior corners at equal distance from the boundary.

Each odd count forces contacts in the closure of the indicated component in one fixed chronological order on every odd-winding loop for that test, and a connected family spanning every value of its prescribed gap. The remaining corner stays strictly interior at these contacts. No single connected set is asserted to span two different gaps.

## 2. The collar and the three-end relation

In a closed Jordan disk chart with boundary clock $p$, let $p_\epsilon$ trace the circle of radius $1-\epsilon$ and $\Omega_\epsilon$ its open interior in physical coordinates. In the three time variables $(u,b,q)$ solve
$$
                    p_\epsilon(b)-P_+(u,q)=0                    \tag{2}
$$
with $R\in\Omega$ and $(u,q)\in H$. At positive $\epsilon$ the latter is a component of an **open** set at each retained solution. Compute the degree at a fixed gap in the two variables
$$
\begin{array}{c|ccc}
  & x=b-u & z=q-b & y=q-u\\\hline
 \text{ordered variables} & (u,q)&(b,u)&(u,b)
\end{array}
$$
with gaps taken modulo one. Keep the chosen chronological order if specified.

On a compact band of prescribed gaps every solution for sufficiently small $\epsilon$ has all times separated and $R$ uniformly off $\Gamma$. Otherwise a limit at $\epsilon=0$ gives a collision, which forces total collapse, or a square. The same holds on the compact part of either chronological simplex with each successive gap at most $1-\eta$, for any fixed $0<\eta<1/3$. Indeed even total collapse of times on this closed simplex would require one successive gap equal to one.

Thus on any compact subinterval of sufficiently small **positive** collar widths the retained component and chronological labels isolate compact sets. Degree is constant as $\epsilon$ varies there or the gap varies in the band. This defines the eventual counts, without needing component separation at zero collar width. There are only finitely many contributing components by doing the three calculations at one fixed gap and one common positive width. There the strict pairs arising at retained zeros form a compact subset of the open strict locus.

Apply the boundary degree calculation of A60 §2 on the truncated chronological simplex times the starting circle. At the three faces where a successive gap equals $1-\eta$, the oriented variables are the starting time of that gap and the time of the third point, up to one common orientation sign. This follows by cycling the three chronological times, an even permutation. Some directed gaps in our table can be the **reverse** of that face's successive gap. On the face this just translates the starting time by a constant, leaving the two-variable orientation unchanged. A face with two gaps equal to $1-\eta$ is impossible and the zero-gap sides miss the solutions. Working on the isolated part of (2) for one $H$, the sum of the three face degrees vanishes. Equivalently take a sufficiently small smooth regular perturbation of the residual on that isolating neighborhood and count signed ends of the compact solution one-manifold. This proves the first identity in (1) separately in each order.

For $x$ and $z$, solving the triangle equation for the missing boundary point multiplies (2) by a nonzero complex constant. With the variable order in the table these are positive entry counts as in A60 §2. They agree with A68 even for nonregular hits. In fact perturb the pushed loop in $(s,P)$ into a finite crossing loop while keeping the displacement small compared with the clearance of the push. Each perturbed crossing counts the equation for the hit boundary time with its entry sign, by local Jordan charts. The labels and degrees persist by isolation on this fixed positive push. Thus the side sums are $W,-W$. For $y$ the equation tests $P_+(u,q)$ entering $\Omega_\epsilon$ with the same sign convention.

## 3. Swapping and cutting the diagonal

Pull the diagonal test back to any winding-one loop $(u,q)$ of diagonals. For small $\epsilon$ the targets never simultaneously meet $\partial\Omega_\epsilon$ and at either hit the other target has the same inside status for $\Omega_\epsilon$ as for $\Omega$. These properties hold uniformly over a compact homotopy to a fixed-gap loop. The degree for (2) in the loop parameter and $b$ is unchanged by this homotopy. The same reasoning applies to a side test with its two prescribed times varying on a loop, and a multiple covering multiplies the degree by its signed winding. Taking limits of solutions at vanishing collar widths gives the contacts described in §1. For each fixed label the set of candidates using $\overline H$, the given order and $R\in\Omega$ is closed on compact bands by the collision and square exclusions. Thus each nonzero count supplies a connected spanning family as in A68 §3.

Let $\delta_\epsilon$ denote signed distance to the collar curve, positive inside. On the loop the joint closed condition
$$
              \min(\delta_\epsilon(P),\delta_\epsilon(R))\ge0
$$
is a compact subset of the strict locus for the original domain. Its part belonging to $H$ is compact and relatively open. Count entries into this part by the scalar minimum at level zero. The total is zero on a circle. Formally one can isolate that compact part from all the others and keep the scalar map negative elsewhere. For example subtract a large positive constant outside a neighborhood and use a cutoff in the strictly negative region around the selected part. At a hit just one scalar coordinate vanishes. Its entry degree agrees with the two-variable contact degree, by straightening the collar locally or by a small finite crossing approximation. The $P$ entries count $y_H$. Swapping $u,q$ reads the $R$ entries as $y_{H^*}$ since the transposed loop still winds once. This proves the second identity of (1). It holds also on any one diagonal loop avoiding squares, with the second count taken on the transposed loop.

If $y_H\ne0$, choose a continuous function $\lambda$ into $(0,1)$ on the open diagonal cylinder. Write $\delta$ for signed distance to $\Gamma$. On every winding-one loop there must be a point in $H$ with
$$
            \delta(P)/(\delta(P)+\delta(R))=\lambda .
$$
Otherwise the part of the joint closed condition belonging to $H$ splits into two relatively clopen compact parts according to which side of the target the ratio lies on. For small $\epsilon$ all $P$ entries lie below and all $R$ entries above, by compactness and strict bounds on $\lambda$ along the loop. Counting entries on just the lower part gives $y_H=0$. The ratio level in $H$ is closed in the open cylinder since approaching a non-strict limit there would require a square. The annular crossing argument again yields a connected spanning family. In particular one may set $\lambda=1/2$.

## 4. A finite example

On the pentagon with vertices $(0,0),(8,1),(8,7),(5,3),(0,6)$ at half a lap, the [exact checker](../PRISM.md) finds six strict diagonal components. Two of them, related by transposition, have totals
$$
              (x,z,y)=(1,-1,1),\qquad (0,0,-1).
$$
All other totals vanish. Adding across the pair would lose the failure of the first identity in (1). Even the side winding is odd on this loop. Here the component test detects a square elsewhere on the polygon. For a square-free curve all of (1) would hold. The dichotomy in §1 still allows either matching of the two odd side tests.
