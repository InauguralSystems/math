# Inscribed squares and repeated visits to circles

**Proof draft.** A sufficient condition for Jordan curves assembled from arcs. The general square peg problem remains open.

A simple arc leaving a point can wind many times around it. Its distance from that point can also reverse. We separate two questions. How much can the angle change as the arc first reaches larger circles? How much signed area can accumulate when it returns to circles already visited?

### Main theorem (L37)

Let $z:[0,1]\to\mathbb C$ be a Jordan arc starting at zero. Normalize its **squared radius** $r=|z|^2$ to have maximum one. Write $z(t)=\sqrt{r(t)}\,e^{2\pi i\phi(t)}$ for $t>0$, with a continuous lift in turns. Set
$$
 B(u)=\sup\{|\phi(s)-\phi(t)|:r(s)=r(t)\ge u\}.
$$
If the arc contains no nondegenerate square, it is Liouville regular under either hypothesis below.

1. For some $0\le a<1$, $B(u)=O(u^{-a})$ and $r^{1-a}$ has bounded variation.
2. The visit counts $\#r^{-1}(v)$ have a nonincreasing majorant in $L^2(0,1)$.

**Consequently a Jordan curve formed by finite cyclic concatenation of such arcs and Liouville regular arcs inscribes a square.** Each arm may use its own initial end, center and scale. There is no restriction on the order in which the curve visits the four vertices.

Here Liouville regularity means that the arc admits uniform approximation by $C^1$ embeddings whose signed primitives $\int y\,dx$ converge uniformly, after normalization. We specify the external results used for this step in §9.

### The single-visit case (L33)

If each circle is met once, parametrize the arm by $u=r(t)$. Then $B=0$, $r$ is increasing and the main theorem applies with $a=0$. The lift $f(u)$ in $\sqrt u\,e^{2\pi i f(u)}$ may reverse without restriction. The area calculation then reduces to controlling $uf(u)$ and $\int_0^u f(v)\,dv$.

For repeated visits we keep the angle at the **first** visit. Sections 1–7 estimate it using square exclusion. Section 8 pairs the remaining crossings in the signed integral. Section 9 finishes the theorem. Section 10 gives the tradeoff between angular spread and the number of full passages.

## 1. Moving oscillation to a larger radius

Assume square exclusion. Write $T(v)$ for the first hit of level $r=v$ and $g(v)=\phi(T(v))$. The function $g$ is measurable because $T$ is increasing. It can jump, but every cluster value at $v>0$ is attained at a visit to $v$, by compactness.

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
Since $x<y$ and $|a-b|<\sqrt{xy}$, the phases $p_X,p_Z,p_W$ in turns can be chosen continuously in $(-1,1)$. Indeed $Z/Y,W/Y$ have factors $1\mp iX/Y$ in the right half-plane. When $x+y=a+b$, the squared moduli of $Z,W$ are $a,b$ by expansion.

If (1) fails, restrict each of the first three times between its angular extremes. For each, subtract the fourth angle and its model phase from its angle. The ranges on its two end faces are strictly separated by more than one turn, so an integer lies strictly between them. Subtract these integers. The fourth residual $x+y-a-b$ has weak opposite signs at the ends of the fourth crossing. Poincaré–Miranda gives a simultaneous zero. Rotating by the fourth angle places the model square on the arc, impossible since $x<y$.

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

Each step loses at most four turns from the guaranteed minimum by (1). The final crossing lies between the original first hits of $1/4$ and $1$, where the lift is bounded. This proves (2) since $M<64N$.

## 3. Reducing to a short burst

Let $Q=Q(u)$ count the maximum number of full passages through $[0.65,0.85]$ in either direction, with disjoint time interiors, before or up to $T(1.01)$. Uniform continuity makes $Q$ finite. We will prove, for $D=O(1/u)$,
$$
            U=O_z\big(N^{5/2}+(1+D)N^{3/2}+(1+D)Q\big).         \tag{3}
$$
The assumption on $D$ will only be needed at the scales used in §7. If (2) bounds $U$ we are done. Otherwise $V=O_z(\sqrt N(D+N))$.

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
