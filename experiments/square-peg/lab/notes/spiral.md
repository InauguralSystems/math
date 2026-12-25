# A3 · A finite square test for a spiral with angular reversals

Status: Proof draft

This treats a class of arcs. It leaves the general Jordan curve problem open. The squared-radius and phase construction follows [Vamshi Jandhyala, Lemma 2.3, Theorem 1.5 and Lemma 15.1](https://hexagonmath.org/pdf/2612.02851v1) and [the repository’s spiral calculation](https://github.com/InauguralSystems/math/blob/main/experiments/square-peg/spiral/spiral.md). The preprint already treats every rectangle shape for monotone radii without an exponential upper bound at exact angular speed. Its Lemma 15.1 allows bounded angular errors and small relative radial errors in the infinite-tail setting. Here the goal is a finite test for squares, a size and count guarantee, and explicit tolerance for angular backtracking. No claim of priority or independent verification is made.

## Statement

Use turns for angles. Let $k$ be a positive multiple of eight. On a finite interval $[a,v]$ consider

$$
Z(t)=\sqrt{R(t)}\,\exp(2\pi i(t+\psi(t))),
$$

where $R>0$ and $\psi$ are continuous. Put $N=(v-a)/k$. Suppose a positive continuous nonincreasing reference function $F$ satisfies the following conditions.

- $F(a+300k)\le 0.9F(a)$.
- Some $b\ge a+300k$ satisfies $b+9000k<v$ and $F(b+9000k)\ge 0.9999F(b)$.
- $F(v)=0.9F(b)$.
- $|R(t)/F(t)-1|\le 1/(1000N)$ throughout $[a,v]$.
- $|\psi(t)-\psi(u)|\le k/8$ whenever $|t-u|\le605k$.

Then the image contains a square of side **greater than $1.2\sqrt{F(b)}$**. If $Z$ is injective it contains at least **$(k/2)^3$ distinct geometric squares** satisfying that bound. A similarity or reflection of the arc is allowed, with side lengths scaled accordingly.

The large constants simplify the sums below. In ordinary terms the test looks for a substantial drop in squared radius, a long stretch of nearly constant radius, then another drop. Neither drop needs to be smooth. The actual squared radius $R$ can oscillate about this profile.

## 1. Two finite differences with opposite signs

Change time by $t=ks$ and set $f(s)=F(ks)$, $A=a/k$, $B=b/k$, $V=v/k$, $L=B+3000$, and $\epsilon=10^{-4}$. Set $\eta=0.01/N$. Write $D_j(s)=f(s)-f(s+j)$.

Choose the last $x\in[A,B]$ with $f(x+300)=0.9f(x)$. The endpoint inequalities and continuity give this $x$. Every subinterval of $[x,V]$ of length at most 300 loses at most a tenth of its initial value. For starting points through $B$ this follows from the last equality and monotonicity. For later ones use $f(V)=0.9f(B)$. Consequently, over any span of at most 605 in this interval the final value is at least $0.9^3$ times the initial value.

We claim there are $p\in[x,L]$ and $q\in[L,V-605]$ with

$$
f(p)+f(p+605)>2f(p+300)+\eta f(x),\qquad
f(q)+f(q+605)<2f(q+302)-\eta f(B). \tag{1}
$$

**First inequality.** Otherwise $D_{300}(s)\le D_{300}(s+300)+D_5(s+600)+\eta f(x)$ throughout $[x,L]$. For each $u=x,x+300,x+600$ sum at unit steps from $u$ up to but excluding the first point $w\ge L$ on this grid. Cancellation gives

$$
\sum_{j=0}^{299} D_{300}(u+j)
\le \sum_{j=0}^{299}D_{300}(w+j)+(5+N\eta)f(x)
\le (300\epsilon+5.01)f(x).
$$

Indeed the $D_5$ terms telescope, there are at most $N$ summands, and all arguments of $f$ in the sum at $w$ lie in $[B,B+9000]$. Yet the assumed inequality at $x$ gives $f(x+300)-f(x+605)\ge (0.1-\eta) f(x)$. In the sum over all three blocks, each unit drop $D_1(x+j)$ for $300\le j<605$ occurs 300 times upon expanding $D_{300}$. The sum is thus at least $300(0.1-\eta)f(x)$, contradicting $3(300\epsilon+5.01)<300(0.1-\eta)$ since $N>9000$.

**Second inequality.** Otherwise

$$
D_{302}(s)-D_{302}(s+302)\ge D_1(s+604)-\eta f(B)
\quad(L\le s\le V-605).
$$

Take $u\in[L,L+1)$ such that $V-605-u$ is an integer. Sum in unit steps from $u$ through $V-605$, inclusive. The left side is at most $302\epsilon f(B)$ after cancellation and discarding the final nonpositive terms. The right side is at least $f(u+604)-f(V)-N\eta f(B)\ge(0.1-\epsilon-0.01)f(B)$. This contradicts $302\epsilon<0.1-\epsilon-0.01$.

## 2. Matching the four angles and radii

On the unit cube with coordinates $(\lambda,e_2,e_3,e_4)$ put

$$
s_1=(1-\lambda)p+\lambda(q+1-e_3),\quad
s_2=s_1+300+e_2,\quad s_3=s_1+604+e_3,\quad s_4=s_1+300+e_4 .
$$

The times lie in $[x,V]$ because $s_3$ interpolates between $p+604+e_3$ and $q+605$. Define $r_j=R(ks_j)/R(ks_1)$ and $G=1+r_3-r_2-r_4$. At $\lambda=0$ the middle times are at least $p+300$ and the last is at most $p+605$. At $\lambda=1$ the first time is at least $q$, the middle times are at most $q+302$, and the last is $q+605$. Monotonicity and (1) give $f(s_1)+f(s_3)-f(s_2)-f(s_4)>\eta f(x)$ on the first face and $<-\eta f(B)$ on the second. Replacing each $f(s_j)$ by $R(ks_j)$ changes the sum by at most $0.4\eta f(s_1)$, and $f(s_1)$ is at most $f(x)$ and $f(B)$ on the respective faces. Thus $G>0$ and $G<0$ there.

Normalize the first vertex to 1. With $y=(r_2-r_4)/2$ set

$$
C=-\sqrt{r_3-y^2}+iy,\qquad
P_2=\frac{1+C+i(1-C)}2,\quad P_3=C,\quad
P_4=\frac{1+C-i(1-C)}2 .
$$

We have $r_3\ge0.9^3(0.999/1.001)$. The two middle times differ by at most one, so their reference values differ by at most $0.1 f(s_1)$. Hence $|y|\le(0.1+0.002)/(2\cdot0.999)<0.052$, giving $\Re C<-0.85$. The points $P_2,C,P_4$ lie respectively in the upper, left and lower half-planes, so each has a continuous argument $h_j$ in turns in $(0,1)$. By direct expansion $|P_2|^2=(1+r_3)/2+y$ and $|P_4|^2=(1+r_3)/2-y$. When $G=0$ all three predicted squared radii equal the $r_j$.

Independently choose integers $k/4\le m_j<3k/4$ for $j=2,3,4$. Set

$$
H_j=k e_j+\psi(ks_j)-\psi(ks_1)-m_j-h_j .
$$

The phase hypothesis makes $H_j<0$ at $e_j=0$ and $H_j>0$ at $e_j=1$. The Poincaré–Miranda theorem gives a common zero of $(-G,H_2,H_3,H_4)$. Equivalently, subtract this vector from the cube coordinates and clamp each coordinate to $[0,1]$. Brouwer’s theorem gives a fixed point, strict face signs exclude the boundary, and an interior fixed point forces the vector to vanish.

Since $300k$ and $604k$ are integers, the actual relative angles now agree with the predicted ones modulo one turn. The radii agree too. Hence $Z(ks_j)/Z(ks_1)=P_j$ for $j=2,3,4$. The four points in this labeling form a counterclockwise square, with side

$$
\sqrt{R(ks_1)}\,\frac{|1-C|}{\sqrt2}
> \sqrt{0.999\cdot0.9F(b)}\,\frac{1.85}{\sqrt2}>1.2\sqrt{F(b)}.
$$

If $Z$ is injective, the geometric square determines its four times. Its earliest time fixes vertex 1, and counterclockwise geometric order determines the other labels. The times determine the fractions $e_j$, hence the integers $m_j$ via $H_j=0$. Distinct triples therefore give distinct squares. The time order itself need not be cyclic.

## 3. An infinite-tail consequence

Suppose $R=F$ decreases to zero with no exponential upper bound $F(t)\le Ce^{-ct}$ for $c,C>0$, and $\psi$ is bounded. After any starting time $a$, take $k$ sufficiently large for the phase bound and first drop. The long flat stretch must exist arbitrarily late. Otherwise iteration of $F(t+9000k)<0.9999F(t)$ and monotonicity give an exponential upper bound. Continuity gives the final drop. Thus every tail contains squares, with arbitrarily large finite counts for injective arms. Their sizes can tend to zero across different tails.

This also allows a continuous angular lift $\phi(u)\to+\infty$ with uniformly bounded backward excursions, meaning $\max_{a\le w\le u}\phi(w)-\phi(u)$ stays bounded. Use $t=\max_{a\le w\le u}\phi(w)+1-e^{-(u-a)}$ as a strictly increasing continuous clock. Then $\phi(u)-t$ is bounded, so the preceding result applies when squared radius is nonincreasing, tends to zero, and has no exponential upper bound in this clock.

The proof supplies no reason that an arbitrary Jordan curve should contain an arc meeting the finite test. In particular a large winding count alone does not supply the radial or angular estimates.
