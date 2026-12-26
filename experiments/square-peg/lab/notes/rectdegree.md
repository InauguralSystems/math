# A149 · From exterior completions to inscribed rectangles

Status: Proof draft

At a prescribed heading, a signed count of squares with one strictly exterior corner equals a signed count with **all four corners on the curve** and two parallel extensions. The extensions may be equal. In that case the new shapes are inscribed rectangles, with no prescribed aspect ratio.

Keep the gap $G$ from $A=0$ to $B=L>0$ of [L171](raysweep.md) and the positive complementary arc $J$ from $B$ to $A$. The curve $\Gamma$ bounds $K$ above the real axis. Take $P\in J$, $R\in G$ and put
$$
 \begin{aligned}
 v&=P-R,\qquad S=P+aiv,\qquad Q=R+div,\\
 a&=1+ut,\qquad d=1+(1-u)t,\qquad t\ge0,\quad 0\le u\le1 .
 \end{aligned}
$$
At $R$ use the lift $\phi_R$ through $K$ normalized by $\phi_R(B)\in(-\pi,0)$. With $\theta=\phi_R(P)$ select the pair of integers $(h,j)\ne(0,0)$ by
$$
 \begin{aligned}
 \phi_R(S)&=\theta+\arctan a+2\pi h,\\
 \phi_R(Q)&=\theta+\pi/2+2\pi(h+j).
 \end{aligned}                                                     \tag{1}
$$
The labels are locally constant wherever $S,Q\in K$. At $t=0$ these are exactly the labels of L171.

**Consequence under square exclusion and odd diagonal count.** After possible reflection, one gap and one pair work for every $0<\epsilon<3\pi/2$. For each such $\epsilon$ one compact connected family with $P,S,Q,R\in\Gamma$ and $t>0$ realizes the entire product
$$
                     (\theta,u)\in [0,3\pi/2-\epsilon]\times[0,1].       \tag{2}
$$
The family has one cyclic order and stays uniformly away from collapse. One may instead keep $u=1/2$ and obtain a connected family consisting entirely of rectangles. Taking $\epsilon<\pi/2$ gives **every unoriented short-side direction on one rectangle family**. Its aspect ratios are bounded above and uniformly greater than one.

## 1. Cut control even when one extension vanishes

Fix the closed angle interval of (2). At the two ends of $G$ use the cuts of [L158 §2](lid.md), with $T$ the closed intervening arc. For all sufficiently short cuts **no selected weak hit** $S,Q\in K$ with $\theta$ in this interval occurs at either endpoint of $T$, uniformly in $t,u$.

Otherwise take a sequence at the marked cut points tending to $Z=A$ or $B$. If $|v|$ stays bounded below, $t$ stays bounded, so a limiting supporting half-plane forces principal increments. Hence pass to $P,R\to Z$. At any target staying away from $Z$, all limiting lifted directions are in $[0,\pi]$. At $A$ compare with $\phi_R(B)\to0$ along disk-chart paths away from $A$. At $B$ use $\phi_R(A)\to\pi$ by the one-turn shift of [L170 §1](lidjump.md).

Consider the two targets separately, passing to limits.

* If $S$ stays away then $a\to\infty$. The limiting value of $\theta+\arctan a$ lies in $[\pi/2,2\pi-\epsilon]$. In (1) only $h=0$ can give a limit in $[0,\pi]$. If $S\to Z$, a small connected disk-chart cap at $Z$ containing $P,S$ has directions at $R$ confined to the complementary $3\pi/2$ of the empty quadrant. The cap remains connected after removal of $R$. Since $\arctan a<\pi/2$ at every finite hit, a nonzero $h$ needs strictly more than this width. Again $h=0$.
* If $Q$ stays away, (1) and the same limiting interval give $h+j=0$. If $Q\to Z$, the cap now permits a borderline change of $-3\pi/2$ from $P$ to $Q$. It would require the two rays bounding the empty quadrant, with $P$ at the higher end of the allowed branch and $Q$ at the lower end. The cut geometry excludes this tie, as detailed below.

In Case 1 at $A$ the lower right quadrant is empty. The tie would put $P$ directly below $R$ on its vertical cut, impossible since the cut below $R$ through the chord misses $K$ and $K$ is above the line. At $B$ the lower left quadrant is empty and it is $Q$ that would lie directly below $R$.

In Case 2 at $A$ the upper right quadrant is empty. The tie would put $P$ horizontally to the right of $R$. Locally $K$ lies in $x\le0$ and the horizontal cut continues beyond $x=0$ before bending. There is no such nearby $P$ on $K$. At $B$ the upper left quadrant is empty, so $Q$ would lie horizontally to the left, excluded in the same way. Thus $h+j=0$ also for the near target. This contradicts the nonzero pair.

These separate tests allow $u=0,1$. They also explain why the right end of the angle interval is taken strictly below $3\pi/2$. Once the cuts are fixed, $J$ and $T$ are disjoint compact arcs, so one large cutoff $M$ on $t$ excludes simultaneous weak signs on the top face for every $u$ and all headings.

## 2. The two degrees are equal

This part needs only the local exclusions. Fix a heading $\gamma$ in (2) and suppose there is no selected inscribed **square** at that lifted heading with $P\in J$, $R\in G$. Take the cuts short enough for both §1 and L171. Write $s=\delta(S)$, $q=\delta(Q)$ with signed distance positive inside. Compare the following degrees at zero of the same three outputs
$$
                             (s,q,\theta-\gamma).
$$

* For the exterior degree use $R\in T$ in positive gap clock followed by the planar coordinates of $P$ in the exterior region $F^*$ of L171, truncated far away. Use $a=d=1$ and the lifts through $K^+$.
* For the boundary degree use positive $J$ clock of $P$, positive $T$ clock of $R$, then $t\in[0,M]$. Use (1) at the prescribed $u$ and the lifts through $K$.

**For each nonzero pair the two signed degrees agree.** Count the positive **second** axis on the boundary of each domain. Its closed preimage requires $s=0$, $q\ge0$, $\theta=\gamma$. The labels are defined there. All the following exclusions hold on that closed selection.

On the exterior domain the two ends of $T$ are excluded by L171 §2, which used only weak signs and boundedness (the formula $P=S+i(Q-S)$ also holds on weak signs). The far edge is excluded by size. On the two downward rays the headings are strictly outside the interval by L171 §3, except possibly at their starts. At the starts use the same endpoint test as follows. For $P=B$ or $P=A$ on the boundary domain, write $v=(x,-y)$ with $y>0$. The height $ax$ of $S$ forces $x\ge0$. Thus $\theta<0$ at $B$ and $\theta\ge3\pi/2$ at $A$. On this second domain §1 also excludes both ends of $T$ and the top $t=M$.

The only contributing faces are therefore $P\in J$ in the exterior problem and $t=0$ in the boundary problem. They are the **same** family of squares with $s=0$, $q>0$, $\theta=\gamma$. Strictness follows from the local square exclusion at this heading. The angular lifts agree there. The two induced face orientations agree too. The bottom $t=0$ has negative $(P,R)$ clock orientation, which is positive $(R,P)$. On the exterior domain the product boundary sign reverses the $F$ boundary direction, which on $J$ is opposite its positive curve clock. This again gives positive $(R,P)$.

Consequently the signed counts coincide, with no assumption of transversality. The selected closed ray preimages are compact and isolated by the angle labels. One may perturb near these sets to regularize the counts as in L171 §4, using the same small perturbation of the common face and keeping the selected edges free. Counting the third axis instead on the boundary domain would require exclusions at headings above $\gamma$ throughout the extension. The second axis avoids that extra condition.

## 3. One connected family

Under the opening hypotheses use the nonzero reading $N$ of L171. By L171 §4 the exterior degree is $-N$, hence so is the boundary degree for every parameter in (2). The selected roots are compact over this parameter rectangle by §1 and the absence of squares at $t=0$. Their cyclic order is locally constant since $P,S,Q,R$ are distinct. One order has nonzero degree on the whole parameter rectangle.

As in [L167 §2](tiltcut.md), one connected component in that order projects onto the whole parameter rectangle. Otherwise each component would miss a parameter fiber and have a relatively open and closed neighborhood missing that fiber. A finite disjoint refinement would partition the degree into parts each constant by homotopy and zero somewhere, a contradiction. Apply this argument separately to the interval of headings with $u=1/2$ fixed for the all-rectangle assertion. In that case the aspect ratio is $1+t/2$. Compactness and the exclusions at $t=0,M$ give both asserted bounds for fixed $\epsilon$.

## 4. Exact comparison

The [checker](../RECTDEGREE.md) solves the four edge conditions directly and compares their signed count with the independent exterior calculation. On the six-vertex polygon of L171, take the indicated direction vectors in the frame of the gap chord. All displayed degrees use $(h,j)=(0,-1)$. The last three columns give **unsigned** numbers of four-boundary hits.
$$
 \begin{array}{c|r|rrr}
 \text{ray}&\text{common degree}&u=0&u=1/2&u=1\\\hline
 (-3,4)&1&3&3&1\\
 (-4,5)&0&2&2&0\\
 (-6,7)&-1&1&1&1
 \end{array}
$$
On the first ray the rectangle aspect ratios in increasing order are approximately $1.114,1.276,1.636$ with signs $+,+,-$. On the second ray two rectangles cancel. These comparisons are local and allow inscribed squares at other headings.

The equality transfers a count to the curve. It does not prescribe the aspect ratio, does not force it down to one, and leaves the general parity question open.
