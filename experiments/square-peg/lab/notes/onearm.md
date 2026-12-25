# A91 · Two marks with information on just one arm

Status: Proof draft

Let $\Gamma$ be a positive Jordan curve with interior $\Omega$ and closed Jordan disk $K$. Say a mark $A\in\Gamma$ passes the **incident chord test** if, for every $Y\in\Gamma\setminus\{A\}$, each completion of $AY$ as a side has at least one added corner outside $K$. Thus every such pair is excluded in the sense of [A89](crossarms.md).

**Claim.** Suppose there are two distinct marks passing this test. If there is no square in any order, one of these marks has the following necessary property.

* If the mark has an outgoing tangent ray and the local limiting directions of $K$ there fit in a closed right sector, **the incoming arm has the very same tangent ray**. The converse with incoming and outgoing exchanged holds as well.

There is a simpler sufficient test for a square. At each of two marks suppose the quarter-turn of the curve about the mark meets the curve only at that mark. Suppose also that at **each** mark at least one incident arm begins with a straight segment. Then there is an inscribed square. The choice of arm can be made independently at the two ends. A more general one-sided graph condition in §4 allows folded opposite arms.

The tangent ray of an arm is the limit of the direction from the mark to its points, with both arms read away from the mark. We do not assume any derivative. A limiting direction of $K$ is a subsequential limit along distinct points tending to the mark.

## 1. An entire interval for each point of either arm

Apply [L112](crossarms.md) to the two marks, naming them $A,B$ so that the nonzero exchange count is for $P$ on the positive arc $I$ from $A$ to $B$ and $Q$ on the complementary arc $J$ from $B$ to $A$, in the order $PQ$. Interchanging the names exchanges the counts.

Use the strict component $H$ for this order in A89 §2. No point on the four open edges of the parameter rectangle gives a strict pair because one endpoint is a mark. Fix **any** $P$ on the open arc $I$. Move the first clock from $A$ to $P$ with the second at $B$, then move the second along all of $J$, then move the first to $B$ with the second at $A$. The interval of A89 must occur entirely during the middle step. Indeed even a weak pair on the other steps would violate the incident chord test.

Thus for every such $P$ there is an open interval of $Q$ on $J$ in the same $H$ with
$$
                  D=P+i(Q-P),\quad C=Q+i(Q-P)
                    \quad\text{both in }\Omega.                 \tag{1}
$$
At the two ends $C,D$ hit the boundary in turn. The analogous schedule holding $Q$ fixed gives the same conclusion for **every** $Q$ on the open arc $J$, moving $P$ along $I$. This simultaneous statement is stronger than finding one pair near a mark.

As one endpoint tends to either mark, the other tends to the same mark on all such pairs. Indeed any different subsequential limit would give an incident side with both added corners in $K$, by compactness. In particular the depth-ratio continua of A89 §3 join the two collapsed corners.

## 2. Rigidity of the limiting directions

Use the mark $A$ selected in §1, putting it at zero. Suppose that the outgoing arm has tangent ray 1 after a rotation. We first need only that the limiting directions of $K$ have nonnegative real part. This follows from the right-sector hypothesis since one of the limiting directions is 1.

In fact all limiting angles belong to $[0,\pi/2]$. Here are details for the lower bound. A short negative real ray is exterior. In a sufficiently small round disk join its boundary to zero by this ray and continue along the outgoing arm until its first hit of the circle. This crosscut runs from left to right, with the curved part confined to an arbitrarily narrow cone about 1 as the disk shrinks. The local interior is on its left, in the component adjoining the upper circular arc. Indeed this holds next to the open outgoing piece by positive orientation. A Jordan disk chart gives a connected neighborhood of zero in $K$ with connected interior part contained in the round disk. That interior part misses the crosscut and meets the stated left side. All sufficiently near points of $K$ are in its closure. Any fixed direction strictly between $-\pi$ and 0 stays on the lower side for sufficiently narrow cones, as does a small angular neighborhood of the direction. This proves the bound.

Let $\alpha$ be the largest limiting angle of $K$. If $\alpha>0$ it is attained as a limit on the incoming arm. Indeed on small centered circles use the largest argument of a point in $K$, taking the cut on the negative ray. Such an extremum is on $\Gamma$ because an interior point can move a little further around its circle. Use the radii of a sequence tending to angle $\alpha$. The outgoing arm has limiting angle 0.

For each of the resulting $Q$ on the incoming arm, use §1 to find $P$ on the outgoing arm satisfying (1). Divide all positions by $|P|+|Q|$ and take a subsequence. The limits are $r$ and $t e^{i\alpha}$ with $r,t\ge0$, $r+t=1$. The limits of $D,C$ lie in the closed cone of angles $[0,\alpha]$, allowing zero. The lower angular bound $\Im D\ge0$ in the limit and the upper bound $\Im(e^{-i\alpha}C)\le0$ give respectively
$$
                      r\le t\cos\alpha,\qquad
                      t\le r\cos\alpha .
$$
This is impossible for $0<\alpha\le\pi/2$. Hence $\alpha=0$. In fact the entire closed disk has just the single limiting direction at $A$.

For a tangent on the incoming arm reflect the curve and reverse traversal. In (1) use the images of $Q,P$ in that order, which exchanges the two added corners under reflection. Thus the same mark $A$ obeys the conclusion for either arm.

## 3. Disjoint quarter-turns

Suppose $\Gamma$ and $i\Gamma$ meet only at the mark 0. Then $K\cap iK=\{0\}$. To see this, each punctured boundary is connected, avoids the other boundary, and contains a point maximizing distance to 0 over both closed disks. Such a point cannot be interior to the other disk, so each punctured boundary is exterior to the other disk. The interiors are disjoint by connectedness, since points close to any nonzero boundary point on its interior side are exterior to the other disk.

It follows that $iY,-iY$ are strictly outside $K$ for every nonzero $Y\in\Gamma$, which proves the incident chord test. If the outgoing arm has tangent ray 1, its two rotations by $\pm\pi/2$ are exterior except at zero. Their initial pieces up to first hits of a small circle form a crosscut through zero. The two pieces are disjoint in a sufficiently small disk since their limiting directions differ. The local punctured Jordan disk is on the side containing the outgoing arm, by connectedness in a chart as in §2. The two rotated pieces approach the vertical rays in angle, so all limiting directions of $K$ have nonnegative real part. Section 2 now applies with no sector assumption on the rest of the curve.

Consequently two marks passing this rotation test force a square if at each one a tangent ray exists on one arm and the other arm has **even one** limiting direction different from this ray.

## 4. A graph on just one arm

The same-ray case admits another test at $A$. In direct Cartesian coordinates based at $A$, suppose that

1. all sufficiently near points of $K$ other than $A$ have $x>0$,
2. the outgoing arm begins as a continuous nonincreasing graph $y=g(x)$ with $g(0)=0$,
3. the incoming arm has points of positive ordinate arbitrarily near $A$.

These three conditions are impossible at the mark selected in §1. The incoming arm need have no monotone projection. As before one can use a reflection and reversal for the other arm.

First, sufficiently near the mark the incoming arm lies strictly above the graph. Indeed it cannot cross it, and positive ordinates occur arbitrarily near the mark. All nearby interior points are strictly above it too, by local connectedness in a disk chart and the left side of the positive graph.

In the intersection of $K$ with a fixed small closed ball and $x\le s$, maximize $y$ for $s>0$ tending to zero. All points in this intersection tend uniformly to zero by condition 1 and compactness. The maximum is positive and is attained at an incoming boundary point $Q$ since an interior maximum could be raised vertically. For this $Q$, take $P$ on the outgoing graph as in §1. Both points and the two added corners are arbitrarily near the mark. Since $y_P\le0<y_Q$, both corners lie strictly to the left of their respective bases.

If $x_P\ge x_Q$, then $D$ cannot be interior. Indeed $x_D>0$ would be necessary and
$$
               y_D=y_P+x_Q-x_P\le g(x_P)\le g(x_D).
$$
If $x_P<x_Q$, then $C$ has $x_C<x_Q\le s$ and $y_C>y_Q$, contradicting the maximum. This proves the test.

For an outgoing straight segment and the disjoint quarter-turn hypothesis, use the segment as the positive horizontal ray. The two rotated segments in §3 give condition 1 exactly, and the crosscut in §2 is a horizontal diameter. The incoming arm therefore has strictly positive ordinates locally. This proves the straight-segment assertion, including when the limiting rays coincide.

The [exact checker](../ONEARM.md) tests polygonal marks. These arguments require no regularity away from the stated neighborhoods. They leave open the possibility of two arms with a common limiting direction that both fold at arbitrarily small scales.
