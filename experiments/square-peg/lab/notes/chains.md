# A31 · A finite chain test for two arbitrary passages

Status: Proof draft

This is a sufficient condition with no hypothesis on end returns, primitive oscillation, variation, or graph structure of either passage. It trades those conditions for a relation between the vertical oscillation of one passage, the available horizontal run, and the change of height of the other. Even the simplicity of the paths is unnecessary. The last step uses a constrained-face argument related to [A21 §1](elliptic.md). The different ingredient here is finding two opposite face signs by following bad comparisons at *individual points*, with no need to find good vertical lines.

## 1. The height test

Take two continuous paths $P,Q$ on compact intervals, with coordinates denoted by $X,Y$. Write
$$
 L=\min_Q X,\quad R=\max_Q X,\qquad
 e=\operatorname{osc}_P Y,\qquad
 g=\min_Q Y-\max_P Y,\quad G=\max_Q Y-\min_P Y.
$$
Assume $g>0$ and that $P$ runs from strictly left of $L-e$ to strictly right of $R+e$. There is no restriction on reversals of either path. Orient the paths as needed. Use points $q_-,q_+$ of $Q$ at abscissas $L,R$. Fix
$$
 L<a<b<R,\qquad b-a\ge G,\qquad
 \sigma\in\{1,-1\},\qquad
 h=\min\{\sigma Y(q):q\in Q,\ a\le X(q)\le b\}.
$$
Set
$$
 n_-=\left\lceil\frac{a-L}{g}\right\rceil,\qquad
 n_+=\left\lceil\frac{R-b}{g}\right\rceil .
$$

**Theorem.** If
$$
 h-\sigma Y(q_-)> n_-e,\qquad
 h-\sigma Y(q_+)> n_+e, \tag{1}
$$
then the paths contain a square $A,B,C,D$ in counterclockwise order with $A,B$ on $P$, $C,D$ on $Q$ and side at least $g$. Its center abscissa lies in $[L,R]$. Either a high middle band ($\sigma=1$) or a low one ($\sigma=-1$) works.

The width assumption $b-a\ge G$ only prevents jumping completely over the middle. The full horizontal spread $R-L$ can be arbitrarily large. For a straight lower passage $e=0$, any strict height comparison suffices. One may rotate, translate, reflect or interchange the original passages before applying the theorem. One may also keep just subpaths with the stated coverage.

## 2. Four equations and a pointwise obstruction

Choose $A,B\in P$ and $D,C\in Q$. Write $u=Y(D)-Y(A)$ and $v=Y(B)-Y(A)$. Impose the three equations
$$
 X(A)=X(D)+v,\quad X(B)=X(D)+v+u,\quad X(C)=X(D)+u. \tag{2}
$$
They give $g\le u\le G$, $|v|\le e$. The remaining residual is
$$
 \Delta=Y(C)-Y(D)-v.
$$
If $\Delta=0$, then $B-A=(u,v)$, $D-A=(-v,u)$ and $C=D+B-A$, as desired.

**Pointwise test.** Suppose $p,q\in Q$ satisfy $X(q)-X(p)>G$. If $\sigma\Delta>0$ for every solution of (2) with $D=p$, and $\sigma\Delta<0$ for every solution of (2) with $C=q$, there is a square. It suffices to check the signs on the chosen subpath of $Q$ between the two points. In particular the points need not be first or last visits to their respective vertical lines. The signs at the ends are allowed to vary between different points of one vertical line.

To prove this, parametrize that subpath by $Q(t)$ from $p$ to $q$ for $0\le t\le1$, and take $D=Q(t)$, $C=Q(s)$ on the triangle $0\le t\le s\le1$. Use independent times for $A,B$ on the full parameter square of $P$, normalized to $[0,1]^2$. Write $F_1,F_2,F_3$ for left minus right sides of (2). We need opposite face signs for the four equations. The first equation has strict signs in the $A$ time on its two end faces. For the second use $F_2'=F_2-F_3=X(B)-X(C)-v$, which has the same property on the $B$ time faces. On $t=s$, $F_3=-u<0$. At $(t,s)=(0,1)$ it is positive.

Use the square with coordinates $z,w\in[0,1]$ to parametrize the triangle by
$$
 t=z(1-w),\qquad s=t+w .
$$
Thus $F_3<0$ at $w=0$, $F_3>0$ at $w=1$. On $z=0$ we have $D=p$, and on $z=1$ we have $C=q$. At common zeros of the first three functions the assumed signs make $-\sigma\Delta$ strictly negative on $z=0$ and strictly positive on $z=1$. Hence use
$$
 F_4=-\sigma\Delta+K(2z-1)(F_1^2+(F_2')^2+F_3^2)
$$
for a sufficiently large $K>0$. The signs hold throughout the two faces since the sum of squares has positive minimum on any closed wrong-sign subset there. Poincaré–Miranda gives a common zero, with $F_4=0$ forcing $\Delta=0$. The side has length $\sqrt{u^2+v^2}\ge g$ and the center abscissa is $X(D)+(u+v)/2$, the average of the four corner abscissas. In fact $u-v=Y(D)-Y(B)\ge g$ and $u+v=Y(C)-Y(A)\ge g$ at a square. Thus its center abscissa is strictly between $X(D)$ and $X(C)$.

## 3. Finding the two points

A left step goes from $D$ to $C$ if (2) is solvable with $\sigma\Delta\le0$. Its horizontal advance is in $[g,G]$. Its signed height gain is at most $\sigma v\le e$. Starting at $q_-$, continue taking any such steps while available. No chronological order on the path is required. If the chain first reaches $X\ge a$, its landing abscissa is less than $a+G\le b$. It has taken at most $n_-$ steps, since all earlier abscissas were strictly less than $a$. Its signed height is at most $\sigma Y(q_-)+n_-e<h$, a contradiction. Consequently the chain terminates at some $p$ with $X(p)<a$. Every solution of (2) with $D=p$ has $\sigma\Delta>0$.

In the other direction a right step goes from $C$ to $D$ if (2) is solvable with $\sigma\Delta\ge0$. It moves left by at least $g$ and at most $G$, gaining at most $-\sigma v\le e$ in signed height. Starting at $q_+$ one similarly terminates at a point $q$ with $X(q)>b$, where every solution with $C=q$ has $\sigma\Delta<0$.

Now $X(q)-X(p)>b-a\ge G$. The pointwise test completes the proof. The proof works for arbitrary continuous paths, even with infinitely many crossings of every tested vertical line.

## 4. A sharper version charging only mismatches at successive steps

Suppose $x_0,\dots,x_n$ are the successive upper abscissas in a left chain, and the lower points at step $i$ are $A_i,B_i$. Then
$$
 X(A_i)=x_{i-1}+v_i,\qquad X(B_i)=x_i+v_i,\qquad
 v_i=Y(B_i)-Y(A_i).
$$
Consequently
$$
 \sum_{i=1}^n v_i
 =Y(B_n)-Y(A_1)+\sum_{i=1}^{n-1}\big(Y(B_i)-Y(A_{i+1})\big). \tag{3}
$$
A right chain has the same formula for the accumulated gains $-v_i$ after swapping $A_i,B_i$ at each step. Write
$$
 m(x)=\operatorname{osc}\{Y(P(t)):|X(P(t))-x|\le e\}.
$$
Let $M_-$ be the supremum of $\sum_j m(x_j)$ for at most $n_--1$ points in $(L,a)$ pairwise at least $g$ apart. Define $M_+$ with $n_+-1$ and $(b,R)$. The mismatch in each interior term in (3) is at most $m(x_i)$ because both points project within $e$ of $x_i$. Thus one may replace $n_\pm e$ in (1) by $e+M_\pm$. In particular the price of horizontal length disappears on portions where $P$ is exactly horizontal. This is an estimate on ordinates alone and imposes no variation bound on either path.

One can also replace $e$ in the definition of $m(x)$ by any verified bound on $|v|$ in (2), for instance the largest vertical difference between two points of $P$ whose abscissas differ by an amount in $[g,G]$. The proof uses this bound only for the locations at the interior joints.

## 5. A test directly in terms of vertical gaps

For a region $I$ in the horizontal axis write
$$
 d(I)=\min_{Q,\ X\in I}Y-\max_{P,\ \operatorname{dist}(X,I)\le e}Y,
\qquad
 D(I)=\max_{Q,\ X\in I}Y-\min_{P,\ \operatorname{dist}(X,I)\le e}Y .
$$
Allow singleton intervals. For a high center it is enough that
$$
 d([a,b])>\max\{D(\{L\})+M_-,\ D(\{R\})+M_+\}. \tag{4}
$$
For a low center one can instead assume
$$
 D([a,b])<\min\{d(\{L\})-M_-,\ d(\{R\})-M_+\}. \tag{5}
$$
In fact a chain landing in the central band has terminal signed height at most its starting signed height plus the signed endpoint term in (3) and the mismatch sum. Subtract the corresponding terminal lower ordinate. When $\sigma=1$ the resulting terminal gap is bounded above by the starting gap plus $M_\pm$. When $\sigma=-1$ it is bounded below by the starting gap minus $M_\pm$. Either contradicts the respective inequality. This formulation allows a gradual change on **both** passages, and the coarsest estimate $M_\pm\le(n_\pm-1)e$ makes the first step free.

## 6. Local separation by clamping

The same proof works when the two vertical ranges overlap. Keep the hypotheses on the horizontal coverage and on $a,b$, but now take $e\ge0$ and $0<g\le G$ satisfying just the following local conditions on pairs of points.
$$
\begin{aligned}
 A\in P,\ D\in Q,\quad |X(A)-X(D)|\le e
 &\ \Longrightarrow\ g\le Y(D)-Y(A)\le G,\\
 A,B\in P,\quad g\le X(B)-X(A)\le G
 &\ \Longrightarrow\ |Y(B)-Y(A)|\le e.
\end{aligned} \tag{6}
$$
In (2) first use the values of $u,v$ clipped to $[g,G]$ and $[-e,e]$, respectively. Use the clipped values in the face argument of §2. At a common zero of the three horizontal equations, $|X(A)-X(D)|\le e$ and $X(B)-X(A)\in[g,G]$. Thus (6) undoes **both** clippings. All steps and signs in §§2–3 now work with these new constants. For the claim about the center abscissa add $e<g$, so that $u>|v|$. Without it we retain existence and the side bound, with center abscissa in $[L-e/2,R+e/2]$ by averaging. Only solutions of the clipped equations are used to generate steps.

In §4, the endpoint difference $Y(B_n)-Y(A_1)$ in (3) may now exceed $e$. Use the full vertical oscillation of $P$ for this one term if using the height estimate of §4. The sharper gap inequalities (4)–(5) need no such change, because this term is absorbed into the two endpoint gaps exactly. In the local setting use the actual mismatch bounds $M_\pm$ from the definition, since $m(x)$ may exceed $e$.

For example, let $P$ be the segment of $Y=X/20$ for $-1\le X\le51$. Let $Q$ be the graph of $Y=X/20+2+\omega(X)$ on $[0,50]$, where $\omega$ is linear between the consecutive data points $(0,0),(22,1),(28,1),(50,0)$. The minimum of $Q$ lies below the maximum of $P$. Take
$$
 e=1/5,\quad g=199/100,\quad G=301/100,\qquad [a,b]=[22,28].
$$
Indeed $e/20=1/100$ and $G/20<e$, proving (6). Both step counts are 12 and each $m(x)\le 2e/20=1/50$. The middle lower gap in (4) is $2.69$, the end upper gaps are $2.01$, and both mismatch charges are at most $.22$. This verifies the strict test. One can check an actual square by taking $A=(24,6/5)$ and $B-A=(1200,60)/401$, with $D-A$ the positive quarter turn of that vector. The resulting $C,D$ are on the plateau of $\omega$.

## 7. Scope

In the absence of a square, one of the two sides must admit a chain of unfavorable comparisons reaching the middle, provided the stated coverage, separation and width assumptions hold. The chain must account for the signed height gain on that side. No regularity at the ends or bound on the total length of either path enters the proof. The mismatch bounds and geometric assumptions are still restrictive. This does not establish the unrestricted version of the three-slab comparison in [A19](passages.md).

[Global constants](../CHAINS.md) · [Local separation](../LOCALCHAINS.md)
