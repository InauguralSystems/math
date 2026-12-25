# A32 · Thin nested convex bodies with one reflection axis

Status: Proof draft

This extends [L44](elliptic.md) beyond ellipses. Rectangles and moving vertical end faces are permitted. A single reflection axis suffices, and the observed phase may reverse arbitrarily often.

## 1. Statement

Let $K_t$, $0\le t\le1$, be a Hausdorff-continuous family of compact convex sets increasing by inclusion, symmetric about the horizontal axis. Let $K_0$ be a point and $K_t$ have interior for $t>0$. Write
$$
 [l(t),r(t)]=\operatorname{proj}_xK_t,\qquad
 L(t)=r(t)-l(t),\qquad B(t)=\max_{(x,y)\in K_t}y.
$$
Assume $L(t)\ge2048 B(t)$ for all positive times. A Jordan arc $z$ following $z(t)\in\partial K_t$ either inscribes a square or is Liouville regular. Jordan curves formed by finitely concatenating such arcs and Liouville regular pieces therefore inscribe a square by Asano–Ike. The pieces may have separate axes and orientations.

On positive times take the continuous lift in radians
$$
 \theta(t)=\arg\left(z(t)-\left((l(t)+r(t))/2,0\right)\right).
$$
For $b_k=B(1)2^{-k}$, $k\ge1$, let $\Delta L_k$ be the increase of $L$ from the first hit of $b_k$ by $B$ to the first hit of $2b_k$. On that time interval a square-free arc satisfies
$$
 \operatorname{osc}\theta\le C\left((1+\log(L(1)/b_k))^9+\frac{\Delta L_k}{b_k}\right). \tag{1}
$$
In fact we partition it into at most the displayed bound in pieces with oscillation less than $4\pi$ each. Keeping the length term separate is important for unbounded aspect ratios.

## 2. A partition controlling both ends

Fix one interval from §1 and divide all coordinates by $b_k$. Thus $1\le B(t)\le2$, $L(t)\ge2048$. Write $f_t(x)$ for the upper boundary height on $[l(t),r(t)]$. It is nonnegative and concave, positive in the interior. The lower boundary has height $-f_t(x)$. At the two supports there may be vertical segments of boundary. At fixed $x$ the upper heights are nondecreasing with time whenever defined.

Put $J=\lceil\log_2(L(1)_{\rm original}/b_k)\rceil$, $s_j=2^j$ and $\eta_j=10^{-20}(1+j)^{-4}$ for $0\le j\le J$. We can cut into
$$
 O\left(\sum_{j=0}^J \eta_j^{-2}
                  \left(1+\frac{\Delta L_k}{b_k s_j}\right)\right)
 =O\left((1+J)^9+\frac{\Delta L_k}{b_k}\right) \tag{2}
$$
pieces with the following properties. On each piece write $l,r,L,f$ for the initial sides, length and profile. Each side moves by at most $1/32$. At either end measure horizontal distance $u$ inwards from the **initial** side and write $F_t(u)=f_t(l+u)$ at the left or $F_t(u)=f_t(r-u)$ at the right. Use $F$ for the initial function. For every $j$, throughout the piece,
$$
 0\le F_t(u)-F(u)\le\eta_j
 \qquad (s_j/4\le u\le 2s_j,\quad L-u\ge s_j/8). \tag{3}
$$

For each $s=s_j$ first cut into blocks with increase of $L$ at most $s/32$, using $O(1+\Delta L_k/(b_k s))$ blocks. The two outward shifts have sum equal to the increase of $L$. Freeze the sides at each block start. At either side cover the horizontal coordinates within $2s$ of that side inside the initial projection and at least $s/16$ from both sides by a grid of mesh at most $\eta_j s/256$, including the ends of the eligible interval. This takes $O(\eta_j^{-1})$ points. Ignore an empty interval. Throughout the block the Lipschitz bound on each such interval is $32/s$ for $f_t$, by concavity, range $[0,2]$ and distance from the sides. Grid readings are continuous in time by Hausdorff continuity and the interior slope bound on a neighborhood of the grid.

Split again whenever the sum of all grid readings has grown by $\eta_j/2$. This gives $O(\eta_j^{-2})$ pieces per block since the sum is bounded by twice the grid size and monotone. Each reading changes by at most $\eta_j/2$. The mesh and slope bound give change less than $\eta_j$ at every intermediate point. Take the common refinement for all $j$. A coordinate in (3) is in the appropriate frozen grid interval since the two sides shifted by at most $s/32$ between block and piece starts. The scale $s=1$ gives the asserted side motion. Adding the numbers of cuts proves (2) since $\sum_{j\ge0}(1+j)^8 2^{-j}$ converges.

## 3. Four horizontal equations with clamping at the ends

Fix a piece from §2. Suppose $\operatorname{osc}\theta\ge4\pi$. Reverse time for the extraction if needed, take a passage from the minimum to the maximum, and use a complete phase interval $[2k\pi,2(k+1)\pi]$ inside it. For each successive half-turn trim from the last hit of its initial phase before the first hit of its final phase. The open portions have strict vertical signs. A zero ordinate on the boundary occurs on a vertical support line by symmetry and convexity. Thus we obtain two crossings $P_\nu$ for $\nu=+1,-1$, each oriented left to right, with endpoints $(l(t),0)$ and $(r(t'),0)$ at their respective original times. They go from $x\le l$ to $x\ge r$. The original times are monotone along each crossing, though one may be decreasing. Use original increasing time for the profile order (3).

As in [A21](elliptic.md) choose one time on row $\nu$ for each corner $(\mu,\nu)$, where $\mu=+1$ means right and $\mu=-1$ left. For the chosen points write $U=\langle\mu P\rangle$, $V=\langle\nu P\rangle$, $W=\langle\mu\nu P\rangle$, with brackets the four-point average. For horizontal center $c$ put
$$
 G_{\mu\nu}=x_{\mu\nu}-c-\mu V_y+\nu U_y .
$$
Update each time by subtracting $G_{\mu\nu}$ and clamping to its parameter interval. The desired horizontal coordinate is $c+\mu d_{\mu\nu}$ where
$$
 d_{++}=d_{--}=\frac{y_{-+}-y_{+-}}2,\qquad
 d_{-+}=d_{+-}=\frac{y_{++}-y_{--}}2 .
$$
Each $d$ belongs to $[0,2]$. At a fixed point of these four updates each actual abscissa equals the desired one except possibly when its parameter is at a left endpoint and the desired value is at most that endpoint's abscissa, or at a right endpoint and the desired value is at least that endpoint's abscissa. Call these possibilities clamps, including equality.

We will choose tests $c_-<c_+$ and possibly shorten the paths at those ends. At every fixed point of the time updates we will show $W_y>0$ on the left test and $W_y<0$ on the right. We will also show that at any $c\in[c_-,c_+]$, a clamp rules out $W_y=0$. Brouwer on the time box times $[c_-,c_+]$, updating $c$ by adding $W_y$ and clamping, now gives a square. Indeed at a fixed point $c$ is interior, $W_y=0$, and all horizontal equations hold. Thus $W=0$, $V$ is the positive quarter-turn of $U$, and $U_x=V_y>0$. Strict positivity holds because the points are interior to the retained crossings and the rows have strict signs there.

At each test it suffices to show that the sum of the two absolute heights on the **inward** side exceeds that on the outward side. On the right test these are the left and right pairs respectively. The roles reverse at the left test.

## 4. An end with a high profile near the tip

At either end, if $F(128)\ge3/4$, test at distance $w=1/2$ inward and do not shorten the crossings at this end. We give the right-end argument. Reflection in a vertical line gives the left-end argument with the sign of $W_y$ reversed.

The opposite test is sufficiently far away, as checked in §6. More generally suppose the center is at distance $1/2\le w=r-c\le2$ from this side. Put $m=F(w)$. Concavity gives $m\ge(3/4)w/128>.0029$. At a fixed point of the time updates the inward pair is unclamped, at distances in $[w,w+2]$ from the right side and strictly inside the initial projection. Each of their absolute heights is the corresponding $F_t$ there. The outward pair can be clamped, in which case its clamped heights are zero. Otherwise each height is bounded above by the corresponding $F_t$ at a distance in $[-1/32,w]$. We allow this upper bound at a moving vertical face.

If $m<.6$, both inward heights are at least $m$ by concavity between $w$ and 128. Also $F_t(w)\le m+\eta_0$ by (3), so the slope of $F_t$ from any earlier argument to $w$ is at least
$$
 \frac{F_t(128)-F_t(w)}{128-w}>.001.
$$
Each outward offset is at least $m/2>.001$ since it involves an inward height. Thus every unclamped outward height is below $m+\eta_0-10^{-6}<m$. The inward sum strictly exceeds the outward one.

If $m\ge.6$, every inward height is at least $m-.002$, and every outward height at most $m+.003$. Indeed on the interval from the moving end to $u=4$ all secant slopes are bounded below by $-2/(L-4)>-.001$ by concavity toward the opposite end, and (3) applies at $w$. If an outward corner is clamped the other cannot match the inward sum. If $w=1/2$ and the outward sum were at least the inward one, each outward height would be at least $m-.007$. Thus each outward offset would exceed $.59$, placing its required coordinate beyond $r+.09$, although the entire passage is in $x\le r+1/32$. This is impossible without a clamp, already excluded in this comparison.

This proves the face sign for $w=1/2$. It also excludes zero $W_y$ at a clamp at this end anywhere in the center interval, since a clamp at the unshortened right end is impossible for $w>2$.

## 5. An end with a long taper

Suppose $F(128)<3/4$. Let $p$ be the inward distance to a point of maximum of $F$. Necessarily $p>128$, since a maximum of at least 1 at $p\le128$ would imply $F(128)\ge1-128/L>3/4$ by concavity toward the other end. Use the same physical maximizing point from both ends.

For some $s=2^j$, $j\ge7$, with $s<p$, and $s'=\min(2s,p)$,
$$
 F(s')-F(s)\ge\gamma_j=\frac{1}{100(1+j)^2},
 \qquad F(s')\ge7/8 . \tag{4}
$$
Indeed telescope the successive increases of $\max(7/8,F)$ from 128 to $p$, whose sum is at least $1/8$, greater than the sum of the $\gamma_j$. In particular $F(s)\ge7/16$ by concavity.

On $s/4\le u\le7s/8$, (3) gives $F\le F_t\le F+\eta_j$. On $s/2\le u\le3s/4$ each $F_t$ has secant slopes at least $\gamma_j/(2s)$. Compare its value at $7s/8$ to that at $s'$ using (4), $F(7s/8)\le F(s)$ and $s'-7s/8\le9s/8$. Slopes farther left are no smaller. In the test windows below the absolute heights are at least $7/32$ by concavity of $F$ between 0 and $s$.

### A bound for measurements at moving abscissas

Let $u_i$ be increasing coordinates in $[s/2,3s/4]$ and $[a_i,b_i]$ be time intervals in the piece with disjoint interiors, ordered in the same or the opposite direction. Then
$$
 \sum_i \big(F_{b_i}(u_i)-F_{a_i}(u_i)\big)\le 200\sqrt{\eta_j}. \tag{5}
$$
Here $a_i\le b_i$ in original time. Put $E_t=F_t-F$, so $0\le E_t\le\eta_j$. Index in increasing time, allowing the $u_i$ to decrease. For consecutive intervals,
$$
 E_{b_i}(u_i)-E_{a_{i+1}}(u_{i+1})
 \le E_{b_i}(u_i)-E_{b_i}(u_{i+1}).
$$
Telescope in time. The two end terms cost at most $2\eta_j$. The remaining differences are bounded by integrating $|E_{b_i}'|$ over disjoint spatial intervals.

Write $h=s\sqrt{\eta_j}$ and $g=F'_+$, the right derivative. At almost every $u\in[s/2,3s/4]$,
$$
 |F_t'(u)-F'(u)|\le g(u-h)-g(u+h)+2\eta_j/h.
$$
Sandwich the derivatives of both concave functions between the backward and forward secant slopes of step $h$, and use (3). All profiles have Lipschitz bound $32/s$ on this slightly enlarged interval. The common majorant integrates to at most $128h/s+2s\eta_j/h$ by cancellation of the two translates of the bounded monotone function $g$. This proves (5).

### Selecting a test window

Place $m=\lfloor s/24\rfloor\ge s/48$ adjacent windows of length 6 inside $[s/2,3s/4]$. On a right-end test take the time interval between the first hits of the two physical edges of each window on each row. On a left-end test use last hits on the paths already shortened at the right, as in L44. These time intervals are ordered and have disjoint interiors on each row, including after return to the original time orientation.

For each window with inward center $u_i$ charge the two changes in (5), using coordinate $u_i-.1$ on each row. Their sum over the windows is at most $400\sqrt{\eta_j}$. Choose a window of cost at most
$$
 \frac{19200\sqrt{\eta_j}}{s}<\frac{.1\gamma_j}{s}. \tag{6}
$$
Use its center for the test. At a right end shorten each path to finish at its first hit of the selected right edge. At a left end start each path at its last hit of the selected left edge. All remaining visits to the interior of the window lie in the time intervals used to compute its cost.

At that face there are no clamps since the endpoint clearance is 3 and every offset is at most 2. All points are in the window. Each offset is at least $7/32>.1$ by the height lower bound. In one row let $a,b$ be the earlier and later original times of the selected window interval. The inward absolute height minus the outward one is at least
$$
 F_a(u_i+.1)-F_b(u_i-.1)
 \ge .1\gamma_j/s - \big(F_b(u_i-.1)-F_a(u_i-.1)\big)>0,
$$
using the slope bound and (6). This proves the required face sign at a long taper.

## 6. Putting the two ends together

Perform the right-end selection first, then the left-end selection. A long-taper window lies within three quarters of the distance to the chosen maximizing point from its end. A short-end test is only $1/2$ from its end. Thus the two test regions are separated by at least $L/4-1$ before allowing for the width of the test windows. In particular any right truncation leaves all needed left windows reachable. Any left truncation retains the right-window estimates. A truncated endpoint always has clearance at least 3 from every allowed center and so never clamps. At an untruncated end a clamp rules out zero $W_y$ by §4. This proves all claims in §3. Therefore on a square-free arc each piece of (2) has angular oscillation less than $4\pi$, proving (1).

## 7. Area primitives for a nested convex family

Fix $\delta>0$ and an interior point $o$ of $K_\delta$ on the horizontal axis. Write $z(t)=o+R(t,\alpha(t))e_{\alpha(t)}$ on $[\delta,1]$, with $R$ the ordinary radial function of $K_t$ about $o$, $e_\alpha=(\cos\alpha,\sin\alpha)$ and $\alpha$ a continuous lift. The function $R$ is positive, continuous, periodic in angle and nondecreasing in time. For continuity, every boundary ray from the interior has a unique terminal point. Subsequence limits are terminal points by Hausdorff convergence and the uniform interior disk about $o$ (points strictly short of the terminal point are interior by convexity). The two centers defining $\alpha$ and $\theta$ are interior points joined by an interior segment. Hence $\alpha-\theta$ may be taken in $(-\pi,\pi)$, so the angular oscillation on each portion of a piece from §2 is at most $6\pi$.

Approximate $R$ uniformly by smooth positive periodic $R_n$ with strictly positive time derivative by convolution with a nonnegative mollifier after constant extension at both time ends and adding $t/n$. Approximate $\alpha$ uniformly by smooth $\alpha_n$. The paths
$$
 z_n=o+R_n(t,\alpha_n(t))e_{\alpha_n(t)}
$$
are smooth embeddings. Equality of directions forces strict increase of radii at that direction. If the angular velocity vanishes the radial speed is positive. Put $A_n(t)=\frac12\int_0^{2\pi}R_n(t,v)^2\,dv$. These areas converge uniformly to $A(t)=|K_t|$.

On $[a,b]\subset[\delta,1]$ the primitive differences satisfy
$$
 2\int_a^b y_n\,dx_n
 =[(x_n-o_x)y_n]_a^b-\int_a^b R_n(t,\alpha_n(t))^2\,d\alpha_n(t).
$$
Set $G_n(t,w)=\int_{\alpha_n(a)}^w R_n(t,v)^2\,dv$. The last integral equals
$$
 G_n(b,\alpha_n(b))-\int_a^b \partial_tG_n(t,\alpha_n(t))\,dt.
$$
If the angular oscillation is at most $8\pi$, the first term is bounded by $8A_n(b)$ and the second by $8(A_n(b)-A_n(a))$, since $\partial_t(R_n^2)\ge0$. For short time intervals the first term is also bounded by $\|R_n\|_\infty^2|\alpha_n(b)-\alpha_n(a)|$. Thus the primitives are equicontinuous on this compact interval of positive times, by uniform convergence of all position, angle and area functions. Taking a uniformly convergent subsequence of normalized primitives proves Liouville regularity there.

On any subinterval of one piece of §2 the $8\pi$ oscillation bound applies for large $n$. Also $|(x-o_x)y|\le L(t)B(t)\le A(t)$ since the graph of the concave upper profile lies above the segments from its maximum to zero at the ends. Thus the limiting primitive difference on any such subinterval is at most $9 A(b)$ in absolute value, independently of $\delta$.

On the $k$th band we have $A(t)\le 4L(1)b_k$ in original units. Consequently across any portion of the tail of bands $k\ge m$ the primitive differences are bounded, uniformly in $\delta$, by a constant times
$$
 L(1)\sum_{k\ge m}\left[b_k(1+\log(L(1)/b_k))^9+\Delta L_k\right].
$$
This tends to zero by geometric summability and monotonicity of $L$. If $B$ reaches its terminal value before time 1, the remaining final interval is compactly away from zero and needs no tail estimate.

Take $\delta\downarrow0$ and normalize the compact-interval primitives to vanish at $\delta$, extending as constants to $[0,\delta]$. The tail estimate gives equicontinuity at zero. On every fixed positive compact time interval the short-interval bounds proved above give equicontinuity uniformly in $\delta$. Indeed $o\to K_0$, and injectivity keeps the limiting path a positive distance from this point there. Thus angle increments about the varying $o$ are uniformly small on sufficiently short intervals, the limiting area function is the same $A$, and $\|R_n\|_\infty$ in the limit is bounded by the common diameter. Arzelà–Ascoli gives a uniformly convergent subsequence on $[0,1]$. Reparametrize the restrictions from $[\delta,1]$ linearly onto $[0,1]$ and apply [Asano–Ike, Lemma 2.1](https://arxiv.org/abs/2609.11598v3) to the arcs and primitives. This proves the stated Liouville regularity.

**Scope.** The common reflection axis makes the two vertical heights equal in magnitude, supplies fixed horizontal supports at zero ordinate, and permits control of side motion by one monotone length. No fixed formula for the taper or its time dependence is assumed.

[Exact tests of face signs and clamped corners](../CONVEX.md)
