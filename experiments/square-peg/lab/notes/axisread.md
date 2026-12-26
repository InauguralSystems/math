# A150 · Choosing an observer for an inscribed rectangle

Status: Proof draft

An observer can be fixed **before** the rectangle is found. One can also let its position depend continuously on the candidate rectangle. The signed count is independent of this choice under square exclusion. Here is a geometric consequence for the odd diagonal case of [L104](route.md).

## 1. Two chords on concentric circles

Use [L172](rectdegree.md) with $K$ the closed Jordan disk above the supporting line, $G$ the open gap from $A=0$ to $B=L>0$, and $J$ the closed complementary arc from $B$ to $A$. Assume square exclusion and one nonzero signed reading $N$ on $J$ with $(h,j)\ne(0,0)$ as in [L171](raysweep.md). Odd $D$ supplies this after possible reflection. Keep the gap and the pair fixed.

Choose a point $Z$ **anywhere below the line**, or **on the line strictly to the left of $B$**, including the open chord $AB$. Choose $0\le b\le1$. There is an inscribed rectangle
$$
 \begin{aligned}
 &P\in J,\quad R\in G,\quad v=P-R,\quad a>1,\\
 &S=P+aiv,\qquad Q=R+aiv,\qquad S,Q\in\Gamma
 \end{aligned}
$$
with the selected labels, such that
$$
 \begin{aligned}
 M&=(1-b)R+bP,\qquad M'=(1-b)Q+bS,\\
 &\hspace{12mm}M'\in[Z,M),\qquad
 \theta=\phi_R(P)=\arg(M-Z)+\pi/2 .
 \end{aligned} \tag{1}
$$
Take the upper argument in $[0,\pi]$. Thus the observer sees the same fraction of each short side on one ray, with the second point nearer.

For $b=1/2$ the sides $PR$ and $SQ$ are equal chords of **two concentric circles about $Z$**, the first strictly larger. For $b=0$ the point $Q$ lies on $[Z,R)$, and for $b=1$ the point $S$ lies on $[Z,P)$. Both betweenness statements are strict when $Z\notin\Gamma$, in particular throughout the open chord.

For any compact connected set of allowed observers **one compact connected family** realizes that whole set times $[0,1]$, with a single cyclic order, a positive lower bound on $|v|$ and aspect ratios in a compact subinterval of $(1,\infty)$. One can instead hold $b$ fixed on a connected family. The bounds may depend on the set of observers.

## 2. Why the cuts still work

First consider $0\le b<1$. The height of $M$ is positive. Put $\gamma=\arg(M-Z)+\pi/2$, strictly between $\pi/2$ and $3\pi/2$. At a weak hit $S,Q\in K$, $a\ge1$, $\theta=\gamma$ implies
$$
            M'=M-a|v|\frac{M-Z}{|M-Z|},\qquad
            a|v|\le |M-Z|.                                        \tag{2}
$$
Indeed $M'$ has nonnegative height. The inequality is strict for $Z$ below the line.

Use the two cuts of [L158 §2](lid.md), with $T$ the intervening closed arc of $G$. At their marked points **no selected weak hit with this heading occurs** for all sufficiently short cuts, uniformly for $Z$ in a fixed compact allowed set and $0\le b<1$. To see this, suppose such hits converge at a shrinking cut, with $R\to U=A$ or $B$. Pass to limits of the points, $b$ and $Z$. If the bases stay away from zero the aspect ratios are bounded and the supporting half-plane excludes the labels. Thus $P,R\to U$. If $a|v|\to0$, the two near-target exclusions of L172 §1 apply, including the tie at a turn of $270^\circ$. They used no restriction on the heading.

Otherwise take a subsequence with $a|v|$ tending to a positive number. The two targets converge to the **same** point $Y\ne U$ on $[Z,U)$ by (2), now writing $Z$ for the limit observer. Since $Y\in K$, the following cases exhaust the possibilities.

* An observer strictly below the line is impossible. If $Z=U$, (2) already gives a contradiction.
* If $Z$ lies on the line strictly to the right of $U$, then $U=A$ and $[Z,U)$ lies in the open chord, which misses $K$.
* If $Z$ lies on the line strictly to the left of $U$, then $\theta\to\pi/2$. Both $\theta+\arctan a$ and $\theta+\pi/2$ tend to $\pi$. The actual lifts at the two far targets have limits in $[0,\pi]$ by L172 §1. Thus $h=h+j=0$, impossible.

The cuts are chosen first. Afterwards $T$ and $J$ are disjoint compact arcs, so a single finite upper cutoff on $a$ suffices, and for each compact range of $b<1$ the headings stay away from the end angles.

## 3. Signed independence and a variable choice

Use the positive $J$ clock, positive $T$ clock and $a$ in that order. With the L172 selection the degree of
$$
                      (\delta(S),\delta(Q),\theta-\gamma)          \tag{3}
$$
is **$-N$**. Here signed distance is positive inside. This holds even for continuous choices $Z,b$ on the box of candidate rectangles with values in the allowed region and $b<1$. Choose the cuts uniformly for the compact range of observers. For instance, the choices can be prescribed on $P\in J$, $R\in G$, $a\ge1$ with $Z$ in a fixed compact allowed set, then restricted to the box.

For the proof, on the square face $a=1$ extend the prescribed heading over the exterior domain of L171. For constant $Z,b$ one explicit extension replaces $P_y$ in $M$ by $\max(P_y,0)$. For general choices retract the exterior parameter rectangle onto its bottom edge $J$ and use the heading there. Either extension has values strictly between $\pi/2$ and $3\pi/2$.

The exterior degree remains $-N$ by straight homotopy of the real heading to $\pi$. L171 excludes selected boundary zeros throughout, using square exclusion on $J$. Now count the positive second axis exactly as in L172 §2. On the rectangle box the ends of $T$ are excluded by §2 above and the large-$a$ face by size. The endpoint tests at $P=A,B$ use only the strict heading bounds. The common face carries the same heading on both sides with matching orientation. This proves (3) for the variable choice, without differentiating it.

For fixed $Z,b$ one may also allow inscribed squares away from the two endpoint faces and away from $\theta=\gamma$ on the selected square face. In that case the exterior and rectangle degrees are both
$$
                 -N^A+\deg_{(R,P)\in T\times J}
                       [\,\delta(S),\delta(Q)\,;\ \theta>\gamma\,] . \tag{4}
$$
Indeed the positive third ray proof of L171 §4 uses only the value on $J$ and the strict endpoint bounds. Here $N^A$ is the signed reading at $P=A$ and the degree in the correction uses $a=1$.

## 4. Passing to the last fraction

Return to square exclusion. Fix a compact connected set of observers. For fractions in $[0,1-1/n]$ the compact zero set has a connected component projecting onto the entire parameter product, by the degree and clopen partition argument of L172 §3. The same cuts and aspect cutoff work for every $n$ by §2. Take a convergent subsequence of the compact connected sets in Hausdorff distance in the common compact box including the parameters. The limit is connected and projects onto the full product, by approximation of each parameter.

In this limit $|v|$ stays positive by the separation of $J,T$, and $a=1$ is excluded by hypothesis. Equation (2) keeps $M-Z$ away from zero, so the upper argument and (1) persist even for $b=1$. The labels persist by continuity with distinct corners. The cyclic order is constant by connectedness. For a fixed fraction use the same component argument over the observers alone, taking a sequence of fixed fractions tending to one if needed.

## 5. A radial test

Write $\ell=|v|$, $\rho=|M-Z|$ and use the direction from $Z$ to $M$ as the positive horizontal axis. Relative to $Z$ the four points have coordinates
$$
 \begin{array}{ll}
 R=(\rho,-b\ell), &P=(\rho,(1-b)\ell),\\
 Q=(\rho-a\ell,-b\ell), &S=(\rho-a\ell,(1-b)\ell).
 \end{array}
$$
In particular the two squared radii decrease by the same amount
$$
      |R-Z|^2-|Q-Z|^2=|P-Z|^2-|S-Z|^2
            =a\ell(2\rho-a\ell)\ge a^2\ell^2>\ell^2 .
$$
Even the smaller outer radius exceeds the larger inner one, since the squared radii within each pair differ by at most $\ell^2$.

At $b=1/2$ let $\alpha,\beta$ be the half angles of the outer and inner chords as seen from $Z$. Then
$$
           0<\alpha<\arctan(1/2),\qquad
           \alpha<\beta\le\pi/2,\qquad
           \cot\alpha-\cot\beta=2a>2.
$$
Thus if some allowed observer admits no such two equal parallel chords on concentric circles with $R\in G$, $P\in J$ and the indicated orientation, the nonzero reading is excluded for that gap under square exclusion. This tests a pair of chords, with no annulus containment hypothesis.

## 6. What the observer at $A$ forces

Write $E$ for the open pocket between $G$ and the chord. At least one of the following applies.

* If $h\ne0$, there is a ray from $A$ with $A,S,P$ in strict order. Each of the open segments $AS,SP$ meets $E$ in at least $|h|$ separate intervals.
* If $h+j\ne0$, there is a ray from $A$ with $A,Q,R$ in strict order. The open segment $AQ$ meets $E$ in at least $|h+j|$ separate intervals.

These assertions may use different rectangles. To see the interval bound, consider a segment between points of $K$ avoiding $R$, strictly above the line except possibly at $A$. Outside its open intervals in $E$ it belongs to the enlarged disk $K^+$ of L171. If there are finitely many such intervals, replace each by a simple arc with the same ends and open part in the disk interior, avoiding $R$ and infinity. Each replacement changes the argument increment at $R$ by at most one turn. Indeed the arc closed by the omitted straight part is a Jordan curve missing $R$. The final path computes the lift through $K^+$, agreeing on $K$ with $\phi_R$. Thus the number of intervals bounds the absolute defect of the segment. Infinitely many intervals already suffice.

For $h\ne0$ take $Z=A$, $b=1$. Put $\psi=\arg P$, so $R=(\rho-i\ell)e^{i\psi}$. Since $R$ has positive height,
$$
           \phi_R(A)=\arg R+\pi=\theta+\arctan(\rho/\ell).
$$
Here the first equality uses [L170 §1](lidjump.md). The increments from $A$ to $S$ and from $S$ to $P$ therefore have defects $h,-h$ respectively, by L172 (1) and $\rho\ge a\ell$. This also excludes $S=A$. The ray cannot have $\psi=0$ by the height of $R$, and $\psi=\pi$ would put the whole segment in $K^+$ to the left of $A$, making both defects zero. Apply the bound to the two segments.

For $h+j\ne0$ use $Z=A$, $b=0$. Now $\phi_R(A)=\theta+\pi/2$, so $Q\ne A$ and the defect from $A$ to $Q$ is $h+j$. The segment avoids $R$ since $Q$ is strictly between $A,R$. This proves the second assertion.

## 7. Exact changes when the observer moves

On a regular polygon the [checker](../AXISREAD.md) compares (4) with an independent signed exterior count. Write $Z=(x,y)$, $v=(v_x,v_y)$ in the chord frame. Only selected squares with lifted heading strictly between $\pi/2$ and $3\pi/2$ can change their contribution. On that interval $v_x<0$ and
$$
 \theta>\gamma
 \ \Longleftrightarrow\ v\cdot(M-Z)<0
 \ \Longleftrightarrow\
 x<R_x+\frac{v_y(R_y-y)+b|v|^2}{v_x}.
$$
Thus the degree is constant on each region cut out by finitely many planes in $(x,y,b)$. For increasing $x$ the jump at a single crossing is the negative of the square sign in (4).

For the six-vertex example of L172 take $L=1$, $y=0$, $b=1/2$. The four selected squares have pair $(0,-1)$. Their thresholds, rounded for display, are
$$
 \begin{array}{c|rrrr}
      x&-0.01373&0.16891&0.33430&0.45095\\\hline
      \text{square sign}&-1&+1&+1&-1
 \end{array}
$$
With $N^A=0$ the four successive open intervals **within the chord** have degrees $+1,0,-1,0$. The direct computation at $x=1/10,1/4,2/5,1/2$ uses no square signs. It orients the affine segments of exterior completions by the two distance equations and uses the change of the indicator $\theta>\gamma$ along each selected segment. This computes the signed count even if two roots within a segment cancel. The tests include observer positions at distance $10^{-50}$ from each interior threshold on both sides.

The varying readings here come from actual inscribed squares. Under square exclusion the correction disappears, but the observer identity does not force $a=1$ or prove the missing parity equality.
