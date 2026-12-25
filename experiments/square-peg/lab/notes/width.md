# A33 · Thin nested convex bodies without a common axis

Status: Proof draft

The two boundary profiles of a thin convex body can have different slopes. The useful identity is that the horizontal displacement on **each** row of an unclamped candidate is the same, even at the intermediate four-equation test before a square is known. We use this to add a lower bound on one slope to a lower bound on the other. The height of the whole section then controls the sign. A separate estimate rules out errors from a clamped corner at a steep end.

## 1. Statement

Let $K_t$, $0\le t\le1$, be a Hausdorff-continuous family of compact convex sets increasing by inclusion, starting at a point, with nonempty interior at every positive time. Denote diameter by $D(t)$ and minimum width by $B(t)$, the minimum distance between parallel supporting lines. Assume
$$
 D(t)\ge10^9 B(t)\qquad (t>0).
$$
A Jordan arc $z(t)\in\partial K_t$ either contains a square or is Liouville regular. Consequently Jordan curves formed by finitely concatenating such arcs and Liouville regular arcs inscribe squares. The numerical factor is chosen for slack. We use no continuous choice of a diameter direction and no reflection symmetry.

The proof builds on [A32](convex.md), especially the time partition and its moving measurement estimate. The new points are the choice of a frame per block, the reference chord, the unequal profile estimates and the treatment of clamps. We include details of the changes in constants.

## 2. Frames and partitions

Both $D,B$ are continuous and nondecreasing by compactness and the support function formula. On the interval from the first hit of $b=2^{-k} B(1)$ to the first hit of $2b$ by $B$, split again when $D$ doubles from its value at the start of a block. Ignore any empty pieces. Thus on one block, after rescaling lengths by $b$, we have
$$
 1\le B\le2,\quad D_0\le D\le2D_0,\quad D_0\ge10^9.
$$
Take the horizontal axis along one diameter segment of length $D_0$ at the block start. All bodies contain this segment. The final area is at most $2D\le4D_0$, by a containing rectangle of width $B$ with other side at most $D$. Two triangles on the segment with vertices at the top and bottom of the final body have total area $D_0$ times half the vertical span. Hence all bodies in this frame lie in one horizontal strip of height at most 8. Their horizontal spans $L$ satisfy $D_0\le L\le D$. The largest vertical section length of each body is at least 1. Indeed the support function of $K-K$ in every unit direction equals the width in that direction, so this difference body contains the closed disk of radius $B$ about zero.

Apply the grid argument of A32 §2 with $s=2^j$, $0\le j\le J=\lceil\log_2(2D_0)\rceil$ and $\eta_j=10^{-26}(1+j)^{-4}$. Use **both** the upper height and the negative of the lower ordinate, each concave and nondecreasing with time, each with range of length at most 8. The projection endpoints move outwards, with total displacement equal to the increase $\Delta L$. On each piece let $l,r$ be the initial supports in the horizontal direction and $L=r-l$. We require each support to move at most $1/128$. At either end use the physical coordinate $u$ measuring horizontal distance inward from the initial support. For both profiles the growth is at most $\eta_j$ on
$$
  s/4\le u\le 2s,\qquad L-u\ge s/8 . \tag{1}
$$

Indeed, make preliminary cuts at increases $s/128$ of the span. Use the two initial grids on each resulting interval as in A32, out to distance $2s$ from the respective support and at least $s/16$ from both supports. Take mesh at most $\eta_j s/1024$. The slopes there have magnitude at most $128/s$ by concavity. The physical points of (1) are in the grid intervals since a support has moved at most $s/128$ when the piece starts. Each of $O(1/\eta_j)$ grid readings grows continuously by at most 8. Cut whenever their sum grows by $\eta_j/2$. Interpolation by the slope bound gives (1). Refine for all $j$. As in A32 the number of pieces is
$$
 O\big((1+J)^9+\Delta L\big).
$$
The increase $\Delta L$ in a block is at most its increase in diameter, since initially $L=D_0$ and finally $L\le D$. Returning to original units and summing over blocks gives at most
$$
 C\left[(1+\log(D(1)/b))^{10}+\frac{\Delta D_k}{b}\right] \tag{2}
$$
pieces on the width band, with $\Delta D_k$ its total diameter increase. The number of blocks was at most $1+\log_2(D(1)/b)$.

## 3. A fixed chord for each piece

For the remainder of the geometric argument work in block units. Put $\epsilon=1/8$. Join the midpoints of the two initial vertical sections at $x=l+\epsilon,r-\epsilon$ by a straight reference chord. Its line $y=\ell(x)$ has slope $\tau$ with $|\tau|<10^{-8}$. Every point of this chord is interior to the initial body, hence to every later body of the piece. Use the midpoint of the chord as a fixed angular center. The two profiles $F_{1,t},F_{2,t}$ are the upper ordinate minus $\ell$, and $\ell$ minus the lower ordinate. Their sum $H_t$ is the length of the vertical section. Write $F_i,H$ for initial values. Each $F_{i,t}$ is concave, nondecreasing in time on the old projection and positive on $[l+\epsilon,r-\epsilon]$. Its growth satisfies (1). For coordinates closer to an end than $\epsilon$ the profiles may have either sign.

If the angular oscillation about this center reaches $4\pi$, extract a passage through a full turn, measured from the direction of the chord. As in A32 §3 this gives one crossing above and one below its line, oriented from left to right with endpoints on the line and strict signs in between. Their left endpoints have $x<l+\epsilon$ and their right endpoints have $x>r-\epsilon$, since the chord is interior. They may visit a vertical face. At a crossing point use height $h_1=y-\ell(x)$ above or $h_2=\ell(x)-y$ below. These heights are nonnegative and bounded above by the corresponding profiles. Equality holds at interior abscissas of the reference chord, where the line separates the two boundary points of that section.

Use the four horizontal updates from A32 §3 with the **actual** ordinates $y$ in the orthonormal block frame. The reference line is used only for estimates. The two diagonal offsets $d_1,d_2$ are the half differences of upper and lower ordinates on the opposite diagonals. They occur in swapped order on the two rows. The target abscissas are $c-d_i$ on the left and $c+d_j$ on the right. We choose all test centers so that the retained row endpoints strictly straddle them. The following bounds hold at any fixed point of the time updates.

* $|d_i|\le4$, and $|x-c|\le4$ for all four points, since clamping can only bring the point closer to $c$.
* Each $d_i$ is half a sum of two nonnegative heights plus an error at most $4|\tau|<4\cdot10^{-8}$. In particular $d_i\ge-4\cdot10^{-8}$.
* Without clamps, the horizontal length from left to right in both rows is $d_1+d_2$. The reference line contributes zero to $4W_y$. With clamps its contribution has absolute value at most $16|\tau|$.

Here $4W_y$ is upper right minus upper left minus lower right plus lower left, using actual ordinates. We need it positive at the left test and negative at the right, and nonzero at any clamp between them. We give the estimates at a right end. Horizontal reflection, relabeling right and left, treats the other end. Inward then refers to the right pair instead of the left pair.

## 4. High tips and clamps

Use $u=r-x$ and $w=r-c$ at the right. If $H(128)\ge3/4$, take $w=1/4$ for the test and leave this end of each crossing untrimmed. We analyze the whole range $1/4\le w\le5$. The opposite test is far away as checked in §6.

On the portion from the moving right support through $u=12$ all secant slopes of either profile in $u$ are bounded below by $-10^{-7}$. Indeed compare to the opposite support by concavity, using ordinate range at most 8 before subtracting the line, distance at least $L-12$ to the opposite support and $|\tau|<10^{-8}$. At $u=\epsilon$ both initial profiles equal $H(\epsilon)/2\ge(3/4)\epsilon/256$ by concavity of $H$. Thus throughout $[\epsilon,10]$ both initial profiles exceed $.00035$.

At a fixed point of the four time updates each inward point is unclamped, at $u\in[w-4\cdot10^{-8},w+4]$. Its height is therefore greater than $.00035$. Each diagonal joins one inward and one outward point, so $d_1,d_2>.00017$. In particular the inward points have $u>w$ and the outward ones $u<w$. In row $i$ write $m_i=F_i(w)$. The inward height is at least $m_i-10^{-6}$ and the outward height at most $m_i+10^{-6}$, by the secant bound and (1) at $w$ (choose a dyadic $s$ containing $w$ in the specified range). At a clamp the outward height in that row is zero, so its loss already exceeds $.00035$. This dominates both the possible gain in the other row and the reference line error. Hence $W_y<0$ at any such clamp. For $w>5$ a right clamp is impossible.

It remains to check the test $w=1/4$ without clamps.

* If $H(w)\ge.6$ and $W_y\ge0$, the outward heights together are at least the inward sum. Each must be at least $m_i-3\cdot10^{-6}$. Each offset would exceed $.29$, forcing the desired outward abscissa past $r+.04$ although the support moved at most $1/128$.
* If $H(w)<.6$, suppose again that $W_y\ge0$. As above each outward height is at least $m_i-3\cdot10^{-6}$, and each inward height is at most $m_i+3\cdot10^{-6}$ by the same sum comparison. Both offsets differ from $H(w)/2$ by less than $4\cdot10^{-6}$. Since $H(w)\ge.75 w/128$, their maximum $d_{\max}$ is less than twice their minimum $d_{\min}$.

For this second case, every outward secant slope from $u<w$ to $w$ for row $i$ is bounded below by
$$
 \lambda_i=\frac{F_i(128)-F_i(w)-10^{-26}}{128-w}
$$
by concavity and (1), even when the profile near the moving support has grown. We have $\lambda_1+\lambda_2>.001$ and each $\lambda_i\ge-10^{-7}$. For the latter use the same comparison to the opposite support, now out to 128. In row $i$ the outward height is at most $m_i+10^{-26}-\lambda_i d_{\rm out}$ and the inward height at least $m_i-10^{-7}d_{\rm in}$. The inward sum minus the outward sum is therefore at least
$$
 .001d_{\min}-4\cdot10^{-7}d_{\max}-2\cdot10^{-26}>0 .
$$
The reference line cancels in this comparison. This contradicts $W_y\ge0$ and finishes the high tip test.

## 5. Long tapers with unequal slopes

If $H(128)<3/4$, let $p$ be the distance from this end to a maximum of $H$, using the same physical maximizer at both ends. Then $p>128$ by concavity and $\max H\ge1$. As in A32 §5, telescope the increases of $\max(H,7/8)$ on successive dyadic intervals up to $p$. For some $s=2^j$, $j\ge7$, with $s<p$ and $s'=\min(2s,p)$,
$$
 H(s')-H(s)\ge\gamma_j=\frac{1}{100(1+j)^2},\qquad
 H(s')\ge7/8,\qquad H(s)\ge7/16.
$$
The last inequality follows by concavity. On $[s/2,3s/4]$ each profile in row $i$ at any time has all secant slopes at least
$$
 \lambda_i=\frac{F_i(s')-F_i(7s/8)-\eta_j}{s'-7s/8}
$$
by (1) at $7s/8$, monotonicity in time at $s'$ and concavity. The sum of these lower bounds is at least $\gamma_j/(2s)$ because $H(7s/8)\le H(s)$. One of the slopes can be negative.

Place $\lfloor s/40\rfloor\ge s/80$ adjacent windows of length 10 in this interval. On each row associate to every window the time interval between the first hits of its two edges, in left-to-right traversal order. When treating the left end instead, use last hits on the already right-trimmed rows. These time intervals have disjoint interiors on each row and are ordered monotonically or in reverse with respect to the window centers.

For each row the sum of the increases of its profile at the window centers over the associated intervals in original time is at most $1000\sqrt{\eta_j}$. Here is the moving measurement calculation. With $E_t=F_{i,t}-F_i$, one has $0\le E_t\le\eta_j$ on $[s/4,7s/8]$. As in A32 (5), telescope the increases in time order. The first and last terms cost at most $2\eta_j$. Between consecutive intervals with centers $v,v'$ and respective terminal and starting times $t\le t'$, use
$$
 E_t(v)-E_{t'}(v')\le E_t(v)-E_t(v').
$$
The spatial intervals between consecutive centers have disjoint interiors. On them a common almost-everywhere bound for $|E_t'|$ for this finite list of times is
$$
 F'_{i,+}(u-h)-F'_{i,+}(u+h)+2\eta_j/h,\qquad h=s\sqrt{\eta_j}.
$$
This follows by bounding the derivatives by the forward and backward secant slopes and using (1). The derivative of the reference line cancels in the difference of translated derivatives. Before subtracting that line the initial profile has absolute slopes at most $128/s$ in this region, so integrating the two translates costs at most $512h/s$ by cancellation. The other term costs at most $2s\eta_j/h$. This proves the asserted bound.

Consequently there is one window where the sum of the two row increases, each measured at its center $w$, is at most
$$
 160000\sqrt{\eta_j}/s < .01\gamma_j/s . \tag{3}
$$
Use its center for the test and end each crossing at the first hit of the right edge of the selected right window. At a left taper start each crossing at its last hit of the left edge of the selected left window. Every retained visit to the interior of the chosen window is in the corresponding measurement interval.

At this test there are no clamps since the clearance is 5. Every corner is in that window. Both offsets exceed $.08$. Indeed the initial height in row $i$ anywhere within 4 of $w$ is at least $.8F_i(w)$, by concavity toward $\epsilon$ or $L-\epsilon$, both at distance greater than 31 from $w$. Later profiles dominate these heights. Each diagonal pairs the two rows, $H(w)\ge7/32$, and the error in the half sum is below $4\cdot10^{-8}$.

Compare the inward and outward heights in one row through the center coordinate $w$. The inward difference from its own time's profile at $w$ is at least $\lambda_i d_{\rm in}$, and the difference from the outward point to its own center reading, measured inward, is at least $\lambda_i d_{\rm out}$. The two center readings differ by at most the corresponding increase in (3). Thus the inward sum minus the outward sum over both rows is at least
$$
 (\lambda_1+\lambda_2)(d_1+d_2)-.01\gamma_j/s>0 .
$$
This uses equality of the two horizontal lengths. The affine reference line cancels, giving $W_y<0$ on the right test. On the left the sign is reversed.

## 6. The square

Use the right selection first. The taper windows at each end occupy at most three quarters of the distance to the common maximizing point. The high tip tests are within $1/4$ of their supports. The test regions are therefore separated by at least $L/4-1$, even if the maximizing point is very close to one support. A right truncation leaves all the required left windows reachable and a left truncation preserves the right-window estimates. Any truncated endpoint has clearance at least 5 from every allowed center. At a remaining untrimmed endpoint a clamp excludes $W_y=0$ by §4.

Apply the center update of A32 §3, adding $W_y$ and clipping the center to the interval between tests. The four time updates and this update form a continuous self-map of a compact box. Brouwer gives a fixed point. The strict face signs place the center in the interior. Hence $W_y=0$, and now no time is clamped. The actual horizontal equations give $W_x=0$ and $V$ equal to the positive quarter-turn of $U$ in the notation of A32. Thus the corners form a square. It cannot collapse, as both row times on each path are interior and the two paths are on strictly opposite sides of the reference line. It follows that in the absence of a square the angle oscillation on each piece about its chosen interior center is less than $4\pi$.

## 7. Passing through the shrinking bodies

Apply A32 §7 on $[\delta,1]$ about any fixed $o_\delta$ interior to $K_\delta$. The centers of the individual pieces need not agree with $o_\delta$. The segment between the two centers stays interior at every time in their common interval. Their lifted angle difference can therefore be chosen in $(-\pi,\pi)$ on it. On each piece the oscillation about $o_\delta$ is below $6\pi$.

For clarity use the rotation invariant form centered at $o=o_\delta$,
$$
 \lambda_o=\tfrac12((y-o_y)\,dx-(x-o_x)\,dy).
$$
The difference $y\,dx-\lambda_o$ is the differential of
$\tfrac12(xy+o_y x-o_x y)$. This term telescopes over all pieces. On the smooth radial approximations of A32 §7, $\lambda_o=-R_n^2\,d\alpha_n/2$. The angular antiderivative estimate there bounds the absolute increment of its primitive on any subinterval of one piece by $8A_n$ at the final time, where $A_n$ is the approximating area. This bound passes to a limiting primitive on $[\delta,1]$. Existence and equicontinuity there follow from the same calculation as A32, using uniform continuity of the lifted angle and of $A(t)=|K_t|$.

In original units $A(t)\le 2bD(1)$ throughout a band. By (2) the increments of the centered primitive over any part of the tail $k\ge m$ are bounded uniformly in $\delta$ by
$$
 C' D(1)\sum_{k\ge m}
 \left[b_k(1+\log(D(1)/b_k))^{10}+\Delta D_k\right],
 \qquad b_k=2^{-k}B(1).
$$
This tends to zero since $D$ is continuous, nondecreasing and starts at zero. The exact term also has vanishing increments on the tail by continuity and boundedness of the centers. Away from zero the compact-interval estimates are uniform as $\delta\downarrow0$, because $o_\delta\to K_0$ and injectivity bounds the distance from $z(t)$ to that point away from zero there. The last compact interval after the first hit of $B(1)$ causes no issue. The constant extension, Arzelà–Ascoli and reparametrization argument of A32 §7 gives Liouville regularity of the whole arc. The concatenation conclusion follows from [Asano–Ike, Proposition 2.7 and Theorem 1.1](https://arxiv.org/abs/2609.11598v3).

## 8. A criterion on the arc alone

Suppose the Jordan arc has a tangent line at its starting point in the following weak sense. The distance from $z(t)$ to that line, divided by $|z(t)-z(0)|$, tends to zero as $t\downarrow0$. Suppose also that at every time the point $z(t)$ lies on a supporting line of the path traversed up to that time. Then the same alternative holds. No convex family has to be supplied in advance.

Indeed take $K_t$ to be the closed convex hull of $z([0,t])$. These hulls vary continuously in Hausdorff distance by uniform continuity of the arc and the distance bound for taking convex hulls. The supporting line condition puts $z(t)$ on the boundary. If $R_t$ is the largest distance to the starting point on the prefix, the entire prefix is at distance $o(R_t)$ from the tangent line, uniformly as $t\downarrow0$. Hence $B(t)=o(R_t)$, while $D(t)\ge R_t$. Thinness is needed only near zero. After a positive time with nonempty interior, the compact-interval part of §7 gives regularity without any thinness assumption. This proves the assertion when each positive prefix is noncollinear.

If the entire arc is collinear it is a segment up to parametrization. Otherwise, if there is a nontrivial initial straight portion, let $t_0$ be the last time with a collinear prefix. The hulls have nonempty interior just after $t_0$, and $B(t)\to0$ while $D(t)\to D(t_0)>0$ as $t\downarrow t_0$. Apply the width bands to this end of the remaining arc. The proofs in §§2–6 use only positive width on each band. In §7 the sum of the diameter increases on the tail tends to zero by continuity at $t_0$, even with a nonzero initial diameter. Choose interior centers tending to the midpoint of the initial segment, for example by mixing that midpoint with an interior point with a coefficient tending to zero on the latter. Injectivity keeps the subsequent arc away from this midpoint. The same centered primitive estimate gives regularity up to $t_0$ if no square exists, and the initial straight piece can be rejoined by Asano–Ike Proposition 2.6.

The supporting line hypothesis concerns **all** previously visited points. A tangent at the start by itself does not yield the argument.

## Scope

Inclusion and uniform thinness are essential hypotheses of this argument. The deeply nested excursion domains of [A28](depth.md) need not be convex. Even replacing them by their convex hulls would require proving that the observed arc runs on the boundaries of those hulls. This step is open here.

[Exact width and section checks on polygonal snapshots](../WIDTH.md)
