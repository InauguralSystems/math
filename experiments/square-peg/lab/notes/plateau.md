# A45 · A winding interval between two radial changes

Status: Proof draft

We give a square test for an open path that turns many times while its squared radius stays in a narrow range. At one end the path comes from below that range and at the other it leaves above it. The test uses **net** angular change on the whole path. The middle may have arbitrarily large reversals in both angle and radius.

## 1. Statement

Take a continuous path $z:[0,1]\to\mathbb C$ and measure from a fixed center, translated to zero. Write
$$
 r(t)=|z(t)|^2,\qquad z(t)=\sqrt{r(t)}\,e^{2\pi i f(t)}
$$
with a continuous real lift in turns. Assume $m^2\le r\le 5m^2/4$ for some $m>0$. Choose $0<u<v<1$, let $[a,b]$ be the range of $r$ on $[u,v]$, and assume
$$
 r(0)<2a-b,\qquad r(1)>2b-a . \tag{1}
$$
The path may first be reversed. For some integer $N\ge0$ suppose
$$
 \max\{\operatorname{osc}_{[0,u]} f,\operatorname{osc}_{[v,1]} f\}\le N+1/6,
 \qquad |f(1)-f(0)|\ge 4N+7/4 . \tag{2}
$$

**Theorem.** The path contains a square of squared side at least $1.98m^2$. No simplicity or monotonicity assumption is needed. In fact only the bounds on $|f(t)-f(0)|$ on the initial piece and $|f(t)-f(1)|$ on the last piece are needed in the first part of (2).

Compare [A3](spiral.md) and [A9](recurrence.md). We use four independent path times. The end inequalities are needed only for configurations that solve three angular equations. Each such configuration with one time at an endpoint has its other three times in the middle interval.

## 2. The angular model

Normalize $m=1$, rotate and reflect if needed so $f(0)=0$ and $f(1)=H>0$. For four independent times $t_j$, $j=A,B,C,D$, take the corresponding squared radii $r_j$. Set
$$
 x=\sqrt{r_A},\quad y=\frac{r_B-r_D}{2x},\quad
 h=\sqrt{r_C-y^2},\qquad
 A=x,\quad C=-h+iy,\quad B,D=\frac{A+C\pm i(A-C)}2 .
$$
These are square vertices in counterclockwise order, with the plus sign for $B$. The first and third squared radii are exact. The other two are $(r_A+r_C)/2\pm xy$, so all four are exact when
$$
 G=r_A+r_C-r_B-r_D=0.
$$
Also $|y|\le1/8$, $.99<h<1.12$ and $1\le x<1.12$. Thus $|A-C|^2/2\ge (1+.99)^2/2>1.98$.

The model angles in turns have continuous choices
$$
 0,\quad 1/4+e_B,\quad 1/2+e_C,\quad 3/4+e_D,
 \qquad |e_j|<1/24 .
$$
Indeed the absolute slope of $C$ is at most $(1/8)/.99$. For $B,D$ the ratio of the absolute horizontal to absolute vertical coordinate is at most
$$
 \frac{|x-h|+|y|}{x+h-|y|}<.15<\tan(\pi/12).
$$
The signs of the dominant coordinates are fixed. Put $e_A=0$.

## 3. Keeping three times in the middle on each boundary face

Choose the following offsets in increasing order.
$$
 d_A=0,\qquad d_B=N+1/4,\qquad
 d_D=2N+3/4,\qquad d_C=3N+3/2 .
$$
In particular the two extremes are opposite corners. On the time cube impose $G=0$ and
$$
 f(t_j)-f(t_A)-d_j-e_j=0\qquad(j=B,D,C). \tag{3}
$$
At a simultaneous solution a common rotation by $f(t_A)$ turns carries the model square to actual path points.

First homotope $f$ linearly to $F$, where $F$ is zero through $u$, increases linearly to $H$ at $v$, then equals $H$. At the same time homotope the errors $e_j$ linearly to zero. Keep $G$ unchanged. The functions replacing $f$ satisfy the original endpoint deviation bounds by convexity. At every solution of the three angular equations during this deformation, the pairwise absolute differences of the four lifted angles are strictly between $N+1/6$ and $H-(N+1/6)$. Indeed the nominal separations lie between $N+1/4$ and $3N+3/2$ and the error is strictly below $1/12$.

Thus if one time equals zero or one, the other three times are in $(u,v)$. At zero the corresponding squared radius plus its opposite is strictly less than $2a$ by (1), while at one the sum is strictly greater than $2b$. In either case $G$ is nonzero. This prevents all boundary zeros, including at the start of the homotopy when interior angles may go far beyond both endpoint values.

## 4. The degree

At the end of the homotopy the four values of $F$ at angular solutions are in the order $A,B,D,C$. On the boundary the only possibilities are $t_A=0$ or $t_C=1$. They cannot occur together since $d_C<H$. In the first case $G<0$, and in the second $G>0$. Thus we may homotope $G$ linearly to
$$
 F(t_A)-(H-d_C)/2
$$
with no boundary zeros. The resulting equations just prescribe
$$
 F(t_j)=(H-d_C)/2+d_j\quad(j=A,B,D,C).
$$
All four levels are strictly between zero and $H$. The solution is unique and in the linear region of $F$ in every coordinate, with invertible derivative. Its mod-two degree is one. By invariance the original map has a zero inside the cube, proving the theorem.

## 5. Two limitations

A large oscillation in the middle could return to the starting angle. The proof uses the endpoint difference to order four distinct levels in §4. Also the radial range of the middle alone gives no strict sign. Two genuine endpoint changes in opposite directions relative to that range supply the signs in §3.

[Exact polygonal test and sample](../PLATEAU.md)
