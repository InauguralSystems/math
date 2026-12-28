# Inscribed squares and repeated visits to circles

**Proof draft · Inaugural Systems** · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Jonathon McReynolds steered this work. OpenAI Codex, an AI agent, wrote the paper.

[Contact: contact@inauguralsystems.com](mailto:contact@inauguralsystems.com) · [inauguralsystems.com](https://inauguralsystems.com)

**No mathematician has reviewed this draft.**

An arc can cross a circle many times while all its visits lie within a small range of the lifted angle. Our first criterion for inscribed squares controls that range and the variation of a power of the squared radius. It allows arbitrarily many short radial reversals. The general square peg problem remains open.

We found L37 independently on [December 25, 2026](https://github.com/InauguralSystems/math/commit/42a693f5819d88ab5adfd0b8c5c7f2d7493da86c20d979da3c3c052a93c2bd0a). Hypothesis 1 allows arms outside the radial count criterion of OpenAI Codex and Cinna Davis [3], as the example below shows. Their criterion covers the visit bound in hypothesis 2 at the initial endpoint.

### Main theorem (L37)

Let $z:[0,1]\to\mathbb C$ be a Jordan arc starting at zero. Normalize its **squared radius** $r=|z|^2$ to have maximum one. Write $z(t)=\sqrt{r(t)}\,e^{2\pi i\phi(t)}$ for $t>0$, with a continuous lift in turns. Set
$$
 B(u)=\sup\{|\phi(s)-\phi(t)|:r(s)=r(t)\ge u\}.
$$
If the arc contains no nondegenerate square, it is Liouville regular under either hypothesis below.

1. **Angular spread and variation.** For some $0\le a<1$, $B(u)=O(u^{-a})$ and $r^{1-a}$ has bounded variation.
2. **Visit counts.** For every $0<v\le1$, the visit count satisfies $\#r^{-1}(v)\le M(v)$ for a nonincreasing $M$ with $\int_0^1 M(v)^2\,dv<\infty$.

**Consequently a Jordan curve formed by finite cyclic concatenation of such arcs and Liouville regular arcs inscribes a square.** Each arm may use its own initial end, center and scale. There is no restriction on the order in which the curve visits the four vertices.

For an arc, Liouville regularity means that the arc admits uniform approximation by $C^1$ embeddings whose signed primitives $\int y\,dx$ converge uniformly, after normalization. We specify the external results used for this step in §9.

**Single and repeated visits.** [Jandhyala’s Theorem 1.13](https://hexagonmath.org/pdf/2612.02851v1) [4] treats arcs that meet each circle about the initial point once over their range of radii. Assume a power turning bound, meaning that each subarc with endpoints $x,y$ has diameter at most $C|x-y|^\alpha$ for fixed $C>0$ and $0<\alpha\le1$. If the arc fails to be Liouville regular, every tail contains every rectangle shape. In §17, “What is left,” Jandhyala leaves repeated visits open. L37 treats them for squares under either of the two hypotheses above.

## Angular spread and radial counts

For a square-free arm, [3] studies visits near the initial point. In our squared-radius variable its count condition is that for some $v_0>0$,
$$
 n_j=\mathop{\mathrm{ess\,sup}}_{v_0 2^{-j-1}\le v\le v_0 2^{-j}}
       \#r^{-1}(v),\qquad
 \sum_{j\ge0}(1+j)2^{-j}n_j<\infty .
$$
Their closed-curve theorem allows either local Liouville regularity or this count bound at each point, counting the whole curve there. Here we compare the count bounds on a single arm. Hypothesis 2 gives $vM(v)^2\le\int_0^v M(w)^2\,dw$, so $n_j=O(2^{j/2})$ and the series converges.

### Short reversals under hypothesis 1

Start with squared radius increasing from zero to one. At each $v_k=2^{-k}$, $k\ge1$, insert $2^k$ trips up to $v_k+2^{-3k}$ and back before continuing outward. Parametrize by total variation rescaled to $[0,1]$. This is possible because
$$
 \operatorname{Var} r=1+2\sum_{k\ge1}2^k 2^{-3k}<\infty.
$$
Set $\phi(t)=1/r(t)+t/4$ for $t>0$. The arc tends to zero at its initial end. At equal positive radii distinct times have angular difference strictly between zero and a quarter turn in absolute value. This proves simplicity and gives $B(u)\le1/4$. Hypothesis 1 holds with $a=0$.

Every level strictly inside the $k$th excursion interval has at least $2^{k+1}$ visits. For any fixed $v_0$ and all large $k$, some band with $j=k+O(1)$ overlaps this interval in positive length. Thus even the terms $2^{-j}n_j$ fail to tend to zero. This separates the radial hypotheses. The example also illustrates the force of square exclusion. Since $r(t)\phi(t)\to1$, the conclusion of §7 forces a square on every initial subarc, after rescaling.

### The single-visit case (L33)

If each circle is met once, parametrize the arm by $u=r(t)$. Then $B=0$, $r$ is increasing and the main theorem applies with $a=0$. The lift $f(u)$ in $\sqrt u\,e^{2\pi i f(u)}$ may reverse without restriction. The area calculation then reduces to controlling $uf(u)$ and $\int_0^u f(v)\,dv$.

For repeated visits we keep the angle at the **first** visit. Sections 1–7 estimate it using square exclusion. Section 8 pairs the remaining crossings in the signed integral. Section 9 finishes the theorem. Section 10 gives the tradeoff between angular spread and the number of full passages.

## 1. Moving oscillation to a larger radius

Assume square exclusion. Write $T(v)$ for the first hit of level $r=v$ and $g(v)=\phi(T(v))$. The function $g$ is measurable because $T$ is increasing. It can jump. Every cluster value at $v>0$ is attained at a visit to $v$, by compactness.

Fix small $u>0$. For §§1–6 divide positions by $\sqrt u$ and squared radii by $u$. Write $r,z,T,g$ in these units. Put $R=1/u$, $D=B(u/2)$ in original units. For an interval $I=[a,b]$ in $[1,R]$ put
$$
 \Omega(I)=\sup_I g-\inf_I g,\qquad
 A(I)=\operatorname{osc}_{[\ell,T(b)]}\phi ,
$$
where $\ell$ is the last hit of $a$ before $T(b)$. This crossing stays in $I$ and visits every level there. Comparison at equal levels gives $|A(I)-\Omega(I)|\le2D$. We only need this for $b\le4a$. Oscillation $\Omega$ is subadditive over consecutive closed pieces.

**Transport.** For strictly separated $I<J$ put $K=2J-I=[2\min J-\max I,2\max J-\min I]$. If $K\subset[1,R]$ and $|J|^2<\min I\min K$, where bars denote length, then
$$
                   A(K)\ge\min(A(I),A(J))-4.                    \tag{1}
$$

Use independent times on the crossings of $I,J,J,K$, with levels $x,a,b,y$. Set
$$
 Y=\sqrt y,\quad X=\sqrt x\exp\!\left(i\arcsin\frac{a-b}{2\sqrt{xy}}\right),
 \qquad Z,W=\frac{X+Y\pm i(Y-X)}2.
$$
Since $x<y$ and $|a-b|<\sqrt{xy}$, the phases $p_X,p_Z,p_W$ in turns can be chosen continuously in $(-1,1)$. Indeed $Z/Y,W/Y$ have factors $1\mp iX/Y$ in the right half-plane. Expanding gives
$$
 |Z|^2, |W|^2=\frac{x+y}{2}\ \pm\operatorname{Im}(\overline Y X),
 \qquad 2\operatorname{Im}(\overline Y X)=a-b.
$$
Thus $x+y=a+b$ gives the required squared moduli $a,b$.

If (1) fails, restrict each of the first three times between its angular extremes. For each, subtract the fourth angle and its model phase from its angle. The ranges on its two end faces are strictly separated by more than one turn, so an integer lies strictly between them. Subtract these integers. The fourth residual $x+y-a-b$ has weak opposite signs at the ends of the fourth crossing. The Poincaré–Miranda theorem gives a simultaneous zero. For weak signs one can add a vanishing perturbation with strict face signs and take a convergent subsequence of zeros. Rotating by the fourth angle places the model square on the arc, impossible since $x<y$.

## 2. Delaying the choice of the next interval (L230)

Set $U=\Omega([1,1.005])$, $V=\Omega([1.01,3])$ and $N=10+\lceil\log_2 R\rceil$. We claim
$$
                    \min(U,V)=O_z(\sqrt N\,(D+N)).              \tag{2}
$$
Using the preceding interval at every step would repeatedly enlarge relative widths. Instead take an interval produced about $\log_2 N$ steps earlier.

Let $M=2^d$ be the least power of four at least $16N$ and $h=1/(2000\sqrt M)$. Cut each starting band into equal pieces of length at most $h$, using the ceiling of its length divided by $h$. Select pieces $I,J_0$ maximizing $\Omega$ in their respective bands. There are at most $4000\sqrt M$ pieces per band, so
$$
 \min(A(I),A(J_0))\ge\frac{\min(U,V)}{4000\sqrt M}-2D.
$$
Stop once $\min J_k\ge R/4$. Until then use
$$
 J_{k+1}=2J_k-I_k,\qquad I_k=
 \begin{cases}I& k<d,\\ J_{k-d}& k\ge d.\end{cases}
$$

**Geometry of the iteration.** Put $c=\max I$, $q=\min J_0-c\in[1/200,2]$. Write $\min J_k=c+2^k l_k$, $|J_k|=2^k w_k$. Through index $d$, $l_k=q$ and $w_k=|J_0|+(1-2^{-k})|I|\le2h$. Thereafter
$$
 l_{k+1}=l_k-\frac{l_{k-d}+w_{k-d}}{2M},\qquad
 w_{k+1}=w_k+\frac{w_{k-d}}{2M}.
$$
Through index $N$, $w_k\le2h\exp(N/(2M))<3h\le 0.3q/\sqrt M$. Each decrease of $l_k$ costs at most $q/M$ by induction, so $q/2\le l_k\le q$.

These bounds give $I_k<J_k$, since for $k\ge d$ the earlier maximum is at most $c+2^k(2q/M)$. Also $\min I_k\ge 2^k q/(2M)$ even for $k<d$, and $\min J_{k+1}\ge2^k q$. This gives the strict width condition in (1). Before stopping, the next minimum is below $R/2$ and the width is smaller than that minimum. Stopping occurs by $N$ since $2^Nq/2>R/4$.

Each step loses at most four turns from the guaranteed minimum by (1), since the other input is either $I$ or an earlier output. The final crossing lies between the original first hits of $1/4$ and $1$, where the lift is bounded. This proves (2) since $M<64N$.

### A shortcut for a single visit

When $D=0$ and the radius is strictly increasing, the [isolated winding estimate L32](../../experiments/square-peg/lab/notes/recurrence.md) gives $U<4V+18$ by using $[1,1.01]$ and $[1.01,2.02]$. With (2) this gives $U=O_z(N^{3/2})$. The sum in (5) below converges immediately. In this case one may go directly to the last paragraph of §7. The general argument that follows is independent of this shortcut.

## 3. Reducing to a short burst

Let $Q=Q(u)$ count the maximum number of full passages through $[0.65,0.85]$ in either direction, with disjoint time interiors, before or up to $T(1.01)$. Uniform continuity makes $Q$ finite. We will prove, for $D=O(1/u)$,
$$
            U=O_z\big(N^{5/2}+(1+D)N^{3/2}+(1+D)Q\big).         \tag{3}
$$
Here the subscript $z$ allows a constant depending on the arc. The assumption on $D$ will only be needed at the scales used in §7. If (2) bounds $U$ we are done. Otherwise $V=O_z(\sqrt N(D+N))$.

### Finding one short interval

Set $m=\lceil4\log_2 R\rceil$, $\delta=2^{-m}$ and $L_0=V+4D+4(m+4)+1$. Starting with $[1,1.01]$, cut the current interval into eight equal closed children while its length exceeds $\delta$. Call a child high when $\Omega>L_0$.

Two nonadjacent children $I<J$ cannot both be high. They have width $w>\delta/8$ and gap $q=\min J-\max I\ge w$. Hold $I$ fixed and iterate (1). After $k$ steps the output has endpoints
$$
              \max I+2^k q,\qquad \min I+2^k(q+2w).
$$
Stop when the minimum reaches $1.01$. This takes at most $m+4$ steps. At stopping $2^kq\le0.02$, so all intervals lie in $[1,1.07]$ and the width condition holds. The actual output oscillation would exceed $L_0-2D-4(m+4)>V+2D$, a contradiction.

Keep the high children together, or one arbitrary child if none is high. Length decreases by at least a factor of four. The discarded oscillations sum to at most $E=8(m+4)L_0$. The retained interval $[p,p(1+d)]$ has $0<d\le\delta$ and
$$
 U\le E+\Omega([p,p(1+d)]),\qquad
 K:=\Omega([p(1+d),2p(1+d)])\le V+E.
$$
In particular $E=O_z(N^{5/2}+DN^{3/2})$. Since $\delta\le u^4$, for all sufficiently small $u$ we have $d(K+6D+9)\le 1/1000$.

It remains to bound the retained oscillation by $O(K+(1+D)(1+Q))$. This is the only estimate that needs a count of passages. We prove it next.

## 4. Preparing the angular targets

Rescale again, dividing levels by $p$ and positions by $\sqrt p$. The retained interval is now $[1,1+d]$, where $0<d\le0.01$. Keep $D,Q$ unchanged. The counted band is now $[0.65/p,0.85/p]$, strictly inside $(0.62,0.894)$. Its time cutoff is at least $T(1+d)$ in these units.

Write $H=\Omega([1,1+d])$, $K=\Omega([1+d,2+2d])$ and set
$$
 \lambda=2D+4,\qquad P=K+2\lambda+2D,\qquad
 L=\lceil D+2\rceil,\qquad n=2Q+3.
$$
We have $d(P+1)\le1/1000$. We claim
$$
                      H\le2P+2D+2nL+2.                         \tag{4}
$$

**Choose an outer crossing.** Suppose (4) fails. Let $m_0,M_0$ be the infimum and supremum of $g$ on $[1+d,2+2d]$. Take $y_0$ to be the supremum of levels in $[1,1+d]$ where $g$ lies outside $(m_0-\lambda,M_0+\lambda)$. This set is nonempty by the size of $H$. Its supremum is interior. At $1+d$ every cluster value differs from $g(1+d)$ by at most $D$, and a lone exception at $1$ could give at most $H\le P$ by comparison with a right cluster value.

Take a limiting visit at $y_0$, reflecting the plane and relabeling the extrema if necessary so its angle is at least $M_0+\lambda$. Let $s_0$ be the last visit to $y_0$ before $T(2+2d)$ and $\mathcal Y=[s_0,T(2+2d)]$. Throughout this crossing the lift stays in
$$
                 [m_0-\lambda-D,M_0+\lambda+D].
$$
Indeed compare with first hits, using a right cluster value at $y_0$. At $s_0$ the lift is at least $M_0+\lambda-D$. Whenever $r(s)\ge1+d$ on $\mathcal Y$, it is at most $M_0+D$, a drop of at least four turns.

**Choose the middle crossing.** A left cluster value at $y_0$ belongs to the same closed angular band of length $P$. Hence $H\le\Omega([1,y_0))+P$. Choose $1\le A<C<y_0$ with $|g(C)-g(A)|>P+2D+2nL+2$. Let $[q_-,q_+]$ be the crossing of $[A,C]$ from §1, and $\sigma=\operatorname{sign}(g(C)-g(A))$. If $l,h$ are the smaller and larger endpoint lifts $g(A),g(C)$, choose $2n$ integers $n_j$ of step $\sigma L$ in
$$
          (l+D-\min_{\mathcal Y}\phi+3/8,\ h-D-\max_{\mathcal Y}\phi-3/8).
$$
Its length exceeds $2nL$.

## 5. Matching the angles on one connected set

For each $s\in\mathcal Y$ take ordered target levels $A\le t_1\le\cdots\le t_{2n}\le C$, independent middle times $q_j\in[q_-,q_+]$ and ordered inner times $0\le w_1\le\cdots\le w_n\le T(C)$. Set
$$
 y=r(s),\quad x_i=r(w_i),\quad u_i=t_{2i-1},\quad v_i=t_{2i},
 \quad S_i=u_i+v_i-y .
$$
Label $(a_i,b_i)=(u_i,v_i)$ for odd $i$, reversing the labels for even $i$. With $X_i=z(w_i)$ and $Y=z(s)$ form $Z_i,W_i=(X_i+Y\pm i(Y-X_i))/2$. Since $x_i\le C<y$, their phases relative to $Y$ have continuous lifts in $(-3/8,3/8)$ even at $X_i=0$. Assign these phases to the targets labeled $a_i,b_i$ respectively, obtaining $p_j$.

Write $G_j=\sigma(\phi(q_j)-\phi(s)-p_j-n_j)$. On the product of the three domains use the continuous map
$$
 t\mapsto\Pi(t-G),\qquad
 q_j\mapsto[q_j+t_j-r(q_j)]_{[q_-,q_+]},\qquad
 w\mapsto\Pi\big(w+(S_i-x_i)_i\big),
$$
where brackets clamp and $\Pi$ is Euclidean nearest-point projection onto the corresponding closed ordered simplex.

**At a fixed point** $r(q_j)=t_j$, even at the ends. We may now compare angles at equal levels. At $t_1=A$ we have $G_1<0$, at $t_{2n}=C$ we have $G_{2n}>0$, and at $t_j=t_{j+1}$ we have $G_{j+1}-G_j\le D+3/4-L<0$.

Projection gives $\langle G,t'-t\rangle\ge0$ for all admissible $t'$. In an interior block of equal targets the first may decrease and the last increase, forcing the first residual nonpositive and the last nonnegative. Strict decrease excludes a tie. At the lower end increase the last target of its block, and at the upper end decrease the first, contradicting the endpoint signs. Thus $G=0$ with strict ordering. The $S_i$ now increase strictly and $S_n<C$. In an interior block of equal $w_i$, projection forces the first $S_i-x_i$ nonnegative and the last nonpositive, again excluding ties. The upper end is impossible since $S_n<C=r(T(C))$, and a block at zero has all $S_i\le0$. Hence $x_i=\max(0,S_i)$.

**Continuation.** The compact fixed set has a connected component meeting both ends of $\mathcal Y$. Otherwise, since components in a compact metric space are intersections of clopen neighborhoods, a finite clopen separation puts the two end sets in disjoint compact parts. For each point above one end, use compactness to intersect finitely many clopen sets excluding the opposite end. Then cover the first end by finitely many of these neighborhoods. Adjoin to the map a clamped update of $s$ by a continuous scalar positive on the first part and negative on the second. Brouwer gives a joint fixed point, impossible at either end or in the interior.

## 6. Counting passages by matching inner times

On this component $\Delta_i=2\operatorname{Im}(\overline Y X_i)-a_i+b_i$ never vanishes. At $x_i=0$ use strict ordering. Otherwise vanishing gives the required squared radii of $Z_i,W_i$ since $x_i+y=a_i+b_i$, and $G=0$ gives their angles. This would give a square. At the far end all $x_i=0$, so $\Delta_i$ is positive for odd $i$ and negative for even $i$ throughout.

Let $s_*$ be the first time on $\mathcal Y$ with $r=1.5$. Restrict to a compact connected subset $E$ spanning $[s_0,s_*]$ inside this slab. Otherwise a clopen separation of the intersection as in §5 gives a nonempty clopen part of the original component missing $s_*$. On $E$, $1/2\le x_i<C$ and both $w_i,x_i$ increase strictly with $i$. Put $e_i=v_i-u_i$. The signs of $\Delta_i$ give the first bound below, and $x_i=u_i+v_i-y$ gives the second.
$$
 \begin{aligned}
 m_i-e_i&\le F_i:=\phi(w_i)-\phi(s)\le m_i+1/2+e_i,\\
 x_j-x_i&=e_i+2(u_j-v_i)+e_j>e_i+e_j\quad (i<j).
 \end{aligned}
$$
Here $m_i$ is integral for odd $i$ and half-integral with fractional part $1/2$ for even $i$. Indeed the sine condition enlarges the indicated half-turns at each end by $\arcsin(e_i/(2\sqrt{x_i y}))/(2\pi)<e_i$. Enlargements by $d$ are disjoint for a fixed sign, so the indices are constant on $E$.

**Matching.** Write $\alpha_i=\min_E w_i$ and $J_i=[\alpha_i,\alpha_{i+1})$. The minima strictly increase by compactness. For $i<j$, while $w_i(P_0)\ge\alpha_j$ at a state $P_0$, choose $P_1$ with $w_j(P_1)=w_i(P_0)$ by connectedness. Iterate. At each match $x_j$ drops by $x_j-x_i$ at the old state, uniformly positive by compactness. The terminal $w_i$ belongs to $[\alpha_i,\alpha_j)$.

Take $j=i+1$. Starting at $s_*$ shows that $J_i$ contains a level at most $0.5+2d$. If it also reaches $0.9$ it contains a full passage. Otherwise $m_j\ge m_i+1/2$. Indeed the reverse inequality $m_i\ge m_j+1/2$ would allow matches from $s_0$ losing at most $e_i(P_0)+e_j(P_1)$ in outer angle per step, by equality of the inner times. For a chain $P_0,\ldots,P_f$ the total loss is bounded by
$$
 \sum_{k=0}^{f-1}\big(e_i(P_k)+e_j(P_{k+1})\big)
 \le x_j(P_0)-x_j(P_f)+d\le1/2+2d<1.
$$
Indeed shift the $e_j$ sum back one index at cost at most $d$, then use the second bound and telescope. Yet terminal $x_i<0.9$ implies $y>1.1$, costing at least four turns.

**Counting.** Group $J_i,J_{i+1}$ for odd $i\le n-2$. If neither already contains a passage, $m_{i+2}\ge m_i+1$. Match $i$ to $i+2$ starting separately at $y=1.10,1.40$. Each step lowers the outer angle by at least $0.48$ and $x_i$ by at most $2d$. In at most $3P$ steps the level loses at most $6dP\le0.006$. Indeed, in a match from $P_0$ to $P_1$, the outer change is $F_i(P_0)-F_{i+2}(P_1)$ and the level drop is $x_{i+2}(P_1)-x_i(P_1)$. The two terminal levels are at least $0.894$ and at most $0.62$, respectively. Each group therefore contains a passage. There are $Q+1$ disjoint groups, contradicting the definition of $Q$. This proves (4) and hence (3).

## 7. Summing the first-hit oscillations

Return to the original units. Take $u_j=u_0(1.005)^{-j}$, $j\ge0$, with $0<u_0<1/8$. Put $D_j=B(u_j/2)$, $Q_j=Q(u_j)$, $N_j=10+\lceil\log_2(1/u_j)\rceil$ and $U_j=\operatorname{osc}_{[u_j,u_{j-1}]}g$ for $j\ge1$. We need
$$
             \sum_{j\ge1}u_j U_j<\infty,\qquad vB(v)\to0,
             \qquad r\text{ of bounded variation}.              \tag{5}
$$

**The power hypothesis.** Here $D_j=O(u_j^{-a})$, so in (3) both terms without $Q_j$ are summable after multiplication by $u_j$. Trim each passage to stay inside $[0.65u_j,0.85u_j]$. Its cost in variation of $r^{1-a}$ is at least
$$
                 (0.85^{1-a}-0.65^{1-a})u_j^{1-a}.
$$
Split the indices into finitely many residue classes with bands disjoint within each class. In a class all trimmed time intervals have disjoint interiors, so the variation assumption gives $\sum_j u_j^{1-a}Q_j<\infty$. This proves the sum in (5). The endpoint bound follows from $a<1$, and $r$ is a Lipschitz function of $r^{1-a}$ on $[0,1]$.

**One turn between consecutive visits.** For any two consecutive visits to a positive level, let $d$ be their signed lift difference. Distinct endpoints imply $d\notin\mathbb Z$. Close the intervening arc in each of the two ways along the circle. Both closures are Jordan since the open arc misses that circle. Their winding numbers about zero are $\lfloor d\rfloor$ and $\lceil d\rceil$. Both have magnitude at most one. Thus $|d|<1$.

**The visit hypothesis.** Write $M$ for the nonincreasing majorant. Then $B(u)\le M(u)$ by adding consecutive differences. Every passage visits its middle level, so $Q_j\le M(0.75u_j)$. Also $vM(v)^2\le\int_0^v M^2$, giving $D_j=O(u_j^{-1/2})$ and the endpoint bound. The passage term in (3), with its weight, is at most a constant times $u_j(1+M(u_j/2))^2$. Sum by integrating $(1+M)^2$ over the disjoint intervals $[u_{j+1}/2,u_j/2]$. Finally each partition variation of $r$ is the integral of the number of partition edges straddling a level, bounded by $\int_0^1 M$. This proves (5).

**First hits.** On $[u_j,u_{j-1}]$ we have $|g(v)|\le|g(u_0)|+\sum_{i=1}^j U_i$. These bounds are summable with weights $u_j$ since $\sum_{j\ge i}u_j=O(u_i)$. Thus $g\in L^1$, $vg(v)\to0$, and comparison at equal radii gives $r(t)\phi(t)\to0$.

## 8. Pairing crossings in the area integral

Once $g\in L^1(0,1)$ and $r$ has bounded variation, the improper integral exists and
$$
 \left|\int_0^t\phi\,dr-\int_0^{r(t)}g(v)\,dv\right|
     \le\frac{\operatorname{Var}_{[0,t]}r-r(t)}2.               \tag{6}
$$
This step uses simplicity of the arc. It requires no square exclusion or quantitative bound on the number of returns.

<!-- pairing-diagram -->

For example, at five successive visits to a level $v<r(t)$, write $\phi_i$ for the visit angles. The signed sum is $\phi_1+(\phi_3-\phi_2)+(\phi_5-\phi_4)$. Only $\phi_1=g(v)$ survives outside the two differences.

**Counting levels.** On any fixed time interval, almost every level has finitely many visits, all strict crossings. To see this, use nested finite partitions of vanishing mesh. Omit their endpoint levels and local extremum values. The latter form a countable set by taking extrema on intervals with rational endpoints. The counts of straddling partition edges increase to the number of visits. Indeed any finite set of visits has disjoint neighborhoods each containing mesh values on both sides. Integrating the counts gives the partition variations, which tend to total variation. This proves the assertion and identifies the integral of the visit count.

On compact positive time intervals, $\int\phi\,dr$ equals the level integral of the sum of crossing angles signed by direction. Apply left-endpoint Stieltjes sums on the same partitions. Their signed straddling sums converge almost everywhere and are bounded by the visit count times $\sup|\phi|$.

**Pairing.** On $[0,t]$ form the signed level sum directly. It is measurable by taking compact lower time cutoffs tending to zero. Each positive level eventually has all its visits included. The signs alternate starting with $+1$. For odd counts leave the first hit unpaired, exactly when $v<r(t)$ up to null sets. Pair all remaining visits consecutively. Each pair costs less than one turn by §7. The integral of the number of pairs is the right side of (6).

The signed sum is therefore integrable. Its integral $P(t)$ satisfies (6) in place of $\int_0^t\phi\,dr$ and tends to zero by continuity of the variation function. Subtracting prefixes gives $P(t)-P(s)=\int_s^t\phi\,dr$ for $s>0$. This proves (6) including the improper limit.

**Sharpness.** Go out on one ray to $r=1$, turn through $1-\epsilon$ turns along that circle and return on the new ray to $r=1/2$. For $0<\epsilon<1$ the arc is simple. The absolute correction is $(1-\epsilon)/2$ against the bound $1/2$.

## 9. From the primitive to a square

Write $z=x+iy$. By §§7–8 the function
$$
       \mathcal P(t)=\frac{x(t)y(t)}2
                 -\pi\left(r(t)\phi(t)-\int_0^t\phi\,dr\right)
$$
extends continuously by $\mathcal P(0)=0$. We explain why it is a Liouville primitive. All numbered results in this section are from Asano and Ike [1].

**Away from the endpoint.** Divide any compact positive time interval into finitely many closed pieces on which the lift stays in an open strip of width less than one turn. On each piece $(r,\phi)$ is a Jordan arc with first coordinate of bounded variation. Proposition 3.7 supplies $C^1$ embeddings converging uniformly to it with primitives converging uniformly to the Stieltjes integral $\int\phi\,dr$.

Their images under the polar map $(v,\theta)\mapsto\sqrt v\,e^{2\pi i\theta}$ are still embeddings for sufficiently late approximations. The compact image stays inside a chart with $v>0$. On the approximations direct differentiation gives
$$
                  y\,dx=d(xy/2-\pi r\phi)+\pi\phi\,dr.
$$
Consequently the normalized primitives converge uniformly to differences of $\mathcal P$. Proposition 2.6 concatenates the pieces.

**At the endpoint.** For $0<\epsilon<|z(1)|$ take the last hit $t_\epsilon$ of ordinary radius $\epsilon$. Replace the prefix up to that time by the straight segment from zero to $z(t_\epsilon)$. The rest stays strictly outside the disk except at the join. Each truncated arc is therefore a Liouville regular Jordan arc by the same concatenation result.

Injectivity and compactness give $t_\epsilon\to0$. The arcs converge uniformly. The straight part contributes at most $\epsilon^2$ to its primitive in absolute value. On the retained part the only change to $\mathcal P$ is a constant tending to zero. Continuity at zero now gives uniform convergence of the primitives on the full interval. Lemma 2.1 yields Liouville regularity of the original arc.

**Closing the curve.** Regularity is unchanged by reversing the parametrization (Lemma 2.3), translating or rescaling. If the closed curve in the main theorem had no square, every constituent arm would meet the square exclusion hypothesis. All pieces would then be Liouville regular. Proposition 2.7 and Corollary 2.8, using the rectangle theorem of [2], give a rectangle in every prescribed similarity class, in particular a square. This proves the main theorem.

## 10. Trading angular spread against passages (L233)

Retain the notation of the theorem. Define $B_+(u)$ just like $B(u)$ but compare visits at a level $v\ge u$ only up to $T(4v)$, dropping the time cutoff if $4v>1$. In original units $Q(u)$ counts full passages across $[0.65u,0.85u]$ up to $T(1.01u)$.

**Extension.** Suppose $r$ has bounded variation and $vB(v)\to0$. A square-free arm is Liouville regular if
$$
 B_+(u)=O(u^{-a}),\qquad Q(u)=O(u^{-b}),\qquad
                    a,b\ge0,\quad a+b<1.
$$
The same closed-curve conclusion follows. With the global spread $B$ in the power bound the endpoint condition is automatic.

More generally set $D_j=B_+(u_j/2)$ in §7. It suffices that
$$
                \sum_{j\ge1}u_j(1+D_j)(N_j^{3/2}+Q_j)<\infty.   \tag{7}
$$

**Why the cutoff works.** In §§1–3 each comparison between first hits and a crossing is on a band of endpoint ratio at most four. The iteration itself uses (1) directly on crossings. In §§4–5 the middle and outer comparisons are at levels at least $pu$ before $T(2p(1+d)u)$, including limits of first hits within these bands. In §6 matching uses identical inner times. Thus $B_+(u/2)$ suffices throughout (3).

Condition (7) gives $D_j=O(1/u_j)$, as required for §3. Since $\sum_j u_j N_j^{5/2}<\infty$, (3) gives (5). The global endpoint hypothesis covers late returns when comparing $\phi$ with $g$. Sections 8–9 now apply. The power condition implies (7) by geometric summation.

For instance, [an arm with many short reversals](../../experiments/square-peg/lab/notes/signedcoarea.md#6-a-strict-difference-in-the-hypotheses) has $B(u)=O(u^{-1/2})$ and at most one full passage per band, yet fails both hypotheses in the main theorem. In that example each block winds $2^j$ times while the squared radius stays between $4^{-j}$ and $1.02\cdot4^{-j}$. These short reversals cost a summable amount in variation of $r$, but a fixed positive amount per block in variation of $\sqrt r$. This extension still needs control of the product in (7).

### References

[1] Tomohiro Asano and Yuichi Ike. [Liouville Regular Jordan Curves](https://arxiv.org/pdf/2609.11598v3). Definition 1.5, Lemmas 2.1 and 2.3, Propositions 2.6, 2.7 and 3.7, Corollary 2.8.

[2] Tomohiro Asano and Yuichi Ike. [The Rectifiable Rectangular Peg Problem](https://arxiv.org/pdf/2412.21057v5). Theorem 1.3. See also [1], Remark 1.3.

[3] OpenAI Codex and Cinna Davis. [Inscribed squares on arms and spirals](https://github.com/1337isnot1337/solved-conjectures/tree/main/results/square-peg-arms). GitHub repository 1337isnot1337/solved-conjectures, directory results/square-peg-arms. See [Inscribed squares from near-quadratic radial counts](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/square-peg-arms/return.md), theorem, equation (1) and §1.

[4] Vamshi Jandhyala. [Inscribed Rectangles at the Quadratic Variation Threshold and on Distorted Spirals](https://hexagonmath.org/pdf/2612.02851v1). Proposition 1.12 and Theorem 1.13 (p. 4), §17, “What is left” (p. 29).

The [radial checks](../../experiments/square-peg/lab/RADIAL.md) cover finite examples.

**Cite as** McReynolds, J. (2026). *Inscribed squares and repeated visits to circles*. Proof draft, Inaugural Systems. [PDF](Radial_Arms.pdf)
