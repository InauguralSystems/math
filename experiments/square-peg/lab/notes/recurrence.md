# A9 · An isolated burst of winding forces a square

Status: Proof draft

The proof constructs many ordered pairs of partial solutions **on a single connected set**, using the same outer squared radius for all pairs. Comparing different points of this set then controls the cumulative error even when the individual steps have very different lengths.

## Statement

Let $0<d\le 1/100$ and let $f:(0,2+2d]\to\mathbb R$ be continuous. Use squared radius $u$ and angles in turns. Put
$$
z(u)=\sqrt{u}\exp(2\pi i f(u)),\qquad z(0)=0,
$$
and write
$$
H=\operatorname{osc}_{[1,1+d]}f,\qquad
K=\operatorname{osc}_{[1+d,2+2d]}f .
$$
Here the oscillation is the maximum minus the minimum.

**Proposition.** If $H\ge 4K+18$, the arc contains a nondegenerate square.

There is no upper bound on $K$, no monotonicity hypothesis on $f$, and no assumption of a limiting angle at zero. Since $|z(u)|=\sqrt u$, the arc is continuous and injective including its endpoint. The result applies at any scale by replacing $f(u)$ by $f(su)$ with $s>0$ and scaling the plane by $1/\sqrt s$.

## 1. Preparing the angular levels

Assume $H\ge 4K+18$ and suppose the arc has no square. Let $m,M$ be the lower and upper extremes of $f$ on $[1+d,2+2d]$. Moving left from $1+d$, choose the first $y_0$ where $f$ equals $m-2$ or $M+2$. This exists since $H>K+4$. By reflection of the plane if necessary, take $f(y_0)=M+2$ with the extrema for the reflected lift. Then
$$
K_T=\operatorname{osc}_{[y_0,2+2d]} f\le K+4,\qquad
\operatorname{osc}_{[1,y_0]} f\ge H-K-4.
$$

Set $N=\lfloor K\rfloor+4$. Choose $1\le A<B<y_0$ such that the extremes $l,h$ of $f$ on $[A,B]$ are attained at its endpoints, in either order, and
$$
h-l>K_T+2N+3/4.
$$
Indeed $H-K-4\ge3K+14$ and $K_T+2N+3/4\le3K+12.75$. One can first trim a small interval ending at $y_0$, then use the two extremizers on the remainder. Let $\sigma=1$ if $f(B)>f(A)$ and $-1$ otherwise. With $l_T,h_T$ the extreme values on $[y_0,2+2d]$, choose $2N$ consecutive integers in
$$
[l-l_T+3/8,\ h-h_T-3/8].
$$
List them as $n_1,\ldots,n_{2N}$ with $n_{j+1}-n_j=\sigma$. The interval has length greater than $2N$.

## 2. A common connected set

Work on the compact prism
$$
A\le t_1\le\cdots\le t_{2N}\le B,\qquad y_0\le y\le 2+2d.
$$
In pair $i$ let $u_i=t_{2i-1}$ and $v_i=t_{2i}$. Give the two variables the labels $(a_i,b_i)=(u_i,v_i)$ for odd $i$ and $(a_i,b_i)=(v_i,u_i)$ for even $i$. Write
$$
x_i=\max(0,u_i+v_i-y),\qquad X_i=z(x_i),\qquad Y=z(y).
$$
The clipping at zero is used to start all pairs on the same face $y=2+2d$. It will not create a false square. Since $y\ge y_0>B$, we have $x_i<y$. Complete the diagonal by
$$
Z_i=\frac{X_i+Y+i(Y-X_i)}{2},\qquad
W_i=\frac{X_i+Y-i(Y-X_i)}{2}.
$$
The ratios $Z_i/Y$ and $W_i/Y$ have continuous arguments in turns $p_{Z_i},p_{W_i}$ strictly within $1/4$ of $1/8,-1/8$ respectively. Indeed the factors $1\mp i X_i/Y$ in these expressions lie in the open right half-plane. In particular every such phase is strictly between $-3/8$ and $3/8$. This holds also at $x_i=0$ since no lift of the angle of $X_i$ is needed.

Use $p_j=p_{Z_i}$ for the variable labeled $a_i$ and $p_j=p_{W_i}$ for the variable labeled $b_i$. Define
$$
G_j=\sigma\big(f(t_j)-f(y)-p_j-n_j\big),\qquad j=1,\ldots,2N.
$$
On the first face $t_1=A$ we have $G_1<0$, and on $t_{2N}=B$ we have $G_{2N}>0$, by the extreme values and the integer offsets. On $t_j=t_{j+1}$ we have
$$
G_{j+1}-G_j=-1+\sigma(p_j-p_{j+1})<0.
$$
Thus the negative vector field points strictly into the ordered simplex at each active face. All inequalities hold uniformly for the other variables. In particular any common zero has all $t_j$ strictly ordered.

There is a compact connected set of common zeros meeting both end faces in $y$. For detail, if no component met both, the compact zero set could be separated into two disjoint compact parts containing its respective end intersections. This uses the equality of components and quasicomponents in compact Hausdorff spaces. For each point at one end intersect finitely many clopen neighborhoods to miss the opposite end, then cover the first end by a finite union of these neighborhoods. Empty end intersections cause no difficulty. Choose a continuous scalar function equal to $-1$ on the first part together with the entire lower end face, and $+1$ on the other part together with the entire upper end face, using normalized distances to these disjoint compact sets. Adjoin it as a last coordinate to $G$. The resulting negative vector field points strictly inward on every face of the prism. Adding a sufficiently small positive multiple of it to the identity maps the prism into itself. Indeed for each affine face inequality, the field improves the inequality throughout a neighborhood of the face, and the remaining compact region has a positive margin. Brouwer's fixed point theorem now gives a joint zero, contrary to the scalar function being nonzero on the original zero set.

On this connected set define
$$
D_i=2\operatorname{Im}(\overline{Y}X_i)-a_i+b_i.
$$
If $x_i=0$ then $D_i=b_i-a_i\ne0$. If $x_i>0$ then $x_i+y=a_i+b_i$ and
$$
|Z_i|^2=(x_i+y)/2+\operatorname{Im}(\overline Y X_i),\qquad
|W_i|^2=(x_i+y)/2-\operatorname{Im}(\overline Y X_i).
$$
Thus $D_i=0$ would give $Z_i=z(a_i)$ and $W_i=z(b_i)$ by the angular equations. The diagonal has unequal endpoint radii, so this would be a nondegenerate square. Consequently $D_i$ never vanishes. At the upper end all $x_i=0$. It follows that $D_i>0$ throughout for odd $i$, and $D_i<0$ for even $i$.

Restrict to a compact connected subset $E$ spanning $y_0\le y\le 1.5$. To justify the restriction, intersect the preceding connected set with $\{y\le1.5\}$. If no component of the intersection joined $y=y_0$ to $y=1.5$, the same clopen separation would give a nonempty compact open-and-closed part of the intersection containing its lower end and missing $y=1.5$. That part is clopen in the original connected set since it is contained in $\{y<1.5\}$, a contradiction.

## 3. The angular indices

On $E$ all $x_i=u_i+v_i-y\ge1/2$. Define
$$
e_i=v_i-u_i>0,\qquad F_i=f(x_i)-f(y).
$$
The sign of $D_i$ implies that $\sin(2\pi F_i)$ is greater than $-e_i/(2\sqrt{x_i y})$ for odd $i$ and less than $e_i/(2\sqrt{x_i y})$ for even $i$. The angular allowance $\arcsin(e_i/(2\sqrt{x_i y}))/(2\pi)$ is less than $e_i$, since $x_i\ge1/2$, $y\ge1$ and $e_i\le d\le1/100$. The allowed half-turn intervals, enlarged by $d$ at each end, are disjoint for each fixed sign. Connectedness therefore gives constants $m_i$ with
$$
m_i-e_i\le F_i\le m_i+1/2+e_i,\quad
m_i\in\begin{cases}\mathbb Z&i\text{ odd},\\
\mathbb Z+1/2&i\text{ even}.
\end{cases}\tag{1}
$$
These are bounds on real lifts, with the actual allowance $e_i$ at each point.

For a state $p\in E$ denote its coordinates by $y(p),x_i(p),e_i(p)$. The simultaneous strict ordering gives, whenever $i<j$,
$$
g_{ij}(p)=x_j(p)-x_i(p)=e_i(p)+2(u_j(p)-v_i(p))+e_j(p)>e_i(p)+e_j(p).\tag{2}
$$
For a fixed pair $i,j$, the function $g_{ij}$ has positive minimum on $E$.

## 4. Advancing from one pair to another

Fix $i<j$. A step from $p$ to $p'$ means $x_j(p')=x_i(p)$. Then
$$
f(y(p'))-f(y(p))=F_i(p)-F_j(p'),\qquad
|y(p')-y(p)|\le2d.\tag{3}
$$
The last bound follows by subtracting the two sums of squared radii in $[2,2+2d]$. The $y$ values need not increase. The strictly decreasing quantity is $x_j$, and the drop is exactly $g_{ij}(p)$.

We first show that $m_i\ge m_j+1/2$ is impossible. Start at any $p_0\in E$ with $y(p_0)=y_0$. Choose $p_*\in E$ with $y(p_*)=1.5$. While $x_i(p)\ge x_j(p_*)$, a step is possible since $x_i(p)<x_j(p)\le x_j(p_0)$ along the iteration and the continuous projection $x_j(E)$ contains the interval between $x_j(p_*)$ and $x_j(p_0)$. The positive minimum in (2) guarantees termination at a state $p_L$. There
$$
x_i(p_L)<x_j(p_*)\le 0.5+2d,\qquad y(p_L)>1.5-2d\ge 1+d.
$$

By (1) and (3), each step loses at most $e_i(p)+e_j(p')$ in the value of $f(y)$. The important estimate uses (2) **at the same state**, with a single endpoint correction:
$$
\begin{aligned}
\sum_{k=0}^{L-1}\big(e_i(p_k)+e_j(p_{k+1})\big)
&=\sum_{k=0}^{L-1}\big(e_i(p_k)+e_j(p_k)\big)+e_j(p_L)-e_j(p_0)\\
&\le x_j(p_0)-x_j(p_L)+d\\
&\le 1/2+3d<2 .
\end{aligned}
$$
But $f(y(p_0))=M+2$ and $f(y(p_L))\le M$. This contradiction proves $m_i<m_j+1/2$.

Adjacent indices alternate between integer and strict half-integer. Therefore $m_{i+1}\ge m_i+1/2$ for every $i$, giving $m_N-m_1\ge (N-1)/2$.

## 5. The outer angular budget

Take $i=1,j=N$. Start afresh from $y=1.2$ and make two steps. Each is possible because at $y\in[1.18,1.22]$, $x_1\in[0.78,0.84]$ while $x_N(E)$ contains $[0.5+2d,\,1-d]$ by its two end values. By (3), all three states have $y\in[1.16,1.24]\subset[1+d,2+2d]$.

Now each step decreases $f(y)$ by at least
$$
(m_N-m_1)-1/2-2d\ge (N-2)/2-2d .
$$
The total decrease is at least $N-2-4d>K$ since $N=\lfloor K\rfloor+4$. This contradicts the definition of $K$ and proves the proposition.

## Scope

Only the classical Brouwer fixed point theorem and the component separation fact for compact Hausdorff spaces are used beyond the displayed calculations. The diagonal and phase formulas are related to [square completion](https://github.com/InauguralSystems/math/blob/main/lemmas/geometry/L01-square-completion.md) and the lab's three-annulus and transverse arguments. The simultaneous ordered construction, step estimates, and angular index count are proof drafts.

The proposition prohibits arbitrarily high angular bursts that dominate an adjacent outer band by the stated factor. It still allows angular ranges on successive scales to grow by smaller factors. The [growth argument in A10](radial.md) combines this test with iterated square completion to control slower growth. An arbitrary Jordan curve need not have a radial parametrization.
