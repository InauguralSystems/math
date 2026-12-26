# A90 · Changing color on each arm of a diameter

Status: Proof draft

Let $p$ be a positive Jordan traversal of period one, with trace $\Gamma$ and interior $\Omega$. Assume there is no inscribed square in any order. A pair $A,B$ is **mutually farthest** if each is a farthest point of the other on $\Gamma$. This includes all diameter pairs.

**Claim.** On each closed arm between mutually farthest points there is a pivot $P$ with two distinct farthest points $Y,Z$ for which **exactly one** of the two switch integers of [A88](farthest.md) is odd. At this same pivot the signed difference of the split counts below is odd. In particular there is a triangle
$$
 U=P+i(Q-P),\qquad R=U+Q-P\in\Omega,
$$
with $U,Q$ on $\Gamma$, exactly one on the open arc between $Y,Z$ avoiding $P$. Both are at the same distance from $P$, strictly less than $|P-Y|/\sqrt2$.

For a diameter pair there must be at least two distinct such pivots in total, including one in an **open** arm. If neither diameter endpoint has a farthest tie, there is one in each open arm. We allow ties with any number of points, including ties persisting along whole intervals. Section 3 gives an ordered integer identity stronger than the parity assertion.

## 1. Colors and signed differences at a fixed vertex

Use the notation of [A89 §1](crossarms.md). Write $k(A,B)=k_+(A,B)$ for the exchange count on an ordered excluded pair. Thus
$$
            k(A,B)+k(B,A)=W,\qquad W\text{ odd}.                \tag{1}
$$
Color the direction $AB$ by $k(A,B)\bmod 2$. Opposite directions have different colors. Any pair $P,Y$ with $Y$ farthest from $P$ is excluded. In both completions as a side, the added point diagonally opposite $P$ has distance $\sqrt2|P-Y|$ from $P$, larger than the maximum on the closed disk.

Here is a convenient lift. In the strip $s<t<s+1$ lift the argument of $f(p(s),p(t))$ of A89 to real turns. On excluded pairs subtract the fixed continuous branch on the complement of the closed positive quadrant to obtain an integer $h(s,t)$. Advancing both times one lap adds $W$. For $A=p(s), B=p(t)$,
$$
                k(A,B)=h(t,s+1)-h(s,t).                        \tag{2}
$$
Indeed any exchange schedule of A89 joins these lifts. In particular any path of time pairs between the same lifts gives the same count, even outside the exchange rectangle. This also proves local constancy on the excluded locus.

Fix a pivot $P$. Suppose $PY$ and $PZ$ are excluded, with $P,Y,Z$ distinct. The chord $YZ$ is unrestricted. Let $I$ be the open arc between $Y,Z$ avoiding $P$ and $J$ the open complementary arc. Put $\epsilon=1$ when $Y\to Z$ on $I$ is forward and $-1$ otherwise. On the split contacts of [A82](split.md) use the equation
$$
                 p(u)-P-i(p(q)-P)=0,
$$
restricted to $R\in\Omega$, with the real domain coordinates in order $(u,q)$. Let $d_U$ be its degree on $I\times J$ and $d_Q$ on $J\times I$. Endpoints are excluded by the chord conditions. The zeros selected here are compact, as in A82 §2. Then
$$
  \Delta_P(Y,Z):=\epsilon(d_U-d_Q)
                    = k(P,Z)-k(P,Y).                            \tag{3}
$$

To check the signs take $\epsilon=1$. While the neighbor moves along $I$, let $n_+$ be the winding for pivot first and $n_-$ for pivot second, closed outside the closed positive quadrant. Equation (2) gives the right side of (3) as $n_--n_+$. For pivot first, call the moving vertex $Q$. Entry of $U$ with the other corner strictly inside has sign **minus** in the winding, since it crosses the positive vertical axis toward the right. Its residual degree uses $(q,u)$, also a minus relative to our chosen order. Thus $n_+$ counts all $Q\in I$ in the chosen orientation. For pivot second the moving vertex is $U$. Entry of $Q$ with the other corner inside has sign plus in the winding and uses $(u,q)$. Solving for $Q$ multiplies the residual by the nonzero complex number $i$, preserving orientation. Thus $n_-$ counts all $U\in I$. These entry calculations are [A60 §2](orders.md) on a path with endpoint closures avoiding both positive rays. They allow nonisolated contacts by the same isolating neighborhoods and perturbation. The terms with both times in $I$ cancel in the difference. Backwards motion negates both windings, proving (3).

In particular for farthest ties oriented from old point $Y$ to new point $Z$, the two windings of A88 satisfy
$$
                \nu_- -\nu_+ = \Delta_P(Y,Z).                   \tag{4}
$$
The difference calculation in (4) itself requires only that the two moving sides over this arc encounter no square. For any split contact $|P-R|=\sqrt2|P-U|=\sqrt2|P-Q|$ is strictly less than the farthest radius since $R$ is interior.

## 2. Triangles and cycles of excluded chords

Orient each excluded pair in the direction of odd color. On three marks joined pairwise by excluded chords the A82 parity at a pivot is one exactly when it has one incoming and one outgoing edge, by (3). Thus a directed triangle gives three odd pivots. In a transitive triangle only the middle pivot is odd.

More generally let distinct marks $P_j$ form a cycle of $m\ge3$ excluded edges, in any listing order. Only consecutive edges, including the closing edge, need be excluded. Write
$$
       D_j=\Delta_{P_j}(P_{j+1},P_{j-1}),\qquad
       b_j=k(P_j,P_{j+1}),
$$
with indices modulo $m$. Then
$$
        D_j=W-b_j-b_{j-1},\qquad
        \begin{cases}
          \sum_j D_j\equiv1\pmod2 & m\ \text{odd},\\
          \sum_j(-1)^jD_j=0       & m\ \text{even}.
        \end{cases}                                               \tag{5}
$$
The first equality follows from (1) and (3), and summing gives the tests. In particular an even cycle has an integer test. A violation forces a square, even if the prescribed cycle does not visit a diameter.

## 3. An ordered sum on each arm

Choose lifts $a<b<a+1$ of mutually farthest $A,B$. On the closed arm with pivot clock in $[a,b]$ there is a **finite list of ties in strictly increasing pivot order**, using at most one tie at each endpoint, with
$$
           \sum (\nu_+,\nu_-)=\big(k(A,B),k(B,A)\big).             \tag{6}
$$
On the other closed arm, read forwards from $B$ to $A$, there is such a list with the two entries interchanged. The choices on the two arms need not be unique.

For the proof keep the whole closed farthest correspondence in the strip over $[a,b]$. This set is compact since the farthest radius is at least half the diameter. Record the two integers
$$
                 H(s,t)=\big(h(s,t),h(t,s+1)\big)
$$
at each pair. By (2), the first coordinate change along a tie is $\nu_+$ and the second is $\nu_-$. This uses only subtraction of the same endpoint branches. The half-plane closures of A88 lie outside the closed positive quadrant here. Write $E(s)$ for the finite set of values above $s$. Each $s$ has an open interval neighborhood $N_s$ in which $E(r)\subset E(s)$. Otherwise compactness and local constancy would give a missing value at $s$.

Partition $[a,b]$ into finitely many closed subintervals with disjoint interiors, each carrying a tag $s$ in the interval such that the entire interval lies in $N_s$. To see existence, bisect any interval with no such partition, keeping a failing half. The nested limit point itself is an admissible tag for every sufficiently late half, a contradiction. At the partition nodes choose arbitrary available values, prescribing $H(a,b)$ and $H(b,a+1)$ at the two ends. Each consecutive pair occurs in the same fiber above its tag. If the values differ, select a tie in that fiber with those values. Combine repeated consecutive tags first by keeping just their outer node values. The tie differences telescope to
$$
 H(b,a+1)-H(a,b)
    =\big(k(A,B),W-k(A,B)\big),
$$
which proves (6). In fact the same proof works for any closed subcorrespondence of excluded pairs meeting every pivot fiber on the arm and containing the two specified endpoint pairs, defining the two switch integers using the excluded closures as in §1.

As the sum of the coordinates in (6) is odd, some tie has exactly one odd entry. This proves the closed-arm assertion. By (4) it has odd split difference. The list is an identity of integers. It does not assert that adjacent choices in a fiber can be continued through the intervening pivot intervals.

## 4. Why both tips cannot absorb the changes

Call a pivot a change point if the colors to its farthest points are not all equal. By (4) this is exactly the odd split condition for some tie. Suppose $A,B$ are a diameter pair and neither open arm has a change point. Then each open arm has a constant outgoing color over all its farthest choices. Indeed on every compact subarc this follows from closedness of the farthest correspondence and local constancy on its graph, as in §3. At a tip every color from an incident arm must occur at some farthest choice by taking limits.

If the arm colors are equal to $e$, every other farthest choice from either tip has reverse color $e$ since that pair also attains the diameter. Thus the only way to have outgoing color $e$ at both tips is that both $AB$ and $BA$ have color $e$, impossible.

If the colors differ, let $I$ be the open arm whose color equals that of $AB$, and $J$ the other. At $A$ the other color must occur, requiring a diameter partner $C$ in $I$ by reversal. Similarly $B$ must have a diameter partner $D$ in $J$. But $AC,BD$ then join nonalternating pairs of support points in cyclic order. The hull order agrees with the curve order up to reversal by [A85 §1](faces.md). All four points are extreme, since a farthest point cannot be a nontrivial convex combination of points in the same closed ball. These two segments therefore cannot intersect.

On the other hand two diameter segments with four different endpoints must cross. Normalize one to $0,1$. Every other point has real part strictly between 0 and 1. For two points on the same closed side of this line, let $Z$ have larger absolute height. The distance between the two points is strictly less than the larger distance from $Z$ to the two tips, by comparing horizontal and vertical differences separately. Thus the other diameter must have its ends on opposite sides, proving the contradiction.

Some open arm contains a change point. The other closed arm requires one as well, giving at least two distinct pivots. No discreteness of the set of diameter partners is needed.

## 5. A finite test and a size bound

For a polygon use the farthest envelope from A88, holding a maximizing vertex fixed on each open piece and moving to the next one along the tie arc at each change. On the first arm start with $B$ and end with $A$. Insert ties at either endpoint if the chosen one-sided vertex differs, including when the envelope has a persistent tie. Use the reverse prescription on the other arm. The resulting integer totals obey (6) in the square-free case, by telescoping $H$ along the actual schedule. On each fixed-vertex piece $H$ is constant. These paths may leave the exchange rectangle but stay in the ordered strip with the prescribed endpoints.

Take $\eta$ to be the minimum of $1/4$ and the least circular time distance in laps over both schedules. It is positive by compactness. If a switch encounters a square, either arm has an even sum of its two coordinates, or the two arm totals are not transposes, there is a square of side at least
$$
             \frac1{\sqrt2}\min_{\operatorname{dist}(s,t)\ge\eta}
                                                |p(s)-p(t)|.       \tag{7}
$$
For a direct hit this is immediate. For the parity test concatenate one schedule with its transpose, giving a winding-one loop. Apply [A85 §4](faces.md) to its even winding. For a discrepancy, one directed schedule and the transposed complementary schedule, translated by one lap if needed, have the same endpoints in the strip. Interpolate linearly between them. The forward gaps stay in $[\eta,1-\eta]$. If the two counts differ, the homotopy must meet a square, whose specified side already has at least the minimum in (7) before division by $\sqrt2$. The independent cycle test (5) carries no size assertion here.

The [polygon checker](../COLOR.md) finds arm totals $(1,1)$ and $(0,0)$ on the eight-vertex example. The full A88 totals $(1,1)$ pass the equal-odd test, whereas the two arm sums are even. Formula (7) gives squared side at least $32$. The four-cycle through vertices $0,1,4,6$ has successive differences $0,-1,1,0$. Its alternating sum is two, so reducing that test modulo two would miss the obstruction. These tests impose necessary conditions and do not exclude all Jordan curves.
