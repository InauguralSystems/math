# Acute and obtuse rhombi at the ends of one arc

Status: Proof draft

## 1. The whole family on the endpoint path

Assume no all-good inscribed square. Use [L185](basecut.md) on an arc $I=\gamma([a,b])$ between interior disk contacts $A,B$ with $0<b-a<1$ and $\mu(I)\ne0$. All four clocks below lie in that interval, in the order $V,S,Q,R$. The degree of L185 continues through **all** the shapes in [L180 §2](rhombfan.md). In particular one compact connected family with $V=A$ or $R=B$ contains a rhombus acute at $V$, a rhombus obtuse at $V$ and the full range of right trapezoid ratios.

Write $V=\gamma(u)$, $R=\gamma(v)$, $w=R-V$, with
$$
             S=V+\lambda e^{-i\theta}w,\qquad Q=R+\nu e^{-i\theta}w.
$$
Recall $s\in[-1,2]$, $t>0$, $k=t/(1+t)$ and
$$
\begin{array}{c|ccc}
 s & 2\theta/\pi &\lambda&\nu\\\hline
 {[-1,0]}&1+sk&1&1+(1+s)t\\
 {[0,1]}&1&1+st&1+(1-s)t\\
 {[1,2]}&1+(s-1)k&1+(2-s)t&1 .
\end{array}                                                        \tag{1}
$$
At either end of the parameter interval the legs have base length. At $R$ the two rhombi have the opposite angle types to those at $V$.

The issue is a possible collapse at $A$ or $B$ as a rhombus flattens. The angle estimate in L185 §2 was for right trapezoids. We will keep its two extra clock cuts and do the homotopy **on the two endpoint faces only**.

## 2. Why the first cut cannot be crossed

Use a contact $Y=\gamma(\alpha)$ just after $A$, from the sequence in L185 §2. If necessary thin this sequence and take still nearer contacts in the accumulation case there. We claim $V=A,S=Y$ is impossible on the whole path (1) for all sufficiently late choices.

First consider choices with $A$ accumulated on its right by $C_{r_j}$, in the notation of [L183](capchain.md). At each fixed $r_j$ we can take $Y$ as close as desired while retaining the two nearby centers in L185. At a hit,
$$
                       |R-A|\le |Y-A| .
$$
Consequently we can ensure that the forward arc from $A$ to $R$ has diameter below $r_j$. This uses inverse continuity and $v\le b<a+1$, so $v$ must be close to $a$ when $R$ is close to $A$. But $S=Y$ has a tangent disk of radius $r_j$, impossible by L180 §3 since $|S-V|\ge|R-V|$.

It remains to consider an immediately adjacent gap in $C_{r_j}$. Here $A,Y$ lie on one common disk of radius $r_j$ centered at $O_j$. Put $l_j=|Y-A|$. Then
$$
                               l_j/r_j\longrightarrow0 .           \tag{2}
$$
Indeed pass to any converging subsequence of the directions $m_j=(O_j-A)/r_j$ and $e_j=(Y-A)/l_j$, with limits $m,e$. For each fixed earlier index $i$ disk avoidance gives $m_i\cdot e_j\le l_j/(2r_i)$. Thus $m_i\cdot e\le0$. Let $i$ tend to infinity in the subsequence. We obtain $m\cdot e\le0$, whereas $m_j\cdot e_j=l_j/(2r_j)\ge0$. This proves (2).

Use positive Cartesian coordinates with $A=(0,0)$ and $Y=(l_j,0)$. The center is
$$
               O_j=(l_j/2,H_j),\qquad H_j=\sqrt{r_j^2-l_j^2/4}.
$$
The sign follows from L183 §2. The small cap has positive traversal along the boundary arc and then the chord from $Y$ back to $A$. It is locally below that chord. The center is on the other side and is off the chord by (2). For large $j$, $2H_j>l_j$. The whole region
$$
                 0\le x\le l_j,\qquad 0<y\le l_j                 \tag{3}
$$
lies in the open disk, since $x^2-l_jx+y^2-2H_j y<0$.

If $V=A,S=Y$, put $L=|w|=l_j/\lambda$. Then $R=(L\cos\theta,L\sin\theta)$. For $\theta\le\pi/2$ this lies in (3). If $\theta>\pi/2$ then $\nu=1$, so $Q=(L(1+\cos\theta),L\sin\theta)$ lies in (3). Both are impossible. This handles angles arbitrarily close to zero or $\pi$.

## 3. Continuation and consequences

Reverse the clock and reflect in a line. This exchanges $V,R$ and $S,Q$, replaces $\theta$ by $\pi-\theta$ and $s$ by $1-s$. Thus the same argument excludes $R=B,Q=\gamma(\beta)$ at the last cut of L185. On the opposite faces the other cut cannot be hit either for all sufficiently late choices. For instance if $V=A$ and $Q$ approaches $B$, chronology forces $R\to B$, contradicting $|Q-R|\ge|R-A|$. The case $R=B,S\to A$ follows in the same way.

Now fix these two cuts with $\alpha<\beta$. The selected zeros with both middle clocks strictly between them stay off the ends of the base path in L185 §3 for sufficiently small $h$. Their gaps are at least $\min(\alpha-a,b-\beta)$. On this compact gap band L180 §2 gives a uniform upper bound on $t$, including the two possible flattening limits. The face $t=0$ is free by hypothesis. Thus the negative of the signed degree in the increasing path variable and $t$ is $\mu(I)$ throughout (1). The connected family follows as in L185 §3.

If the base $A,B$ itself admits no hit along (1), the two endpoint conditions are disjoint closed subsets of this family. Hence **one endpoint works for both kinds of rhombus**, including a strictly obtuse angle there. More generally either there is a hit on the common base or one endpoint sees both kinds of rhombus. This conclusion applies to every nonzero contact arc, in particular all the nested arcs of L183.

For example if all directions into the arc at each end fit in a closed right angle, both obtuse possibilities are excluded. A common-base hit must then have $\theta=\pi/2$ since the two base angles sum to $\pi$. Thus there must be two points of the arc on the perpendiculars at the ends, on the prescribed side, each at distance at least the base length from its end. Excluding even one such perpendicular return forces $\mu(I)=0$. As in L182, forcing zero on every arc of a finite contact partition proves existence of an all-good positive cyclic square.

## 4. The split between the faces can change

On a polygon with squares, take the same hypotheses and signed square count as in L185 §4. Without the extra clock cuts the same boundary sum holds on each path. At short gaps a cyclic trapezoid of (1) cannot occur on a graph piece. Indeed the projections of $S-V$ and $Q-R$ would have opposite signs while the vectors are positive multiples. Thus there is a compact gap band on the polygon.

Here are contributions from the first face on the [example](../examples/endfan.json). The second contribution always equals the square count minus the first. The five pairs are the relative leg increases on the right trapezoids.
$$
\begin{array}{cc|r|rr|rrrrr}
 a&b&\text{squares}&\text{acute}&\text{obtuse}&1,0&2,1&1,1&1,2&0,1\\\hline
 .1&5.9&2&1&0&0&0&1&1&1\\
 .3&.1&0&0&-1&-1&-1&-1&-1&-1\\
 .3&5.9&1&0&-1&-1&-1&-1&-1&-1\\
 1.1&.9&1&1&0&1&0&1&1&1\\
 3.1&2.9&0&1&0&0&0&2&1&1\\
 .5&3.5&0&0&-1&0&0&0&0&0
\end{array}
$$
In the fourth row the nonzero total changes faces between the two rhombus tests. The [checker](../ENDFAN.md) uses the original four edges and compares the rectangle column with a different elimination.
