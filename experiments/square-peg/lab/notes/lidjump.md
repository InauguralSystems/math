# A147 · Three signed counts on one supporting line

Status: Proof draft

Suppose a positive Jordan curve $\Gamma$ contains no inscribed square and the diagonal count $D$ of [L104](route.md) is odd. After a possible reflection there is one hull gap $G$ from $A$ to $B$ with the following property.

**There are at least three distinct squares $P,S,Q,R$ in positive geometric order with $S,Q,R$ on the curve, $R$ in $G$ and $P$ strictly exterior on the supporting line.** One $P$ is before $A$, one is on the open chord, and one is past $B$. When the second increment of the contributing pair below is nonzero, at least two distinct squares occur over the open chord, giving at least four in all. We distinguish squares, even if two have the same $P$.

## 1. Endpoint readings and the one-turn shift

Use coordinates $A=0,\ B=L>0$ with the hull above the real axis. Write $K$ for the closed Jordan disk, $J$ for the complementary arc from $B$ to $A$, and $E$ for the open exterior pocket bounded by $G$ and the chord, called the lid. Write $\delta$ for signed distance positive inside. Put
$$
 S=P-i(R-P),\qquad Q=P+(1-i)(R-P).
$$
At a pole $R$ in $E$ or $G$ let $e_R$ denote a lifted argument increment through $K$ avoiding $R$, minus its principal value, in turns. For $P$ on $J$ the two increments
$$
                      h=e_R(P,S),\qquad j=e_R(S,Q)
$$
use principal turns $\pi/4$ when $S,Q\in\Gamma$. They are locally constant by paths in a disk chart.

Fix $j$. For $(h,j)\ne(0,0)$ let $N_h$ be the degree in $R$ of $(\delta(S),\delta(Q))$ on $E$ for this pair at a fixed $P=V$ on $J$ away from its endpoints. This is the third reading of [L157 §2](pocket.md). We need only a nonzero reading for the existence argument. Under the opening hypotheses L157 supplies a gap and pair with odd reading. At $V$ the selected roots are compact and away from $A,B$ by support there. Only finitely many labels occur, by compactness on all the roots in the closed pocket and local constancy. There is no collapse at $V$.

Use the cuts of [L158 `2–4](lid.md) sufficiently close to $A,B$. They leave a middle closed chamber $C$, with $T=C\cap\Gamma$ a compact subarc of $G$. They retain every nonzero-pair root at $V$. When $P$ moves on $J$ the selected degree on the interior of $C$ remains $N_h$, including at $A,B$. Indeed $C$ misses $J$, the cuts and lid exclude the selected poles, and a root on $T$ would be an inscribed square. This argument is for signed degrees and needs no regularity.

For $R$ strictly above the line in $C$ take the lift $\alpha_R$ of the direction from $R$ on $K\setminus\{R\}$ with
$$
       \alpha_R(B)=\arg_-(B-R),\qquad \arg_-\in(-\pi,0).
$$
Then $\alpha_R(A)=\arg_-(A-R)+2\pi$. For $R\in E$ this follows by traversing $J$ then the lid from $A$ to $B$. Together they bound $K\cup\overline E$ positively, and the lid increment stays in the lower branch. Continue to $R\in G$ by paths on $J$.

Now allow $P=p$ anywhere on the supporting line. At noncollapsed hits keep $j$ and set
$$
             k=\frac{\alpha_R(S)-\arg_-(p-R)-\pi/4}{2\pi}.
$$
This integer is locally constant, and **$k=h+1$ at $A$, while $k=h$ at $B$**. The change of one is forced by the filled pocket.

## 2. The signed line counts

Use positive $G$ clock on $T$ followed by increasing $p$ as domain coordinates. For each $(k,j)$ count the degree of $(\delta(S),\delta(Q))$ in these coordinates. The three values are
$$
 \begin{array}{c|ccc}
   &p<0 & 0<p<L & L<p\\ \hline
   \text{degree} &N_{k-1}&N_k-N_{k-1}&-N_k\\
   \text{when }j=0 & k\ne1 & k\notin\{0,1\}& k\ne0 .
 \end{array}                                                        \tag{1}
$$
For $j\ne0$ all columns apply without restriction. For $j=0$ the last row lists exactly the classes used here. No $N_0$ for the zero pair is needed.

To see this, first grant the exclusions of §3. Take the product of $C$ with a closed interval of $p$ between consecutive slices, truncating the infinite ends beyond all possible hits since $P=S+i(Q-S)$. The selected zeros are compact and separated from all other zeros. A collapse would put $P$ on $T$, impossible. On the lateral boundary only the arc face over $T$ can contribute. At $p=0,L$ there is no such hit by square exclusion.

The total oriented boundary degree at zero is zero. The top and bottom contribute the final slice degree minus the initial one. The positive boundary of $C$ runs backwards along $G$, so the arc face contributes minus the line count. This proves (1) by §1. For continuous outputs, work in an oriented disk chart of $C$, isolate the selected zeros and regularize near them, including on the faces. Edge zeros and zeros on the isolating frontier are excluded by compactness. The signed boundary of the resulting regular inverse arcs has total zero, and the face degrees are unchanged.

## 3. Which labels cannot escape

For $j\ne0$ the empty quadrant argument of L158 suffices with **only $S,Q$**. Indeed in a noncollapsed limit at the lid or either endpoint, their increment must be principal by the supporting half-plane. In a collapsed limit along shrinking cuts, both points are in a small disk-chart cap about the endpoint, connected even after removing the pole. The local empty quadrant confines their lift to a branch of width $3\pi/2$. A nonprincipal increment congruent to $\pi/4$ needs at least $7\pi/4$.

For $j=0$ write
$$
 P=p,\quad R=(p-x,y),\quad S=(p+y,x),\quad Q=(p-x+y,x+y).
$$
At hits $x\ge0$, and away from the lid $y>0$. Thus $\phi=\arg_-(P-R)+\pi/4$ is in $[-\pi/4,\pi/4)$. At a noncollapsed limit on the lid the lift at $S$ tends to the ordinary upper-half-plane argument. Normalize at $B$ for a limiting pole other than $B$ and at $A$ for a pole tending to $B$, then continue along disk-chart paths away from that limiting pole. The limiting argument agrees with the limit of $\phi$ since they agree modulo $2\pi$. Thus $k=0$ in this case. This also gives the ordinary continuation on the open lid itself.

It remains to exclude collapsed sequences on shrinking cuts with $k\ne0$. We give the branches explicitly, using the two cases at each end of L158 §2. Work on the small connected cap containing the local endpoint and the targets, punctured at the pole if necessary.

* At $A$ in Case 1 the cut has positive abscissa and the lower right quadrant is empty locally. The branch $[0,3\pi/2]$ contains the prescribed value at $A$ and no $\phi+2\pi k$ with $k\ne0$.
* At $B$ in Case 1 the lower left quadrant is empty locally. Use $[-\pi/2,\pi]$, since the cut is to the left of $B$. In Case 2 the upper left quadrant is empty locally. Use $[-\pi,\pi/2]$. Both contain the prescribed value at $B$ and again give $k=0$.
* At $A$ in Case 2 locally $K$ lies in the left half-plane. Since $Q-R=(y,x)$, the pole must have negative abscissa and lie on the horizontal part of the cut. The empty upper right quadrant forces $x=0$. But then $Q=R+(y,0)$ is strictly farther right on the cut before its bend at $(y,y)$, disjoint from $K$. This excludes collapse in this case altogether.

Finally, the left column of (1) also uses $k=0$ when $j=0$. For $p\le0$, the inequality $p-x\le0$ excludes the middle lid, the cut at $B$ and Case 1 at $A$. A sequence on shrinking Case 2 cuts at $A$ would have $p-x\to0$, so $p,x,y\to0$, the collapse just excluded. This proves all the required exclusions with sufficiently small fixed cuts. We make no assertion about extra contacts on the discarded end arcs.

## 4. Distinct exterior squares

A nonzero $N_h$ gives nonzero counts before and after the chord, with $k=h+1$ and $k=h$ respectively. When $j\ne0$ a nonzero finitely supported sequence has at least two nonzero consecutive differences, at its first nonzero index and just after its last. For $j=0$ take the most negative nonzero index as $k$, or one above the most positive nonzero index if there are no negatives. This supplies at least one allowed nonzero difference. The argument also works modulo two.

On the line $P$ cannot be in the open interior of $K$ by support, or on $\Gamma$ by square exclusion. The unique exterior vertex determines the geometric labeling, so different intervals or distinct $k$ values give different squares. In particular the first interval requires $R_x<0$, and the last requires $S_x>L$.

## 5. Exact check with and without cancellation

For polygons one can test (1) with separate endpoint sequences $N_h^A,N_h^B$. Replace $N_{k-1}$ by $N_{k-1}^A$ and $N_k$ by $N_k^B$ throughout. The line calculation needs only absence of the indicated endpoint squares. Near a polygonal support endpoint the disk is locally a convex wedge, so no nonzero pair at that endpoint is lost to collapse. For $j\ne0$ the same wedge prevents collapse anywhere in the line calculation. For $j=0$ the checker uses the whole open gap. Here too no extra **selected** arc hits can accumulate at either endpoint.

Indeed near $B$ at a pole $R$ on the final straight edge the local wedge lies to the left of $R\to B$. Thus $\alpha_R(S)$ is between $\alpha_R(B)$ and $\alpha_R(B)+\pi$, giving $k=0$. A collapsing hit there cannot be in the left column. At $A$ write $\theta=\arg(R-A)\in(0,\pi)$ on the first edge. The lift lies in $[\theta,\theta+\pi]$ by the left side of that edge and normalization at $A$. This permits only $k=0,1$, neither used in the middle column. A collapsing hit there cannot be in the right column. In the left column $R_x\le0$ gives $\theta\ge\pi/2$, also excluding $k=0$.

In the [18-vertex example](../LIDJUMP.md) the two endpoint sequences agree, with sole nonzero entry $N_0=-1$ for $j=-1$. The direct counts are
$$
 \begin{array}{c|rrr}
  (k,j)&\text{before}&\text{lid}&\text{after}\\\hline
   (0,-1)&0&-1&1\\
   (1,-1)&-1&1&0
 \end{array}
$$
The two lid hits cancel if their labels are dropped. There are three hits before the chord with signs $-1,+1,-1$. Moving one vertex as in the tests changes only the second endpoint sequence, and the direct count changes accordingly. These are local checks on polygons with squares. The line counts give necessary conditions for the odd diagonal case, leaving the comparison with the side count open.
