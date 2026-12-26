# A133 · Making the observer a fourth boundary point

Status: Proof draft

Let $\Gamma$ be a Jordan curve. If it has **no inscribed square in any order**, choose a direction of traversal as below. Write $\gamma$ for the resulting period-one clock. For **every** prescribed forward gap $0<d<1$ there are four distinct points $P,S,Q,T$ of $\Gamma$ forming a proper right trapezoid. In positively oriented orthonormal coordinates they satisfy
$$
  P=(0,0),\qquad S=(s,0),\qquad Q=(s,s),\qquad T=(0,vs),
  \qquad 0<v<1.
$$
The missing square corner $R=(0,s)$ is strictly outside. We have
$$
    P=\gamma(p),\qquad Q=\gamma(q),\qquad T=\gamma(p+d),
    \qquad p<q<p+d .                                               \tag{1}
$$
The cyclic position of $S$ can be fixed as well. One connected family suffices for all $d$. There is no assertion that the four points occur in geometric order.

The turn from $Q-P$ to $T-Q$ in this ordered triple is strictly between $135^\circ$ and $180^\circ$. Indeed $T-Q=s(-1,v-1)$. In particular
$$
                  |PT|<s<|QT|<|PQ|=\sqrt2 s.                      \tag{2}
$$
One can instead prescribe any sufficiently small value of any one of the four lengths in (2), or a sufficiently small positive clock shift from $Q$ to $T$ varying continuously with $q$. Section 5 gives the precise quantifiers.

The two counts of [L104](route.md) can both be read on these proper trapezoids, summing over all cyclic orders before choosing the family. We give an independent check by stretching a square. The two computations also yield a **zero signed count** for trapezoids with $R$ strictly inside.

## 1. Two signed tables

For the count, use a **positive** traversal of period one, even when the direction eventually chosen for (1) is negative. Put $P=\gamma(p)$ and $T=\gamma(p+d)$ for now. For $0<v<1$ set
$$
       R=P+(T-P)/v,\qquad S=P-i(T-P)/v,\qquad Q=S+R-P .
$$
Use signed distance $\delta$ positive inside. Take the degree at zero in variables $(p,v)$ of
$$
                         (\delta(Q),\delta(S)).                   \tag{3}
$$
For an eligible root use the defect $e_B(U,V)$ of [L134](sight.md), the change of lifted argument from $U$ to $V$ about $B$ on the closed disk minus the pole, less its principal value, in turns. Put
$$
 \begin{aligned}
  a&=(e_T(P,S),e_T(S,Q)),\\
  c&=(e_P(S,Q),e_P(Q,T)),\\
  b&=(e_R(P,S),e_R(S,Q))\qquad (R\text{ exterior only}).
 \end{aligned}
$$
The consecutive principal increments at $T$ add to an angle less than $3\pi/4$. Those at $P$ and $R$ add to $\pi/2$. Thus the displayed pairs are locally constant. A zero pair means that the three lifted directions lie in an interval shorter than $\pi$.

Let $X_d(a,c)$ count entry of $S$ at $v=1$ with $Q$ inside, keeping the two indicated pairs and using increasing $p$. This is the signed side count of [L155](reflection.md) prescribing $T,P$ in this order. Changing the gap from $PT$ to $TP$ replaces $d$ by $1-d$ and translates the starting clock.

* If no square occurs on the prescribed loop $v=1$, the degree of (3) over **all** proper trapezoids with pairs $a,c$ is $-X_d(a,c)$. Here $R$ may even be on the boundary.
* Under global square exclusion put $X=X_d$, independent of $d$. The degree over the **strictly exterior** part with pairs $b,c$ is $-X(b,c)$. Hence for each $c$ the signed count with $R$ **strictly inside** is zero.

The first table retains the actual vertex $T$, the second the missing corner $R$. Summing out that first pair is essential to the subtraction. With $0=(0,0)$, the exterior degree at $b=c=0$ gives $S_{104}$ modulo two. Summing the exterior degrees at exactly one nonzero pair gives $D_{104}$ by L134. These projections can involve cancellations.

## 2. Stretching a square

At the prescribed gap the distance $|PT|$ has a positive minimum. Thus for small $v$ both free vertices escape every bounded set. At $v=1$ there is no common zero by the local hypothesis. All zeros are compactly contained in the cylinder.

Compute the degree of (3) by counting crossings of the positive horizontal ray on its oriented boundary. The preimage of the closed ray has $S$ on the curve and $Q$ in the closed disk. On this whole preimage the pairs $a,c$ are available, including at $v=1$. The bottom face is empty. The top face is traversed with **decreasing** $p$ in the orientation of $(p,v)$. This gives $-X_d(a,c)$.

For a precise reading with arbitrary contacts, partition the compact ray preimage by the pairs, using disk charts as in L134. Isolate the finitely many classes in disjoint open sets. A sufficiently small smooth perturbation of the two outputs can hit the ray only in these sets. Make it transverse to the origin and the open ray, also on the top face. The oriented inverse arcs give the signed ray count separately on each class. Stability of the degrees at the origin and of the scalar entry degrees at the top gives the stated identity on the original curve.

## 3. Sending the observer to the boundary

Assume global square exclusion for the rest of the proof. First work with a fixed interior point $O$. Take $P,S$ at independent positive clocks $p,u$. Compute $R=P+i(S-P)$ and $Q=S+i(S-P)$. Set $W=P+v(R-P)$ and use the signed degree
$$
      J=\deg_{p,u,v}(\delta(Q),W-O)
             \quad\text{with }R\text{ exterior and }0<v<1.
$$
Use the two labels $b,c$ of §1, replacing $T$ by $O$. We claim
$$
                           J(b,c)=X(b,c).                         \tag{4}
$$
Here are the signs in the observer comparison of L134.

**Exchange the two faces.** On $W=O$ retain the region $R$ in the closed exterior and $Q$ in the closed interior. Both labels persist. The signed degree with first output $\min(-\delta(R),\delta(Q))$ on this class is zero, by cutting this scalar off to a negative constant as in L134 §4. The two faces cannot meet. Thus $J$ equals the degree with $\delta(R)$ first and $Q$ interior.

**Change clocks.** In the latter calculation use free physical $S$ and outputs $(\delta(R),\delta(S),W-O)$ in $(p,S_x,S_y,v)$. Eliminating the second output in an inward Jordan collar uses column three and gives minus the preceding degree. Instead use physical $R$, a positive change of variables. Eliminating row one in column three gives positive sign. Swap the two remaining clocks to obtain
$$
        J=\deg_{r,p,v}(\delta(S),W-O),\qquad
        R=\gamma(r),\quad P=\gamma(p),\quad Q\text{ interior}.
$$
In this formula $S=P+i(P-R)$. Throughout the calculation signed distance can be homotoped to the inward collar coordinate near its zero. The two functions have matching signs. Eliminations thus hold by the product rule for local degrees on the compact selected sets.

**Replace $O$ in the last defect by $R$.** The difference $e_P(Q,O)-e_P(Q,R)$ is integral since the two rays at $P$ coincide. On each fixed nonzero difference the degree vanishes, even after retaining the other labels. This is the argument of L134 §3 over the integers. The pole $P$ is off the convex hull boundary. Split by its nonsupport arc and move $O$ to an extreme point outside the closure of that arc. If hits survived, $R$ would approach that extreme point with $P$ separated from it. The lifted difference along a short disk-chart path from $O$ to $R$ would tend to zero. Homotopy invariance on compact initial parts of the motion gives vanishing. The two groupings therefore give the same signed degrees.

**Close the arc.** Write $p=r+g$ with $0<g<1$. On the selected triangle locus the forward arc $RP$ followed by $W$ from $P$ to $R$ is a closed curve. At a sufficiently small gap cut all such curves have winding zero at $O$. At a cut near one they have winding one. This holds uniformly by smallness of the short arc and the chord.

Orient the locus $\delta(S)=0$ by placing this scalar first in $(r,g)$. On an oriented interval the signed degree of $W-O$ in interval coordinate followed by $v$ is the terminal winding minus the initial winding. Indeed attach the forward arc to the segment in each fiber. It misses $O$ and gives no zeros, and the two end circles have the indicated boundary orientations. Loops contribute zero. The upper gap face has the positive entry sign in $r$, since $\det D(\delta(S),g)$ in $(r,g)$ reads that sign. Thus the result is $X(b,c)$. For continuous data perturb just the scalar on an isolating neighborhood of the compact selected contacts in the band. The same end weights apply to the perturbed locus, with no change of degree. This proves (4).

**Move to $T$.** Homotope $O$ inside a closed Jordan disk chart to $\gamma(p+d)$, staying strictly interior up to the last parameter. Keep $R$ strictly exterior. At the endpoint the target differs from $P$ and cannot equal $R$ without an inscribed square. Therefore neither $v=0,1$ nor collapse can occur in the compact closure of the selected zeros, and the two pairs persist. Finally use physical $S$ again with outputs $(\delta(Q),\delta(S),W-T)$. Eliminating $\delta(S)$ gives $-J$ as above. Eliminating $W-T$ instead uses rows three and four and columns two and three, with positive sign since multiplication by $iv$ preserves plane orientation. The remaining degree is (3). This proves the exterior formula. Subtract after summing over the first pole to get the interior cancellation.

## 4. One family over the whole range of gaps

By L104 the sum of all $X$ is odd. Pick one exterior class $b,c$ of odd degree. If $S_{104}$ is odd take both zero. If $D_{104}$ is odd one can take exactly one nonzero. For any fixed gap the cyclic order of $P,S,Q,T$ gives a finite partition into compact classes. Choose an odd order. The order and the labels persist on every compact gap band in $(0,1)$ by homotopy invariance. Indeed $|PT|$ is bounded below on a band, which bounds $v$ away from zero since $s\le\operatorname{diam}\Gamma$. At $v=1$ there would be a square, and no two of the trapezoid vertices can coincide at a remaining root.

For this chosen order orient the traversal so that $P,Q,T$ occur in that order. If reversing, replace $d$ by $1-d$ and reverse the starting clock. This preserves oddness and gives (1). The signed formulas of Sections 1–3 always refer to the original positive orientation.

There is a connected family with these choices over **all** $0<d<1$. On each compact band some connected component of the compact selected zeros meets both ends. Otherwise the equality of components and quasicomponents in compact Hausdorff spaces gives a relatively clopen separation between the two end fibers. The degree on the part containing the initial fiber would be odd there and zero at the other end, impossible by isolation. A connecting continuum on a larger band has a connecting subcontinuum on each strictly smaller band. Otherwise separate the two end fibers in the restriction in the same way and attach the portions below and above it to the respective parts, disconnecting the larger continuum.

Take nested compact bands exhausting $(0,1)$. For each finite initial list choose nested connecting continua from the largest down. A diagonal subsequence of Hausdorff limits on each fixed band preserves compactness, connectedness, inclusion and both end conditions. Their increasing union is the required family. This needs no continuous choice of one root per gap.

## 5. What can be prescribed near zero

As $d\to0$ in (1), the arc from $P$ to $T$ shrinks uniformly, so $|PQ|$ and hence the entire trapezoid shrink. Every quantity in (2) is positive and continuous on the family. Each therefore takes every sufficiently small positive value. The same is true of the gaps $q-p$ and $p+d-q$, separately.

In particular choose one member of the family with $p+d-q>a_0>0$. For **any** continuous function $f$ of the clock with values in $(0,a_0]$, there is a member with
$$
                         T=\gamma(q+f(q)),\qquad p+d-q=f(q).
$$
The continuous difference of the two sides of the second equation takes both signs, since $\min f>0$. The argument can be restricted to a portion approaching the small end, using the same nested-continuum construction on $(0,d_0]$. Thus witnesses can be made uniformly small as $\max f$ tends to zero. In fact $s<|QT|$ already gives this last assertion.

There is also a global exclusion test. For **each** direction, it suffices to find a winding-one loop of ordered distinct pairs $P,T$ on which the directed arc from $P$ to $T$ never meets
$$
                    P+\lambda(1-i)(T-P),\qquad \lambda>1 .         \tag{5}
$$
Indeed transport (3) on the chosen order to the loop in the direction of (1), using the same compact homotopy in the ordered-pair cylinder. At a root $Q$ lies on this ray. In particular it suffices to bound distance from $P$ along the whole arc by $\sqrt2|PT|$ on such a loop. The loops may differ in the two directions. We have no construction of the required loops for general Jordan curves.

This strengthens the local alternative of [L147](sharparc.md) by forcing an actual trapezoid. [L148](exactleg.md) prescribes two lengths for a triple after moving its points. Here the metric prescriptions are separate and keep the four points. Neither result is used in the proof. The signed comparison uses the observer argument of L134. The odd input is L104, whose only numbered input is L83. L155 motivates the choice of observer and supplies the signed table notation.

## 6. Check at three gaps

The [checker](../CLOCKTRAP.md) measures one unit per polygon edge. On the six-vertex polygon of L154, write $g=6d$. All the following integers are signed in (3), except the side count which uses entry as in §1.
$$
  \begin{array}{c|r|rrr|r}
       g&\text{number of roots}&\text{outside}&\text{inside}&\text{total}&
              \text{side count}\\ \hline
     7/10 &10&-1&3&2&-2\\
     29/10 &1&-1&0&-1&1\\
     31/10 &3&0&-1&-1&1
  \end{array}
$$
At the first gap there are seven exterior roots. The nonzero total entries by $(a,c)$ are $+1$ at $((-1,0),0)$ and $+1$ at $(0,(0,-1))$. The independent side calculation gives $-1$ at each. The polygon has inscribed squares. The last two rows illustrate why a check of the total stretching identity cannot justify the interior cancellation without its hypothesis.
