# A94 · Counting right angles on each arm separately

Status: Proof draft

At two marked points the global quarter-turn test of [A93](limitmap.md) can be replaced by a parity test. The rotated curve may meet the original even at points completing a right angle with its fourth corner strictly inside. Contacts between different arms drop out of the parity.

## 1. A sufficient condition

Let $p$ be a positive Jordan traversal with trace $\Gamma$, bounded domain $\Omega$ and closed disk $K$. Mark two distinct points $A,B$ on it. For a directed side $P,Q$ use
$$
 D=P+i(Q-P),\qquad C=Q+i(Q-P),\qquad
 f(P,Q)=(\delta(D),\delta(C)),
$$
where $\delta$ is signed distance positive inside. Require that in each direction of the side $AB$ at least one added corner lie strictly outside $K$. A diameter always works.

At **each** mark take one arm, read away from the mark. In orthonormal coordinates there it must start as a graph over the positive horizontal ray, of Lipschitz constant at most $\sqrt2-1$. Require also that a short open negative horizontal ray be outside $K$. Equivalently for the graph condition, all forward secants of a short initial piece must lie within $22.5^\circ$ of the positive ray. No tangent is required. The two frames and the two arm choices are independent.

At a mark $A$ call $U,Q$ a contact if
$$
 U,Q\in\Gamma\setminus\{A\},\qquad
 U=A+i(Q-A),\qquad R=U+Q-A\in\Omega.                     \tag{1}
$$
Use the analogous definition at $B$.

**Square criterion.** If at neither mark can both moving points of a contact belong to the **same** open arm between the marks, the curve inscribes a square. More generally it suffices that the four same-arm degrees below be defined and have **even sum**. This includes the case of nonempty contact sets with cancellations.

For example, let $A=(0,0), B=(w,0)$ be diameter endpoints, with the two open arms strictly above and below the line. Then one graph arm at each endpoint suffices, since §4 supplies the exterior rays. Indeed every other point has $0<x<w$ by the diameter bound. At either end two rays on one arm make an angle strictly less than a right angle. The total aperture of the two arms together can exceed a right angle. Section 5 gives a test allowing repeated crossings of the line.

## 2. A local fact about one mark

Put the mark at 0 with its graph arm outgoing in positive traversal. Use direct coordinates with this graph $y=g(x)$ for $0\le x\le r$. If the chosen arm was incoming, reflect and reverse the traversal first. Write $\beta$ for the other local arm. Assume there is no square in any order.

For sufficiently small fixed $r>0$ there are points $Q$ on the punctured $\beta$ arbitrarily close to 0 for which
$$
       f(P,Q)\notin (0,\infty)^2
       \quad\text{for every }P=(x,g(x)),\quad 0\le x\le r.       \tag{2}
$$
To see this, extend $g$ by zero on the negative ray. As in [A92 §2](shear.md) the local disk lies above this extended graph, by a connected Jordan chart and positive orientation. Thus $-iP=(g(x),-x)$ is strictly exterior for $0<x\le r$, since $g(g(x))\ge-(\sqrt2-1)^2 x$. In particular $C(P,0)$ is exterior.

If (2) fails, every sufficiently near nonzero $Q$ on $\beta$ has a partner $P$ with both added corners interior. One may take $x>0$ by openness. All these partners tend to 0 as $Q\to0$ by the preceding exterior test and compactness of the graph segment. This is exactly the local input to A92 §2 and [A93 §§1–4](limitmap.md). For clarity, the subsequent steps use only this input, the exterior negative ray and absence of a square. First the entire local punctured disk satisfies $q>0,\ g(q)\le y<(\sqrt2-1)q$. The area comparison for the two graph maps gives A93 (2) for every preimage. Its application to a maximizer of $y-(\sqrt2-1)q$ with $q\ge s$ then contradicts maximality as $s\downarrow0$. No second mark or exclusion away from this neighborhood enters these steps.

In the original coordinates, (2) means that one can go from a pair $(A,Q)$ to a pair $(P,A)$ across the two short arms while missing the open positive quadrant. Indeed take $P$ fixed at the other end of the short graph segment. Move the first point along the segment with $Q$ held as in (2), then bring $Q$ to $A$ along its arm. On this second step $C$ stays exterior by continuity when the starting $Q$ is close enough. Both segment lengths may be made arbitrarily small. For an incoming graph reflect back, swap the two points and reverse the path. This swaps the two added corners and preserves the avoidance.

## 3. A signed formula for one exchange

Let $I$ be the open positive arc from $A$ to $B$ and $J$ the open positive arc from $B$ to $A$. For $S,T$ each equal to $I$ or $J$ let $d_A(S,T)$ be the integer degree at zero of
$$
             p(u)-A-i(p(q)-A),\qquad (u,q)\in S\times T,         \tag{3}
$$
restricted to $p(u)+p(q)-A\in\Omega$. The notation uses arcs also for their open time intervals. The orientation is **$u$ first**, with both times increasing along the positive traversal. Take the degree on an isolating neighborhood of the selected zeros, including the case of a whole continuum of contacts. In applying the criterion, if the fourth point itself hits the curve we have a square already.

Under the no-square hypothesis the only possible loss of compactness is at $U=Q=A$. Indeed a hit of $B$ is excluded by the assumption on $AB$, and the fourth point cannot reach $\Gamma$ at a noncollapsed limit. For the two same-arm counts require that the selected zeros stay away from the collapse. This is automatic if there are no same-arm contacts, or if at each mark each short individual arm has no two rays of equal positive radius differing by a quarter turn. The count $d_A(I,J)$ automatically stays away from collapse. For an outgoing graph this follows from $-iP$ exterior in §2. For an incoming graph the reflected argument exchanges $U,Q$ and $I,J$ together. We never need $d_A(J,I)$.

Write $k(A,B)$ for the integer of [A89 §1](crossarms.md) as the first endpoint moves from $A$ to $B$ along $I$ and the second from $B$ to $A$ along $J$, allowing pauses and avoiding collisions. We claim that
$$
          k(A,B)=d_A(I,I)+d_A(J,J)+2d_A(I,J).                   \tag{4}
$$
This uses the local hypotheses only at $A$.

Start by holding the first point at $A$ and moving the second along $J$ almost to $A$. Use the short path of §2, then complete the motion of the first point along $I$ with the second held at $A$. Choose the short path so close to $A$ that it omits no contacts in the three counted rectangles from the two long legs. This is possible by compactness. The initial and final pairs miss the closed positive quadrant. The ends of the short path miss the open quadrant and also the corresponding positive axis counted on their respective long legs, by the same choice.

Close each long leg to compute winding, using the complement of the open positive quadrant, with the origin removed. This set is contractible. The sum is $k(A,B)$ because the short path and the original closure also stay there. For the first leg count hits of the positive vertical ray, and for the last leg count hits of the positive horizontal ray. In each closure one can avoid the ray being counted, since its endpoints avoid that ray and it is a boundary ray of the quadrant.

* On the first leg $D=A+i(Q-A)$ hits $U$ with $C$ interior. Its contribution is $d_A(I,J)+d_A(J,J)$.
* On the last leg $C=A-i(U-A)$ hits $Q$ with $D$ interior. Its contribution is $d_A(I,I)+d_A(I,J)$.

Indeed an entry at the vertical ray counts negatively. The residual in time order $(q,u)$ has positive degree for entry, and switching to $(u,q)$ changes the sign. At the horizontal ray an entry counts positively and the time order is already $(u,q)$. Its residual $p(q)-A+i(p(u)-A)$ is (3) multiplied by $i$. These signed entry rules are the path calculation of [A90 §1](color.md). They hold for nonisolated hits by isolation and small perturbation as in [A60 §2](orders.md). On the compact legs simultaneous hits are excluded. The closures and cuts can be kept away from their respective counting rays throughout. This proves (4).

Interchanging $A,B$ exchanges $I,J$. Add (4) at both ends and use $k(A,B)+k(B,A)=W$ with $W$ odd from A89. Thus
$$
      \sum_{M\in\{A,B\}}\big(d_M(I,I)+d_M(J,J)\big)
                   \equiv 1\pmod 2                              \tag{5}
$$
under the no-square hypothesis. This proves the criterion. Only one of the two possible cross terms occurs at each mark, and it occurs twice with the same sign.

## 4. Support points and tilted rays

The short exterior ray in §1 may make any angle **strictly less** than $\pi/8$ with the negative horizontal ray. Indeed use it first as the negative axis. In this preliminary frame the forward secants make angles strictly and uniformly less than $\pi/4$ with the positive axis. Thus the graph has some Lipschitz bound $L'<1$. The exterior test for $-iP$ in §2 works unchanged with $L'$.

Suppose (2) fails. Existence of partners tending to the mark does not depend on the frame. Apply just the confinement in A92 §2, which needs only $L'<1$. The entire local punctured disk is then in $x>0,\ |y|\le L'x$ in this preliminary frame. This makes the **original** negative horizontal ray exterior. Return to the original graph of constant at most $\sqrt2-1$ to obtain the contradiction in §2.

Consequently **at a support point the ray condition can be dropped**. Let the inward normal to a supporting half-plane make unsigned angle $\theta$ with the chosen positive axis. Some radial secant of the graph is in that half-plane, so $\theta\le\pi/2+\pi/8$. In the strict case, tilt the positive axis toward the normal by less than $\pi/8$ to make the angle acute. Its opposite is exterior. In the equality case every radial secant must lie on the same bounding ray of the secant interval. The arm is straight. Choose this arm as the new positive axis and apply the strict case.

## 5. A cycle of marks and a strip test

There is also a direct geometric use of §2, with no isolation assumptions on contacts. Take any finite cycle of at least two distinct marks in positive order, each satisfying the local graph and ray hypotheses above. At each mark $A$ let $I_A$ be the open arc to the next mark and $J_A$ the open arc from the preceding one. Suppose neither of
$$
         f(P,A)\quad (P\in I_A),\qquad
         f(A,Q)\quad (Q\in J_A)                                  \tag{6}
$$
ever has **both** coordinates positive. The same holds at the remote ends by continuity. Only these directions are tested.

Then there is a square. Otherwise move from the pair $(A,\text{preceding mark})$ to $(\text{next mark},A)$, using (6) up to and after the short path of §2. Concatenate the motions at all the marks. Each clock goes once around the curve, and the two never coincide. This generator misses the open positive quadrant under $f$, so has winding zero, contrary to [A60](orders.md). It does not matter if one added corner is on the curve.

For instance take $A=(0,0), B=(w,0)$ with the trace in $[0,w]\times[-h_-,h_+]$, $w>0$ and $h_\pm\ge0$. On $I$ from $A$ to $B$ and $J$ from $B$ to $A$ suppose
$$
\begin{aligned}
    (x,y)\in I,\ y>0 &\ \Longrightarrow\ \min(x,w-x)\ge h_-,\\
    (x,y)\in J,\ y<0 &\ \Longrightarrow\ \min(x,w-x)\ge h_+.
\end{aligned}                                                    \tag{7}
$$
At $A$ the relevant added corners at the mark are $(y,-x)$ for $I$ and $(-y,x)$ for $J$. At $B$ they are $(w-y,x-w)$ for $I$ and $(w+y,w-x)$ for $J$. Each misses the open box by (7) or the sign of $y$. This establishes (6). With one graph arm at each endpoint, the curve therefore inscribes a square. The two endpoints are supported and no diameter hypothesis is needed here.

As an example with $w=10$ and $h_-=h_+=1$, take the successive vertices
$$
   (0,0),\ (2,-1),\ (4,1/2),\ (6,-1),\ (10,0),\ (5,1).
$$
The lower arc crosses the line twice in the middle. The strip test still applies, and the same argument allows arbitrary simple deformations there preserving (7), the box and disjointness of the open arms.

The [exact checker](../ARMDEGREE.md) computes the signed two-mark formula, including the doubled term. The argument gives no general way to find marks satisfying the local condition or to make the sum in (5) even on an arbitrary curve.
