### A proposed counterexample to one observer rule

For every integer $n\ge4$ the following Jordan polygon has a unique largest inscribed disk and exactly one inscribed square. The distance from the disk center to the **entire circumdisk** of that square, divided by the inradius, tends to infinity. “Inscribed square” requires only its four vertices on the boundary, in any traversal order. No convexity is assumed.

This falsifies choosing a deepest interior point and expecting the circumdisk of some square to reach it. It also falsifies searching within any fixed multiple of the inradius around that point. It says nothing against the existence of the square.

### Construction

Let $m=4n$, $\epsilon=1/(100m^5)$, $h_j=2+j\epsilon$, $s_0=0$ and $s_{j+1}=s_j+h_j$. On $[-2n,s_n+3]$ put

$$
g_j(x)=h_j+\min\left\{\frac{x-s_j}{m+j},\frac{s_j-x}{m-j}\right\},\qquad
g(x)=\max_{0\le j\le n}g_j(x).
$$

Take the region between $y=0$ and $y=g(x)$ with vertical ends. Each tent rises to its peak at $s_j$. The track shifts right by the previous peak height. Each new peak is slightly higher but has a steeper right flank. The roof is positive and its Lipschitz constant is at most $1/(m-n)<1$.

The tents take turns in order. For $x\le s_j$ the difference $g_j-g_{j+1}=g_j/(m+j+1)-\epsilon$ is positive on the domain since $s_j+2n\le 4n+n^2\epsilon$ and $g_j>0.99$ there. For $x\ge s_{j+1}$, $g_{j+1}-g_j=\epsilon+g_j/(m-j-1)>0$ since the right end is less than $2(m-j)$ from $s_j$. In between, they cross once at

$$
c_j=s_{j+1}-\frac{(m+j+1)(h_j+(m-j)\epsilon)}{2m+1}.
$$

Thus the roof visits all peaks and valleys in order.

### Where the largest disk sits

Write $f(v)=\sqrt{v^2+1}$ and $D_j=2m+f(m+j)+f(m-j)$. The inradius under the two lines of a single tent and above the floor is $r_j=2mh_j/D_j$. Indeed a disk of radius $R$ centered at $(x,y)$ needs $y\ge R$ and sufficient clearance along both upper normals. Multiplying those two distance constraints by $m+j$ and $m-j$ and adding cancels $x-s_j$ and gives $R D_j\le 2m h_j$.

Since $f''(v)=(1+v^2)^{-3/2}\ge 1/(8m^3)$ on $[3m/4,5m/4]$, we have $D_j-D_0\ge j^2/(8m^3)$. For $j>0$, $j\epsilon D_0<2(D_j-D_0)$ as $D_0<5m$. Hence $r_j<r_0$.

A disk under the envelope could conceivably straddle several tents. To exclude that case, suppose $R\ge r_0=2m/(m+f(m))$ and $g(x)=g_j(x)$. Then $g(x)\ge 2R$ and

$$
|x-s_j|\le \frac{5m}{4}(h_j-2r_0)
\le\frac{5m}{4}\left(\frac1{2m^2}+\frac1{400m^4}\right)<1/m.
$$

The two disk points maximizing the two upward normal projections lie within a further $2/m$ horizontally since $R\le h_n/2$. Within $1/2$ of the peak, $g_j\ge2-2/(3m)$ and every other tent has height at most $2+1/(400m^4)-6/(5m)$. Both normal tests therefore apply to this disk. They force $j=0$, $R=r_0$ and $(x,y)=(0,r_0)$ by equality in both constraints. Conversely that disk fits under the first tent and between the ends.

### Why there is just one square

1. **Ends.** The horizontal and vertical spans of any square are equal, hence both are at most $h_n<2.01$. A square meeting either end can therefore see only three supporting lines. After reflection and translation these are the floor, a wall at $x=0$, and a roof rising inward as $y=b+kx$ with $k>0$. Two vertices share one supporting line and must be adjacent. For an axis-aligned square the two right vertices must be on floor and roof, putting the top left above the roof. For a roof side with vector $(a,ka)$, $a>0$, the other two vertices lie a displacement $(ka,-a)$ away. They are both right of the wall and below the roof. Their different heights prevent both from lying on the floor.
2. **Orientation.** Away from the ends, three vertices on the roof would give two perpendicular chords of slopes strictly between $-1$ and $1$. Thus two vertices are on the floor. They are adjacent, and the square must have side $t=g(x)=g(x+t)$, where $x$ is its left coordinate.
3. **Transport.** Both straight legs of each tent satisfy the exact identity
$$
g_{j+1}(x+g_j(x))=g_j(x)+\epsilon.
$$
If any $j<n$ is active at $x$, the roof at $x+t$ is at least $t+\epsilon$. This excludes all but the last tent. Its left contact must lie strictly beyond $c_{n-1}$. The right contact lies beyond the peak.
4. **Solution.** Put $d=h_n/(2m+1)$. Equating the two heights on the final tent gives
$$
x_*=s_n-(m+n)d,\qquad t=2md,\qquad x_*+t=s_n+(m-n)d .
$$
The left contact is on the correct leg because $x_*-c_{n-1}=(m+n)(m-n)\epsilon/(2m+1)>0$. Both contacts are strictly inside their segments. This proves existence and uniqueness.

The circumcenter is $(s_n-nd,t/2)$. The leftmost point of its disk has coordinate $s_n-nd-t/\sqrt2>2n-2$. Meanwhile $r_0\to1$. This proves the claimed unbounded separation. The height changes become extremely small. The proof uses exact inequalities, and the computations use rational coordinates.

### Seven vertices suffice for a miss

Use $n=1$, $m=12/5$, $\epsilon=1/200$ and ends $-3,21/5$. The upper boundary from left to right runs through

$$
(-3,3/4),\ (0,2),\ (5949/7250,9617/5800),\ (2,401/200),\ (21/5,607/1400).
$$

Add the two floor endpoints. The cap, slope and transport arguments still apply by direct substitution. The unique square has $x_*=4783/5800$ and $t=1203/725$. Its circumdisk starts at $x>0.48$.

For completeness, $r_0=24/25$ and $r_1=9.624/(4.8+\sqrt{12.56}+\sqrt{2.96})<24/25$. A competing disk must see roof height at least $1.92$ over its center. In the first tent this gives $|x|\le0.192$ and in the second $1.711\le x\le2.119$. The first two normal tests are within $0.39$ of the center horizontally and the second two within $0.59$, using $R\le1.0025$. Neither pair can cross the valley at $5949/7250$. The preceding disk argument applies exactly.

### Smooth variation

For each fixed polygon, smooth its periodic unit-speed parametrization with a sufficiently narrow, nonnegative, even smooth convolution kernel of integral one and compact support. All straight parts farther than the support radius from a turn stay fixed. Each corner turns through at most a right angle, so its smoothed neighborhood has monotone coordinates in suitable orthogonal axes and strictly increasing projection on the tangent bisector. This preserves local injectivity. Compactness separates the remaining nonlocal pairs for sufficiently small smoothing.

A coordinatewise monotone chain cannot hold four square vertices. Its chords have coordinate products at least zero, forcing perpendicular side directions to be axis-aligned. One diagonal would then have negative coordinate product. Thus a sequence of extra squares could not shrink into any single corner or edge. A positive limiting square would be the unique polygon square, with all four contacts strictly inside unchanged segments. This also excludes additional squares. The largest disk has positive clearance from every corner and survives. Any competing centers for arbitrarily small smoothing would converge along a subsequence to its unique center by uniform convergence and preservation of inside and outside off the limit curve. The same three unchanged local supporting lines then give the original bound and equality case. This extension is an argument by compactness, without a numerical smoothing threshold.
