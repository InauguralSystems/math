# A83 · One charged component over two buried arcs

Status: Proof draft

Use the three contact counts of [A81](route.md) on a positive Jordan traversal $p$ with no square in any order. A bad vertex cannot lie on a support line. On any class with two bad vertices the count on their mutual gap is zero by the support loop. If any count is nonzero, the remaining two are nonzero by the three-gap relation. These statements hold separately on specifying the bad vertices and their maximal open nonsupport arcs. The arc labels are locally constant on this set. Only finitely many occur on any compact truncation, where a limiting bad vertex is still bad.

We strengthen [A78](localize.md) by confining **both** projections of the same charged component. Moreover one of the two nonsupport arcs must have diameter **strictly larger** than $(\sqrt2-1)$ times the curve diameter.

## 1. Statement

Use one contributing class as above, fixing its chronological order if desired. The same proof allows any locally constant labels isolated on compact truncations. Write the three vertices as $B,V,X$ with
$$
           V=B+\lambda(X-B),\qquad \Im\lambda\ne0.
$$
Take $B,X$ to be the two bad vertices, so the directed gaps $BV$ and $XV$ have nonzero counts. Their directions can be reversed by replacing a gap by its complement. Assume $B$ stays in one open nonsupport arc $I$ and $X$ in one open nonsupport arc $J$. Take maximal such arcs. If the two arcs are distinct they have to be adjacent. Moreover there is **one charged component** of the observer map
$$
             (B,T)\longmapsto L=B+\lambda(T-B)
$$
with first projection contained in $I$ and second projection contained in $J$. In this statement $B,T$ range over boundary points and $L$ over the open Jordan interior $\Omega$. As in [A79](charged.md), charged means that projection to $L$ has nonzero degree on the component.

The same charge conclusion holds for general open arcs of lengths less than one when they are identical or have disjoint interiors with exactly one common endpoint.

## 2. Crossing an arc with just part of the wall forbidden

Write $I=(a,b)$ in real times, $b-a<1$. There is a path $(s,L)$ from the slice $a$ to the slice $b$ in the slab $a\le s\le b$ with
$$
         L\in\Omega,\qquad T=p(s)+(L-p(s))/\lambda
                          \notin p(\overline J)
$$
if and only if no charged component has the two stated containments.

Indeed in the real-clock tree of A78 §1 allow an edge to be crossed if its surface has **any** point with $T\notin p(\overline J)$. A short local crossing at that point is permitted. All intervening complementary regions are path connected, so a finite walk using such edges between complementary regions meeting the two slices gives a path. It can be trimmed after its last visit to $a$ before its first visit to $b$. If the slice subtrees meet there is already a common complementary region. Otherwise take the finite shortest chain between the two slice subtrees. If there is no path, some edge of this chain is forbidden everywhere. It separates the two slices and lies in neither subtree. As in A78 its entire projection in the first clock lies in $(a,b)$ and it descends to a charged component. Its second projection lies in $\overline J$, hence in $J$ by openness. Conversely any such path can be closed over the complementary arc to give a generator missing a doubly confined component, impossible by its nonzero degree.

## 3. An argument comparison using only the second arc

Suppose the path exists, trimmed so that it meets the end slices only at its endpoints. Extend its first clock to a circle map of degree one by returning over the complementary arc. Pull the truncated chronological simplex back in the $B$ time as in A78. On the contact set of this pullback use the integer
$$
                   K=\frac{\Delta_L(B,V)-A_T(B,X)}{2\pi}.
$$
Here the first increment is always along the forward arc from $B$ to $V$. The second is any continuous argument change from $B-T$ to $X-T$ chosen as follows. The two endpoint ratios are identical since $V-L=\lambda(X-T)$ and $B-L=\lambda(B-T)$.

If $I=J$, use the subarc from $B$ to $X$ inside the single clock interval, traversing backwards if necessary. It misses $T$. In the collapse limit $B,X$ approach the same time in this closed interval and $A_T$ tends uniformly to zero, since $T$ has positive clearance from the closed arc.

If $I,J$ are distinct and meet just at the endpoint $e$ of their closures, parametrize the trimmed path on $[0,1]$. Choose continuous real lifts
$$
   \theta(t)=\arg(p(s(t))-T(t)),\qquad
   \psi(t,r)=\arg(p(r)-T(t)),\quad (t,r)\in[0,1]\times\overline J .
$$
The first is defined since $L$ is interior. The rectangle for the second is contractible and its vectors are nonzero by the path condition. At the unique path endpoint $t_e$ with clock $e$ normalize $\psi(t_e,e)=\theta(t_e)$. Put $A_T=\psi(t,r_X)-\theta(t)$. At any collapse, the common time of $B,X$ must tend to $e$, hence $t\to t_e$ and $A_T\to0$ uniformly. Only this one comparison of branches is needed.

As the truncation width tends to zero, in the chronological order $B,V,X$ the increment $\Delta_L(B,V)$ tends to $2\pi$ at the $BV$ end and to zero at the other two. In the order $B,X,V$ it tends to zero only at the $VB$ end and to $2\pi$ at the other two. Thus in either order the integer $K$ isolates just the $BV$ count. If the class includes both orders, first choose one having nonzero $BV$ count. Compactness and the clearance of $L$ make these assertions uniform. For clarity, the comparison path is needed only on the pullback of the chosen contacts, where the $B$ clock is inside $I$. On each compact truncation the selected set stays away from the ends of the comparison path. Its end degrees before imposing $K$ are unchanged since the pulled-back clock has degree one, by the face homotopy of A78 §2. The selected part of the contact locus at the isolating value of $K$ is compact and relatively open. Boundary degree on this part makes the indicated face count zero. This contradicts the degree-one pullback of the nonzero $BV$ count.

For disjoint closed arcs there are no collapsing contact sequences, impossible for a nonzero gap count. The maximal nonsupport arcs are either equal, disjoint with disjoint closures, or adjacent at one support time since there are at least three supports. This proves the assertion. In fact only the $BV$ count was needed once both vertices were confined.

## 4. The three applications

In the terminology of A81 the allowed ordered choices and multipliers are
$$
\begin{array}{c|ccc|c|c}
 \text{bad vertices} & B&X&V&\lambda&\text{observer list}\\\hline
 P,Q&P&Q&U&i&B_-\\
 P,U&P&U&Q&-i&B_+\\
 U,Q&U&Q&P&(1-i)/2&T_+
\end{array}
$$
The signs in the last column are those of [A71](balance.md). The first two rows contribute to the diagonal test $D$ of A81. The third row contributes only on the sides.

If $I,J$ differ, the order at their shared endpoint fixes the angular sheet of the charged component. By A79 §3 a collapsing sequence exists. There is also a support time outside one closed arc and the other open one. Indeed take the far endpoint of $J$. It misses $\overline I$ since the arcs share just one endpoint. Thus the gap can collapse only to the end specified by the sheet. This gives zero for $I$ immediately before $J$ and one for the reverse order.

## 5. Strict diameter inequality for the actual contact family

Let $D_*=\operatorname{diam}\Gamma$. The nonzero count on the directed gap $BV$ gives a connected family of actual contacts spanning all gaps $BV$. Indeed the chosen contact set in the open clock cylinder is closed on compact gap bands and meets every winding-one loop by homotopy of the count. Use annular separation and nested compact-band limits as in [A68 §3](itinerary.md). Write $\alpha,\beta$ for the diameters of the images of $B,X$ along this family, and put $d=\max(\alpha,\beta)$. Then
$$
                   d>(\sqrt2-1)D_* .                               \tag{1}
$$

In fact the closure of the $V$ image contains **every support point**. Lift the $B$ clock into the interval $I=(a,b)$ and add the directed gap $BV$. The resulting real times form a connected set with infimum at most $b$ and supremum at least $a+1$. Their closure contains $[b,a+1]$, hence every support time modulo one.

Take two limiting configurations at opposite ends of a diameter of $\Gamma$, both of which are supported. Write $\Delta$ for second minus first. Since $V=B+\lambda(X-B)$,
$$
                D_*\le |1-\lambda|\alpha+|\lambda|\beta .              \tag{2}
$$
For the diagonal row this gives $d\ge D_*/\sqrt2$. For either side write $\lambda=\sigma i$, $\sigma=\pm1$. Then (2) gives $D_*\le\sqrt2\alpha+\beta\le(1+\sqrt2)d$. Equality all the way forces $\alpha=\beta=d$. Put $e=\Delta V/D_*$. Equality in the triangle inequality then requires
$$
    \Delta B=(1+\sigma i)d e/\sqrt2,\qquad \Delta X=-\sigma i d e.
$$
The fourth corner satisfies $R=V+X-B$, so
$$
                \Delta R=(1-\sigma i)(1+1/\sqrt2)d e,
                \qquad |\Delta R|=D_*.
$$
Both limiting $R$ points lie in $\overline\Omega$. At least one limiting triangle is noncollapsed, since otherwise $|\Delta B|=D_*$. For this triangle $R$ must be strictly interior by absence of a square. This is impossible for one end of a diameter of $\overline\Omega$, proving (1).

The support argument also gives an individual feasibility test at every specified support $V$. Either the support time belongs to both closed arcs, allowing a collapsed limit, or there must be a noncollapsed solution with $B,X$ in the respective **open** arcs, both vertices bad and $R$ strictly interior. Indeed in any noncollapsed limit, $R$ cannot lie on the boundary. The two bad labels persist by local constancy, so their vertices cannot reach a supporting endpoint of an arc.

The strictness uses the fourth corner on the actual spanning family. It is not a claim about the two projections of an arbitrary charged component in isolation. In particular, if all open nonsupport arcs have diameter at most $(\sqrt2-1)D_*$, every two-bad contribution vanishes. The same statement still permits a diagonal contribution with only $P$ bad.

For the twist $-1$ of [A80](formal.md), the $L$ row would need a single negative-sign side component over the nonsupport arcs of $C,D$ and one of these arcs would have to satisfy the strict size test. This does not identify the component with one particular surviving letter of A80 §6.

The [exact checker](../CONFINED.md) tests simultaneous containment, arc diameters and a finite necessary condition from the support points in §5. It neither excludes all one-bad classes nor proves the open parity equality of A81.
