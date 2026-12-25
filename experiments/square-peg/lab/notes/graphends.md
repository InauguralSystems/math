# A121 · Stromquist’s theorem at the two ends

Status: Proof draft

This checks the proposed calibration of [A81 / L104](route.md). The result for locally monotone curves is **Stromquist’s theorem**. Walter R. Stromquist, *Inscribed squares and square-like quadrilaterals in closed curves*, Mathematika 36 (1989), 187–197, Theorem 3, is cited with the local hypothesis in [Matschke, introduction](https://arxiv.org/pdf/1001.0186#page=1). No priority claim is made.

Let $p$ be a positive period-one traversal of a Jordan curve $\Gamma$, with interior $\Omega$ and $K=\overline\Omega$. A contact here is a positive geometric square
$$
                 U,P,Q\in\Gamma,\qquad R\in\Omega
$$
in the order $U,P,Q,R$. There is no chronological order requirement. At a boundary vertex $B$ lift the argument of $Z-B$ on $K\setminus\{B\}$. This space is a closed disk minus a boundary point up to homeomorphism, so a lift exists. Call $B$ good if the real arguments of the other three corners have range less than $\pi$. This says all three stay in their geometric right angle on a single sheet.

For $0<h<1$ use two different loops.

* For $S$ prescribe $U=p(t), P=p(t+1-h)$ and retain contacts good at both $U,P$.
* For $D$ prescribe $U=p(t), Q=p(t+h)$ and retain contacts bad at $P$.

The local claims below exclude selected contacts themselves. They do not need square exclusion. Only to compare the two loop counts with A81 will we assume there is no inscribed square in any order.

## 1. The two windings at a good side

Close the forward arc $UP$ by the segment $PU$. Write $k_Z$ for its winding at $Z=Q,R$. At $Q$ use the limit from $\Omega$. To see the limit and check its sign, let $e_B(V,W)$ be the lifted change from $V$ to $W$ about $B$ minus the principal change, in whole turns. Then
$$
                     k_Z=e_U(Z,P)+e_P(U,Z).                      \tag{1}
$$
This is [A117 (6)](phasevolume.md). Here is a direct argument.

For $Z$ interior let $a_U(Z,P),a_P(U,Z)$ denote the two lifted changes in radians. For the argument increment along the forward boundary arc about $Z$ one has
$$
        \Delta_Z(UP)=\pi+a_U(Z,P)+a_P(U,Z).
$$
Indeed this holds modulo $2\pi$ by the opposite rays $UP$ and $PU$. The integer ambiguity is constant on the connected space of distinct ordered boundary pairs and interior targets. Continuity of the lifted changes follows by joining preimages in a disk chart by straight segments and lifting along their images. Reverse the ordered pair and add. The two arc increments sum to $2\pi$, the lifted changes cancel and the two constants $\pi$ add to $2\pi$. The common integer ambiguity is therefore zero.

For either completed vertex the two principal changes sum to $-3\pi/4$ and the straight return contributes $-\pi/4$. This gives (1). For $Q$ move the target in from $\Omega$ and pass to the limit. The endpoint lifts are continuous there and the return misses $Q$. In particular the integer stabilizes. The complementary arc $PU$ closed by $UP$ has winding $1-k_Z$ with the same convention.

If both endpoints are good, all four defects in (1) vanish. Hence the two forward windings are zero, and the two complementary windings are one. This implication is all that is needed.

## 2. The side count at the long end

Let $C$ be the convex hull of the **short complementary arc** from $P$ to $U$. A selected contact forces
$$
                        Q\in C,\qquad R\in\operatorname{int} C.   \tag{2}
$$
The complementary winding at $R$ is nonzero. Any point outside or on the boundary of the hull, off the loop, sees the loop in a closed half-plane and has winding zero. This proves the strict inclusion. At $Q$, apply the same reasoning to the inward samples and use closedness. Here the distinction from the two strict targets in [L12 notes §3](../../traversal/L12_Notes.md) matters.

For every nonzero linear functional $x$, (2) and $Q-R=P-U$ imply
$$
            \max_C x-\min_C x > |x(P)-x(U)|.                    \tag{3}
$$
The strict inequality follows from the strict interior of just $R$. It fails as soon as the endpoints give both projection extremes of the short arc. In particular it fails on a graph traversed with increasing horizontal coordinate. No claim of a second graph point over the same abscissa is needed. Membership in a convex hull alone would not establish that claim.

## 3. The diagonal count at the short end

In a positively oriented orthonormal frame with $x(U)<x(Q)$, write $v=Q-P$. Then
$$
           U-P=iv,\qquad R-P=(1+i)v=i(Q-U).
$$
The three rays at $P$ go from $Q$ through $R$ to $U$ by two positive eighth-turns. The middle ray points strictly upward because $x(Q)-x(U)>0$. Their closed right angle therefore misses the downward vertical ray from $P$.

Suppose the three points $U,Q,R$ lie in a connected subset of $K\setminus\{P\}$ missing that downward ray. The continuous argument with values in $(-\pi/2,3\pi/2)$ on the slit plane agrees there with the disk lift up to **one common** multiple of $2\pi$. Its three values have range $\pi/2$. Thus $P$ is good.

Equivalently, in a graph chart a bad lift would have to cross the downward cut when moving counterclockwise from $Q$ to $U$. Since the two boundary rays cannot lie on the cut, this would give
$$
                           x(Q)<x(P)<x(U).
$$
This is the reversal in the proposed argument. The missing cut and its position are essential. A bound of less than a full turn on the range alone would still allow a bad range of $7\pi/4$.

## 4. Uniformity and the contradiction

Stromquist’s local condition says that near each time some linear functional of the traversal is strictly increasing. Rotate to use this as the horizontal direction. A smaller graph interval has a neighborhood where the only boundary is this graph. Indeed a closed subinterval separated in time from the remaining curve is separated from it in distance. In a sufficiently small open strip around the graph,
$$
                 a<x<b,\qquad |y-f(x)|<\eta ,
$$
the part of $K$ is the portion $y\ge f(x)$ by positive orientation. Removing a point $P$ of the graph leaves this portion connected, as is seen by subtracting $f(x)$ from $y$. It misses the downward ray at $P$.

If either exclusion failed for arbitrarily small $h$, pass to a subsequence of starting times with a limit. All four corners tend to the same point since the prescribed chord tends to zero. The whole short arc tends there too. In the graph chart of that point, for $S$ the complementary arc has its projection extremes at its ends. For $D$ the short forward arc has $x(U)<x(Q)$, and the three targets belong to the connected portion just described. Sections 2 and 3 give contradictions. This proves uniform exclusion for all sufficiently small $h>0$ on both loops, with no differentiability or slope bound.

Now assume no inscribed square. Each loop winds once in the ordered chord cylinder and can be moved independently to the support loop of A81. Along either compact homotopy a contact cannot collapse and $R$ cannot cross the boundary at a contact. The angle selections are locally constant there. Thus both counts in A81 are zero. This contradicts $S+D=1$ modulo two, proving Stromquist’s conclusion.

The only numbered parity input needed here is L104. Its odd-winding input is L83 or directly Hugelmeyer’s Lemma 1. Equation (1) and the width argument were included to make the local proof independent of the other records.

## 5. What remains at a general collapse

Under square exclusion at least one of the following two requirements holds **at every gap** for the corresponding loop.

* If $S$ is odd there is a complementary arc of prescribed time length $h$, satisfying (2) and (3).
* If $D$ is odd there is a diagonal contact of prescribed time length $h$ at which one of the ordered pairs $(Q,R),(R,U)$ has lifted change $\pi/4+2\pi m$ about $P$ with $m\ne0$. The magnitude is at least $7\pi/4$. Every path in the punctured disk joining this pair meets every ray outside its short geometric sector. In particular it meets every downward ray for a choice of horizontal axis with $x(U)<x(Q)$.

For the second assertion, if both changes were principal the three points would pass the test. A nonprincipal lift covers the complementary angular interval by continuity. As $h\to0$ the paths can be chosen of diameter tending uniformly to zero, by using chords in a fixed Jordan disk chart. Their open parts are interior since one endpoint is $R$. This is a local obstruction even though the angle test was defined on the whole disk.

An independent exclusion of the first requirement at one gap and of the second at another would suffice. The graph proof supplies both. General rough curves need not admit either of its local arguments. The [exact checker](../GRAPHENDS.md) distinguishes absence, cancellation and a change of loop across a square.
