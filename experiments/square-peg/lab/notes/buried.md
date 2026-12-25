# A87 · Both arms at the support separating two buried vertices

Status: Proof draft

When the right vertex and a nonprincipal acute vertex are bad and lie in different maximal nonsupport arcs, a nonzero count of [A81](route.md) on that class would force **each arm at their shared support to have no monotone projection on any prefix**. There are also quantitative bounds on all projections and on length. Section 7 gives separate restrictions at every prescribed gap even with only one nonprincipal vertex.

We first work out the $L$ row of [A80](formal.md), then give the other coefficients. The argument only uses the indicated class. A vertex with a nonprincipal opposite-arc increment is bad in the sense of A81. A vertex can also be bad through its directions to the interior corner alone.

## 1. Setup and consequences

Use a positive square-free Jordan traversal and the triangle $U,P,Q$ of A81, so
$$
 U=P+i(Q-P),\qquad R=U+Q-P\in\Omega .
$$
Suppose a class of contacts, clopen on compact gap bands and truncations as in A81, has nonzero $x,y$, has chronology $U,Q,P$, and has increment at $Q$ on the forward arc $P\to U$ equal to $7\pi/4$. Use the [A74 lifts](bridge.md) to check this for $L$ at $k=-1$. Indeed $c=-1$ gives $\beta_{QU}-\beta_{QP}=\pi-(5\pi/4-2\pi)=7\pi/4$. Suppose $Q,P$ are bad, in fixed **distinct** maximal nonsupport arcs. Then these arcs are adjacent by [A83](confined.md). Moreover the arc of $Q$ immediately precedes that of $P$. Use $x$ contacts with forward $UP$ gap tending to zero. Since $Q$ is between $U$ and $P$, all times collapse in the order $U,Q,P$. The common limit must lie in both closed arcs, hence is their shared endpoint, with $Q$ before $P$ there.

Write $s$ for this shared support time and $S$ for the corresponding point. Call the open arcs $J=(a,s)$ for $Q$ and $I=(s,b)$ for $P$. Write $\alpha$ for $I$ read forward and $\beta$ for $J$ read backward, both starting at $S$. The following hold without rectifiability.

* For every $U$ on $\alpha$ there are an earlier $P$ on $\alpha$ and a $Q$ on $\beta$ with $Q=P-i(U-P)$ strictly inside the convex hull of the subarc $\alpha[P,U]$. Both pieces of $\beta$ on either side of $Q$ meet the open segment $(P,U)$.
* For every $U$ on $\beta$ there are $X,Q$ on $\beta$ in the order $S,X,Q,U$, and a point $P$ on $\alpha$, with $X\in(P,U)$ and $Q=P-i(U-P)$. In particular $Q=U+\eta(1+i)(X-U)$ for some $\eta>1$.
* For either arm $\gamma$ and every open-arm endpoint $U$ the length and the total variation of every real linear projection $f$ on the closed prefix satisfy
$$
 \begin{aligned}
 \operatorname{length}\gamma[S,U]&>(1+\sqrt2)|U-S|,\\
 \operatorname{Var}_{\gamma[S,U]} f
 &\ge |f(-i(U-S))|+|f((1+i)(U-S))|.
 \end{aligned}                                                     \tag{1}
$$
In particular both arms have variation at least twice the endpoint displacement length in the direction perpendicular to that displacement.
* For each closed prefix of $\alpha$ of positive extent, its convex hull contains a positive initial part of $\beta$ strictly in its interior except for $S$. If $\alpha$ has a limiting direction at $S$, both arms have that same direction.

Thus the distinct-arc case is impossible for arms with separated limiting tangent cones, or if one arm has even a single prefix from $S$ to an open-arm point with length-to-chord ratio at most $1+\sqrt2$. **Neither arm admits even one monotone projection on any initial interval**, as shown in §5.

## 2. Why every endpoint is available

Take the $y$ count with $Q$ in $J$. It provides a connected family spanning all directed gaps $QU$ by the compact-band argument of [A68 §3](itinerary.md), replacing the gap by its complement if necessary. In the real lift from $Q\in(a,s)$, the projection to the time of $U$ contains $(s,a+1)$ since the forward gap has infimum zero and supremum one. In particular every $U\in I$ occurs. The chronology forces $s<P<U$ there. Similarly the $x$ count with $P$ in $I$ provides every $U$ on $J$. Then $U<Q<s$ in the positive clock.

For any such contact take the loop consisting of $P\to U$ followed by the segment from $U$ back to $P$. The latter contributes $\pi/4$ about $Q$. Thus the winding is one. The point $Q$ is strictly inside the convex hull of $P\to U$. A support point not on this arc or its chord is outside its winding-one region, by moving it slightly into the exterior supporting half-plane. In the applications $P,U$ lie in the open nonsupport arcs, so their entire chord lies strictly inside the global hull.

For $U$ on $I$, neither endpoint of $J$ lies on the arc or chord. On each of the two subarcs of $J$ going from $Q$ to a support, winding must change from one to zero. The subarc therefore meets the loop, necessarily in the open segment $(P,U)$ by injectivity. For $U$ on $J$ the same argument applies to the subarc from $Q$ to $S$, yielding $X$. This proves both incidence statements. Each crossing statement can also be read as a signed degree, by the difference in winding at the ends. No transverse crossings are required.

## 3. Both projection bounds

For $\alpha$ put $w=U-P$. By convexity, $f(Q)$ lies between the extreme values on $\alpha[P,U]$. Thus the variation on this subarc is at least
$$
      |f(Q-P)|+|f(U-Q)|=|f(-iw)|+|f((1+i)w)|.
$$
Its length strictly exceeds $|Q-P|+|U-Q|=(1+\sqrt2)|w|$. Indeed if the length is finite, for any point $Y$ of its convex hull the sum $|Y-P|+|U-Y|$ is at most that length by convexity. At an interior point $Q$ one can increase this sum strictly by perturbation, since the two directions are not collinear.

For $\beta$ use $w=U-X$. Then $U-Q=\eta(1+i)w$. The variation on $\beta[X,U]$ is at least
$$
  |f(w)-\eta f((1+i)w)|+|\eta f((1+i)w)|
   \ge |f(-iw)|+|f((1+i)w)|.
$$
The inequality is the triangle inequality or the monotonicity of $|a-tb|+|tb|$ for $t\ge0$. The length is at least
$$
       (|1-\eta-i\eta|+\sqrt2\eta)|w|>(1+\sqrt2)|w|.
$$

Repeat, using the new endpoint $P$ or $X$. The times decrease to $s$ in outward coordinates. Otherwise the successive displacements tend to zero at a positive time. On $\alpha$ this forces $Q$ on the opposite arm to collide there. On $\beta$ the intervening $Q$ tends to the same limit as $X,U$, forcing $P$ to collide there. Both contradict injectivity and the fixed arcs. Sum the variation bounds and use the triangle inequality, preserving the strict excess of the first length bound. This proves (1).

## 4. Nested hulls

For each fixed compact interval $[u_1,u_2]\subset I$, the contact degree with $U$ prescribed and $Q$ ranging over $J$ is the original signed $y$ degree, up to a common sign. Indeed choose the two endpoints of $J$ and $U$ as the three fixed clocks on the A81 support loop, allowing $U$ to be nonsupported. On the segment with $U$ fixed and $Q$ traversing $J$ these are precisely the contacts in the chosen class. On every other segment the $Q$ time lies outside $J$. The degree is unchanged by the loop homotopy. The zeros selected on this slab are compact by separation of $[u_1,u_2]$ from $\overline J$ and by label isolation. Some connected compact piece of them meets both ends by boundary degree, or the clopen partition argument of [A76 §2](rightloop.md).

Fix $u_2$ and send $u_1$ down to $s$. A contact at $u_1$ has $s<P<u_1$ in time, hence $Q\to S$. The possible $Q$ at $u_2$ lie a fixed positive clock distance from $s$ by compactness. Connectedness forces every sufficiently early point $Q$ on $\beta$ to occur on one of these crossings. It lies strictly in the convex hull of $\alpha[S,p(u_2)]$ by §2. A narrow convex sector about any limiting ray of $\alpha$ therefore contains a prefix of $\beta$.

## 5. No initial graph in any direction

In either recurrence let $T$ denote the earlier endpoint $P$ or $X$ and let $w=U-T$. Then
$$
                 Q=U-\eta(1+i)w,
$$
where $\eta=1$ on $\alpha$ and $\eta>1$ on $\beta$. In both cases $Q$ is in the convex hull of the subarc $[T,U]$. On $\alpha$ it is in the strict interior, and on $\beta$ it occurs at a strictly intermediate time.

Suppose, after a direct rotation and translation setting $S=0$, that the real coordinate $x$ is nondecreasing along a prefix of one of the arms. Write $w=d+ie$. Then $d\ge0$, and $x(Q)$ must lie between $x(T)$ and $x(U)$. On $\alpha$ this containment is strict by interiority. Thus
$$
                  0\le\eta(d-e)\le d.
$$
In particular $d>0$, since $d=0$ would force $e=0$. Also $e>0$, by strictness on $\alpha$ or $\eta>1$ on $\beta$. Therefore the functional $f(z)=\Im z-\Re z$ satisfies
$$
                  f(Q)=f(U)-2\eta e<f(U).
$$
Every positive-time $U$ in the prefix consequently fails to minimize $f$ on the prefix up to $U$. Hence $f$ has its unique minimum at $S$ on the whole prefix, so $f(U)>0$ throughout. But $f(U)-f(T)=e-d\le0$ for each recurrence step. Iterating down to $S$ gives $f(U)\le0$, a contradiction. Changing the projection sign covers a nonincreasing projection as well.

## 6. General coefficient version

Take the A83 setup with $V=B+\lambda(X-B)$ good, the other vertices bad in **distinct** maximal nonsupport arcs, and both gap counts at $V$ nonzero on a class of fixed chronological order. Require only that the argument change around $X$ along the arc joining $B,V$ avoiding $X$ is nonprincipal. It may have either sign. Label the two arms $\alpha$ for the one containing $B$ and $\beta$ for that containing $X$, both read away from their common support.

The time order in §2 can always be used, by reversing the clock for the argument if necessary. Indeed read $X$ before the support and $B$ after. The nonzero $BV$ count gives contacts with $V$ outside both arcs by the same gap projection. For instance the far endpoint of the $X$ arc is outside the closure of the $B$ arc. The order must then be $V,X,B$. Both gap projections in this auxiliary clock work since both gaps and their complements span $(0,1)$. No reflection of the physical square is needed.

In §2 use $X$ instead of $Q$, $V$ instead of $U$ and $B$ instead of $P$. The nonprincipal increment gives nonzero winding on closing by the chord. This proves the same hull containment and crossings. Section 4 uses the same slab argument in either orientation. Write
$$
                 h=1-1/\lambda.
$$
On either arm, for every endpoint $V$ there is an earlier $T$ and a witness $X$ satisfying
$$
               X=V-\eta h(V-T).
$$
On $\alpha$, $T=B$, $\eta=1$ and $X$ is strictly inside the hull of the subarc from $T$ to $V$. On $\beta$, $T$ is the first crossing used as in §2, $\eta>1$ and $X$ lies on that subarc strictly between the two times.

Consequently for $v=V-S$
$$
   \operatorname{length}\gamma[S,V]>(|1-h|+|h|)|v|,\qquad
   \operatorname{Var}_{\gamma[S,V]} f\ge |f((1-h)v)|+|f(hv)|.
$$
The proof in §3 needs only that $|1-th|+|th|$ increases strictly for $t\ge1$, by the strict triangle inequality since $h$ is nonreal.

When $B$ is the right vertex, $\lambda=\pm i$ and $h=1\pm i$. The no-graph proof applies, conjugating the picture for the minus sign. When $V$ is the right vertex, $\lambda=(1\pm i)/2$ and $h=\pm i$. Again neither arm permits a monotone projection on any prefix. To see this take $h=-i$ and suppose $x$ nondecreasing. Write $V-T=d+ie$. Then $0\le\eta e\le d$, forcing $d>0$. Also $y(X)=y(V)+\eta d>y(V)$ and $y(V)\ge y(T)$. Thus every positive-time point fails to maximize $y$ on its prefix. Iteration back to $S$ gives $y(V)\ge y(S)$, a contradiction. In both cases the length constant is $1+\sqrt2$.

When $X$ is the right vertex, $\lambda=1\pm i$, $h=(1\pm i)/2$ and the length constant is $\sqrt2$. Here only the hull and variation conclusions are asserted. For every negative chronological triangle with two bad vertices at least one of the two bad vertices meets the nonprincipal-angle requirement on a fixed angular label by [A61 §1](supportarc.md). Positive triangles with two bad vertices may be bad only through their lifts of the fourth vertex, in which case this argument supplies no restriction.

## 7. Same-arc and one-bad restrictions at every scale

Here the two nonsupport arcs need no longer differ. In fact only one nonprincipal *triangle* increment is needed. Take a fixed chronological class as in A81 with any nonzero three-gap count. Suppose its opposite-arc increment about $X$ is nonprincipal. Because the three counts sum to zero, at least one nonzero count is incident to $X$. Let that endpoint pair be $X,V$, and denote the third point by $B$. Choose the direction of time, reversing if necessary, so that $X,B,V$ occur in that order. The count works at every prescribed $XV$ gap in that clock by taking complements when needed.

For **every** prescribed gap $t\in(0,1)$ there is therefore an arc from $X$ to $V$ of that duration, with a strictly intermediate $B$, satisfying the following constraints.

* $X$ is strictly inside the convex hull of the terminal subarc $[B,V]$. Every line through $X$ meets $[B,V]$.
* No real linear projection onto a line is monotone on $[X,V]$.
* With the same $h$ as in §6 and $v=V-B$, one has
$$
  \operatorname{Var}_{[X,V]}f\ \ge\ 2|f((1-h)v)|+|f(hv)|,\qquad
  \operatorname{length}[X,V] >
       \left(1+\frac{2|1-h|}{|h|}\right)|V-X|.
$$

Indeed close $[B,V]$ by its chord to obtain nonzero winding around $X$. The line test follows from convexity and connectedness. The variation and length follow by applying §3 once to $[B,V]$ and adding the initial subarc $[X,B]$. The three possible constants are $1+\sqrt2$, $1+2\sqrt2$, and $3$ in the order of §6. For A80's $L$ row one can always choose the physical $X=Q$, $V=U$, $B=P$ and use the positive clock. In that case the terminal argument sweeps $7\pi/4$ at $X$, and the length constant is $1+\sqrt2$. The earlier subarc runs between two bad vertices. When these vertices lie in one common nonsupport arc, the class can be refined by their linear order there. In any contributing refinement the forward $Q\to P$ portion stays inside that arc, as witnessed by a contact with $U$ beyond the closed arc. The terminal subarc may extend beyond the arc.

When the count on $BV$ is also nonzero one may instead prescribe the duration of the terminal subarc. In the two acute-$X$ cases that subarc has diameter strictly greater than $\sqrt2|V-B|$, since one of the two distances from the strict interior point $X$ to its endpoints is $\sqrt2|V-B|$. In particular, A80's $L$ row would require such a terminal subarc at every prescribed scale in addition to the separate $XV$ tests. These conditions do not exclude an arbitrary Jordan curve.

The [exact checker](../BURIED.md) computes the fixed-gap contact counts on polygons for both choices of interval and tests the bounds on representative contacts. The example includes an individual two-crossing configuration from §2. Its local count is zero. A finite list of such configurations does not give a family at all scales.
