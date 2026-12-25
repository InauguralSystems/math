# L12 | One bit for the two ends of a chord traversal

**Research note · 25 December 2026.** The capped spiral admits a separating bit that survives small uniform perturbations. A polygon defeats every choice of two boundary markers. The general Jordan-curve claim remains open in this analysis. The proofs below use three finite calculations. They have not been formally verified.

## 1. The question

Let $\gamma$ traverse a simple closed plane curve counterclockwise once, with parameter in $\mathbb R/\mathbb Z$ and bounded complementary domain $\Omega$. For a directed boundary gap $0<g<1$, put

$$
P=\gamma(t),\quad Q=\gamma(t+g),\qquad
R=P+J(Q-P),\quad S=Q+J(Q-P),
$$

where $J$ rotates by $+90^\circ$. A chord is **eligible** when both $R$ and $S$ lie in $\Omega$. No condition is imposed on the segments. A **sweep** is a continuous path of eligible chords whose gap tends to 0 at one end and 1 at the other. The path can backtrack, and its base points need no limits.

A square-free Jordan curve would admit a sweep by the construction just before the outward perturbation in [Cole Hugelmeyer, *Inscribed Squares and Relation Avoiding Paths*, proof of Theorem 1, p. 6](https://arxiv.org/pdf/2301.01340#page=6). Excluding sweeps is sufficient for the square conclusion. We use only this direction.

Write $m=t+g/2\bmod 1$ for the midpoint **in forward boundary parameter**. The endpoints are at $m-g/2$ and $m+g/2$. Let $d$ be distance to the boundary taken positive inside, zero on it and negative outside. Define on the closed cylinder $X=S^1\times[0,1]$

$$
F(m,g)=\min\{d(R),d(S)\}.
$$

This function is continuous and vanishes along both ends. The eligible set is $\{F>0\}$.

## 2. Coupling the ends

**Lemma.** Suppose a continuous periodic $H:S^1\to(0,1)$ satisfies $F(m,H(m))\le0$ for every $m$. Then

$$
B(P,Q)=\mathbf 1_{\{g>H(m)\}}
$$

is constant on every connected eligible family. No sweep exists.

**Proof.** The continuous function $g-H(m)$ never vanishes on eligible chords. Its sign is constant on each connected subset. Compactness gives $0<\min H\le\max H<1$, so the sign is uniformly negative near gap 0 and positive near gap 1. This argument puts no restriction on the motion of $m$. $\square$

The bit records which side of a forbidden graph the chord occupies. Constructing that graph carries the geometric work. A strict inequality $F(m,H(m))<0$ gives a positive uniform margin. It allows the identity of the exterior corner to change along the graph.

## 3. Spiral test

In complex coordinates, set $w=5/2$, $c=11(1+i)/20$ and $U(s)=e^{-(1+iw)s}$. Start at the tip 0, follow $U$ from $s=\infty$ to 0, traverse the cap $z(u)=1+u(c-1)$ from $u=0$ to 1, then follow $cU$ from $s=0$ to $\infty$. Use normalized arclength. Put $v=\sqrt{1+w^2}$, $D=|1-c|$ and $L=v(1+|c|)+D<5.5$.

The radial twist $z\mapsto z\exp(-iw\log |z|)$ extends over zero and is an orientation-preserving homeomorphism. It takes both arms to rays. Its angular coordinate is $T(z)=\arg z-w\log|z|\bmod 2\pi$. On the cap,

$$
|z|^2 T'(u)=\Im c-w\big(\Re(c-1)+u|c-1|^2\big)\ge0.4125.
$$

The phase increases from 0 to $\phi=\pi/4-w\log |c|\in(1.41,1.42)$. The cap stays at radius at least $\Im c/D>0.77$. This proves simplicity and orientation. Interior points satisfy $0<T<\phi$, which also suffices below radius $0.77$.

### Two families with the same old observations

| Family | Directed chord $P\to Q$ | Gap $g$ |
|---|---|---|
| Through the tip, $s\ge1$ | $cU(s)\to U(s+2)$ | $v(|c|+e^{-2})e^{-s}/L$ |
| Across the cap, $s\ge0$ | $U(s)\to cU(s)$ | $1-v(1+|c|)e^{-s}/L$ |

These cover $(0,0.1645]$ and $[0.1293,1)$ respectively, with a small excess at each finite endpoint. For $z=Q/P$, write $a=R/P=1+i(z-1)$ and $b=S/P=z+i(z-1)$. Multiplying by $U(s)$ preserves phase and decreases radius. `Spiral_markers.py` verifies the interior phase and radius bounds at the initial values of $s$ for both families.

Close the forward arc by the segment $Q\to P$. Its windings about $R,S$ are $(0,0)$ in both families. Across the cap this follows from the doubled segment at $s=0$ and continuity. Through the tip, divide by $P$. The resulting loop consists of $U(r)$, $zU(r)$ and a segment from $z=U(2)/c$ to 1. The first arm has imaginary part at least $-0.75$ by $|\sin(wr)|\le wr$ up to $r=0.30$ and exponential decay thereafter. The other two pieces obey the bound since $|z|<0.18$. Both $a,b$ have imaginary part strictly below $-0.75$.

### A graph that separates every route

Interpolate these lifted $(m,H)$ knots linearly and extend with period 1.

$$
(0.250,0.500),\ (0.510,0.120),\ (0.565,0.100),\ (0.570,0.180),
(0.760,0.500),\ (1.125,0.750),\ (1.250,0.500).
$$

The knots were chosen experimentally. No optimality is claimed.

| Family at $g=0.15$ | $m$ | $H(m)$ | $B$ |
|---|---:|---:|---:|
| Through the tip | 0.947231 | 0.6282 | 0 |
| Across the cap | 0.553114 | 0.1043 | 1 |

Here $m=1-g|c|/(|c|+e^{-2})+g/2$ through the tip and $m=(1-g)/(1+|c|)+g/2$ across the cap. The two rows illustrate the distinction. The next calculation rules out a third route as well.

### Continuous certificate and perturbation bound

**Claim.** This same graph works strictly for every parametrized Jordan curve $\tilde\gamma$ with $\sup_t|\tilde\gamma(t)-\gamma(t)|\le1/200$. The bound uses the original coordinates and a matched boundary parameter. It places no derivative or length bound on the perturbation.

`Adaptive_separator.py` encloses the original spiral on an equally spaced mesh of $N=1024$ parameter values and constructs a polygon with vertex error $\rho\le10^{-6}$. It samples each graph segment so that both lifted endpoint parameters change by at most $1/N$ per step. There are 1,698 samples, counting shared knots twice.

At any graph point, the nearest sample on that segment costs at most $1/(2N)$ in each endpoint parameter. Rounding its two parameters to grid vertices costs at most another $1/(2N)$. With $\epsilon=1/200$, the endpoint errors are at most

$$
e=\epsilon+5.5/N+\rho.
$$

Since the linear blocks of each completion map have norms $1,\sqrt2$, each corner moves by at most $(1+\sqrt2)e<2.415e$. At any fixed boundary parameter, the polygon point and the perturbed boundary point are both within $b=\epsilon+5.5/(2N)+\rho$ of the nearest mesh vertex in parameter. For the polygon this follows by linear interpolation along its edge. The straight homotopy stays inside the same ball.

At **each** sample the script finds at least one completed corner of polygon winding zero whose distance to **every mesh vertex** exceeds

$$
2.415e+b=\frac{209504981}{6400000000}.
$$

Move that corner linearly to its actual location while deforming the polygon into the perturbed curve. The bounds prevent all boundary collisions. Winding remains zero, so the actual corner is exterior. Intermediate curves need not be simple. This proves strict exclusion over the entire graph and the stated neighborhood. $\square$

## 4. Can two boundary marks carry the bit?

On the spiral choose $A=z(0.08)$ and $B=z(0.75)$ on the cap. Ask whether the open forward arc contains both. To change this answer, a chord endpoint must coincide with one mark while the closed arc contains the other. We exclude every such transition, including simultaneous contacts.

The line $11x+9y=11$ supports the cap. On the arms the functional equals $e^{-s}(11\cos(ws)-9\sin(ws))$ and $e^{-s}(11\cos(ws)+1.1\sin(ws))$. Up to $s=0.30$ both are at most 11 by $0\le\sin(ws)\le ws$ and $e^s\ge1+s$. Later use $0.75\sqrt{202}<11$. Traversing the cap backwards sends both added corners strictly beyond the support line.

After removing backward cap chords there are six tests. For $P=A$, test $Q$ on either arm or on the cap at or past $B$. For $Q=B$, test $P$ on either arm or on the cap at or before $A$. The other two endpoint assignments require backward cap chords. `Spiral_markers.py` excludes all six across whole intervals of possible marks $u_A\in[0.078,0.082]$, $u_B\in[0.745,0.755]$. It uses the support line, unit disk and phase sector as necessary interior tests, with 546 interval boxes including parents.

To check the ends uniformly, distribute half a unit of mass uniformly over each marked interval, giving a nonatomic measure $\mu$. If an eligible arc meets both intervals in positive mass, it must contain both interiors in full. Cutting either interval while carrying a mark in the other would give an excluded transition. Thus its mass is at most $1/2$ or exactly 1. The same exclusion shows the two central marks are both carried exactly in the latter case. With $I$ the forward arc, define

$$
G=0.2g+0.8\mu(I).
$$

Eligible values are at most $0.6$ or at least $0.8$. At fixed $m$ the arcs are nested as $g$ increases. Hence $G$ is continuous, strictly increasing from 0 to 1, and $G=0.7$ defines a unique continuous graph by compactness and uniqueness. This also explains why marking two isolated points without controlling their neighborhoods would require care at gap one.

### Counterexample to every two-marker choice

For $r,h,a,b$, write $T(r,h,a,b)$ for the ordered list

$$
(r,a),(r,h),(h,r),(-h,r),(-r,h),(-r,-h),(-h,-r),(h,-r),(r,-h),(r,b).
$$

Concatenate $T(12,5,0,-2)$, the reversal of $T(11,5,2,-2)$, and $T(10,4,2,0)$, then close. `Marker_counterexample.py` checks simplicity, winding $+1$ about zero, and strict inclusion of the closed disk of radius 9 about zero.

For **every** first marker $A$, the calculation finds $C,D$ in cyclic order $A,C,D$ such that $C\to A$ and $A\to D$ are eligible. It splits each edge in half and uses fixed witnesses on each closed half-edge. The added corners lie in the radius-9 disk at both ends of the half-edge, hence throughout by affinity and convexity. The separation from $C$ to $D$ is at least 10 of the 60 mesh steps.

The open arcs $(C,A)$ and $(A,D)$ together cover the boundary except $A$. Any distinct second mark lies strictly in one of them. Move the endpoint at $A$ slightly in both directions. Strict eligibility persists and the other mark stays inside, while inclusion of $A$ changes. **Every two-marker choice changes value within some eligible family.**

As a positive control the same script certifies a strict constant graph $H=599/600$ with equal time per original edge. Between edge changes the completed corners move linearly. On each accepted subinterval one corner traces a segment disjoint from the boundary and has initial winding zero. The check takes 68 intervals including parents. The polygon also has the inscribed square $(\pm7,\pm7)$.

## 5. No single graph can be fixed in advance

Even with normalized arclength, fix any continuous $H$ with $M=\max H<1$. Use the rectangle $[-1,2]\times[0,2]$ oriented rightwards along its bottom. Replace the part $0\le x\le1$ by $(x,-f_N(x))$. The function is zero until $1/2$, then has $N$ equal triangular teeth of width $1/(2N)$ and height $1/(4\sqrt N)$, vanishing at their endpoints.

For $0<x\le1$, take $P=(0,0)$, $Q=(x,-f_N(x))$. Both added corners

$$
R=(f_N(x),x),\qquad S=(x+f_N(x),x-f_N(x))
$$

lie strictly inside the original rectangle. The gap increases continuously from the limit 0 to $L_N/(9+L_N)$, where $L_N=(1+\sqrt{1+N})/2$ is the replacement length. Choose $N$ large enough that the final gap exceeds $M$. This eligible family must cross the proposed graph, regardless of the parameter origin.

The polygons converge to the rectangle in Hausdorff distance. Their normalized arclength clocks put almost all their time on that small part of the boundary. This is consistent with the matched-parameter guarantee in Section 3. The quantifiers matter. We have shown that **for each preset graph there is a defeating curve**. A curve defeating every adaptive graph would require a different argument.

## 6. Exact point of failure in the general argument

There are two distinct questions about finding a separator.

### Any continuous sign with a strict margin

Let $K=\{F\ge0\}$ include chords with boundary contact and the two collapsed ends. A continuous real function on $X$ with opposite strict signs at the ends and all its zeros in $\{F<0\}$ exists **if and only if** no connected subset of $K$ joins the ends.

Necessity follows by continuity. For sufficiency, set $E_\eta=\{F>-\eta\}$ relative to $X$. If there are paths between the ends in $E_{1/n}$ for every $n$, a Hausdorff-convergent subsequence of their compact connected images gives a connected compact subset of $K$ meeting both ends. Here compactness follows from compactness of the space of nonempty compact subsets of $X$. A disconnected limit would split into two compact sets with disjoint neighborhoods that eventually separate each path. So for some $\eta>0$ no such path exists. The part of $E_\eta$ reachable from the bottom is relatively open and closed in $E_\eta$, by local path connectedness. It partitions $K$ into disjoint compact pieces $K_0,K_1$ containing the respective ends. The difference $\operatorname{dist}(\cdot,K_0)-\operatorname{dist}(\cdot,K_1)$ works.

### A strict graph

A continuous $H$ satisfying $F(m,H(m))<0$ exists **if and only if** for some $\eta>0$ there is no route from gap 0 to gap 1 consisting of finitely many continuous paths in $E_\eta$ and downward jumps at fixed $m$. Both jump endpoints must be in $E_\eta$. No test is imposed on the skipped levels.

A strict graph has a uniform negative margin by compactness. For sufficiently small $\eta$, continuous runs cannot cross it and downward jumps cannot switch from below to above.

Conversely, assume no such route exists. Let $h(m)$ be the supremum of reachable levels at $m$ starting anywhere on the bottom. Uniform collars of both ends lie in $E_\eta$. Hence $h$ stays uniformly away from 0 and 1. It is lower semicontinuous since a reached point can move slightly horizontally in $E_\eta$. Average $h$ over $[m-r,m+r]$ periodically to obtain a continuous $H$. Choose $r$ much smaller than the collar widths and so small that every box of radius $2r$ in the maximum metric about a point of $K$ lies in $E_\eta$.

If $(m,H(m))\in K$, some $m'$ in this averaging interval has $h(m')>H(m)-r/2$. From a reachable point there above $H(m)-r/2$, jump down to that level and traverse the box. Every point of the averaging interval can now reach level $H(m)+r$, contradicting the average. Thus the graph is strict. $\square$

**The gap.** L12 requires one continuous path through strictly eligible chords. A weak connected set may include boundary contacts. The graph criterion additionally permits jumps. Neither relaxation is justified by the Jordan property in this analysis. For example, the abstract cylinder function

$$
F_*(m,g)=g(1-g)\left((g-1/2)^2-\tfrac1{16}\sin^2(\pi m)\right)
$$

has a weak connection at $m=0$, but no positive path can cross $g=1/2$. This example tests the logic of the reduction. It has no asserted realization by a Jordan curve. The next geometric question is whether a weak connection can be excluded, or whether a separator must be allowed to touch $F=0$.

## Reproduction

Unpack `L12_certificates.zip`. Run with Python 3.10 or later, assertions enabled, using only the standard library.

```sh
python3 Adaptive_separator.py
python3 Spiral_markers.py
python3 Marker_counterexample.py
```

The spiral scripts round interval bounds outward to multiples of $2^{-72}$ and bound the series remainders for elementary functions. The marker calculation tests sector membership by projection onto its bisector. The polygon tests use integers. The programs certify the finite inequalities. The arguments connecting them to continuous families are in this note.

Open `L12_explorer.html` offline with JavaScript enabled. Select the two families to compare them at 15%, then trace the separator. The colored map and geometry are sampled illustrations. The exclusion uses the independent bounds in Section 3.
