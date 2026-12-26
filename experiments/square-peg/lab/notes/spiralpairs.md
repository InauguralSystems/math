# A square-free arc passes the local rectangle tests at every small scale

Status: Proof draft

## 1. What this example rules out

Fix $0<a\le\pi/2$. There is a positive Jordan curve of area $\pi$ with an interior point of an open **square-free arc**, and a continuous function $C$ on $[0,r_0]$, with the following properties.

* $C(0)=a$, $C>0$, and $C$ is strictly decreasing and $\pi/2$-Lipschitz. It is piecewise smooth away from zero.
* At **every** $0<r<r_0$ the arc has a genuine labeled rectangle of squared half-diagonal $r$ and clockwise angle $p$ between $1/10$ and $1/4$ radians. Use $p=-C'(r)$ wherever defined, and either one-sided value at a join. Its **real** alternating primitive on the finite intervening arc is
$$
             B=f(W)+f(Y)-f(X)-f(Z)=-C(r)-rp.                     \tag{1}
$$
* Each designated tuple is isolated at that fixed angle. It passes the independent four-loop and arbitrary local polygonal approximation tests in [L243](samecomponent.md) and [L244](pointangles.md), even at that exact angle. Here these are tests of the displayed scalar data. The designated tuples shrink to the specified point, so every neighborhood there contains all these examples at all sufficiently small scales.

Thus no contradiction follows just from requiring the local rectangle tests at one point, even with the hypothesis that the entire neighborhood contains no square. In [L239](actiontower.md) each shrinking piece still had a square. Here any square on the completed curve must use the closing part. We make **no identification** of $C$ with the global selector of [L234](selector.md). In §6 a separate test using actual squares on approximating arcs distinguishes this construction.

## 2. Two reflected spirals

Use the compact module of [L72](interleaved.md), with its two exterior real rays. For integer $N\ge10000$ the first spiral in the left module is
$$
             U(t)=(1+g(t))e^{it},\qquad g(t)=\exp(-100e^t),
                       \qquad \pi\le t\le 2\pi N.
$$
Follow this module from left to right, join along the real axis to its reflection in the line $x=10$, and follow the reflected module in the reverse parameter direction so as to continue to the right. The reflection is $T(x,y)=(20-x,y)$. The two modules are centered at $0,20$ and each lies within distance two of its center. A square using both modules would have horizontal span at least 16 and vertical span at most 4. A square using just one and any straight portions is excluded by L72. This reasoning allows both exterior real rays for the whole pair.

For $1/4\le u\le1/2$ take the point $W=(u,w(u))$ of $U$ on the upper quadrant just after $2\pi$ and $X=(u,x(u))$ on the lower quadrant just before $2\pi N$. Put $Y=TX$, $Z=TW$. In this section $x$ denotes the lower **height**. Define
$$
 d=10-u,\qquad h=(w-x)/2,\qquad
 J=d^2+h^2,\qquad \beta=2\arctan(h/d).
$$
Then $X-m=(-d,-h)$ rotates clockwise through $\beta$ to $W-m=(-d,h)$ about the midpoint $m$ of $X,Z$. Both selected arcs are smooth. With $b=\sqrt{1-u^2}$,
$$
 |w-b|,\quad |x+b|,\quad |w'+u/b|,\quad |x'-u/b| < 10^{-4}.    \tag{2}
$$
For example on either selected quadrant the radius differs from one by less than $10^{-20}$ and its time derivative has magnitude below $10^{-20}$, since $v e^{-v}$ decreases for $v>1$ and $v=100e^t>100$. In the portion with real part in $[1/4,1/2]$, the derivative of the real part has magnitude above $0.8$ and fixed sign in each quadrant. The endpoint values bracket the interval, so each graph is unique. Its absolute height is $\sqrt{(1+g)^2-u^2}$, and differentiating with $|dt/du|<1.25$ proves (2).

In particular $1/10<\beta<1/4$, and
$$
      J'=-2d+2hh'<0,\qquad
      \beta'=2(dh'+h)/J<0,\qquad
                        |J-(101-20u)|<1/1000 .                 \tag{3}
$$
Here $h'<-0.24$, $0.86<h<1$ and $9.5\le d\le9.75$ suffice for the angle and derivative bounds.

### Fixed-angle transversality

Write $A=w'<0$, $B_1=x'>0$. Vary a rectangle with center velocity $(s,t)$, half-dimension velocities $(l,k)$ for $(d,h)$ and angular velocity $\omega$ of its frame. At fixed diagonal angle $k=(h/d)l$. These four free variations exhaust the kernel of the linearized spatial rectangle equations before restricting vertices to their arcs, by the parametrization by center and one diagonal. Requiring both upper vertices to move tangentially, then both lower ones, gives
$$
 \begin{array}{ll}
 t+k=-Al, & A s+(d-Ah)\omega=0,\\
 t-k=-B_1l, & B_1s+(d+B_1h)\omega=0.
 \end{array}
$$
For example the upper left velocity is $(s-l-h\omega,t+k-d\omega)$ and the upper right slope is $-A$. The determinant for $s,\omega$ is $d(A-B_1)+2AB_1h<0$. The other equations give $k=-h'l$, so $l=0$ by $dh'+h\ne0$. Hence all variations vanish. This is exactly the invertibility required in [L245](transversephase.md).

## 3. Phase and action per squared half-diagonal

Let $f$ integrate $(x\,dy-y\,dx)/2$ from left to right through the pair. Write $B_N$ for the unscaled alternating primitive. Along the right module $f(TP)=-f(P)+10y_P+\mathrm{const}$ by the reflection formula. Thus
$$
       B_N(u)= -\int_{t_W}^{t_X}(1+g(t))^2\,dt-20h(u),
                    \qquad |B_N(u)+2\pi N|<50 .                \tag{4}
$$
Indeed $t_W\in(2\pi,5\pi/2)$ and $t_X\in(2\pi N-\pi/2,2\pi N)$, and $2g+g^2<3e^{-t}$ there. The sign in (4) uses that $W$ is visited **before** $X$ in the left module. Differentiating the primitive along the four vertices gives
$$
               B_N'=2u h'-2h-20h'=-J\beta'.
$$
Consequently
$$
  C_N=-B_N-J\beta,\qquad R_N=C_N/J,\qquad
     C_N'=-J'\beta,\qquad R_N'=B_N J'/J^2>0 .                   \tag{5}
$$
The last inequality uses (3)–(4). Translation does not change $B_N$ since $W+Y=X+Z$. Scaling by $\lambda$ multiplies $B_N,C_N,J$ by $\lambda^2$ and preserves $R_N$. This gives an exact rule for joining the action values across different pieces.

## 4. No gaps between the scale intervals

Choose an integer $N_0\ge10000$, and let
$$
 N_j=\lceil 51N_{j-1}/50\rceil,\qquad
                     q_j=2\pi N_j/93\qquad(j\ge1),
$$
also setting $q_0=2\pi N_0/93$. For each $j\ge1$ use the pair with $N=N_j$. Keep the closed parameter interval from $R_N=q_{j-1}$ to $R_N=q_j$. Both cuts exist uniquely in the open $u$ interval. The squared half-diagonals at these two ends, in order, satisfy
$$
           94.5<J_j^{\rm hi}<95.5,\qquad
           92.5<J_j^{\rm lo}<93.5 .                            \tag{6}
$$

Indeed (3)–(5) give
$$
      \left|\frac{J R_N}{2\pi N}-1\right|
                  \le\frac{50+97/4}{6\cdot10000}
                         =\frac{99}{80000}=\delta .
$$
At $R_N=2\pi M/93$ one needs $J$ in $93(N/M)[1-\delta,1+\delta]$. For $M=N_{j-1}$ use $1.02\le N/M\le1.0201$ and for $M=N_j$ use $N/M=1$. These bounds lie strictly in the respective intervals (6). By (3) the endpoint values of $J$ are within $1/1000$ of 96 and 91, so $R_N$ starts below both targets and ends above both. This proves existence, and strict increase in (5) proves uniqueness and the order of the cuts.

Start at squared half-diagonal $r_0>0$ and set
$$
       \lambda_j^2=r_{j-1}/J_j^{\rm hi},\qquad
       r_j=\lambda_j^2 J_j^{\rm lo}\quad (j\ge1).
$$
Thus $r_j/r_{j-1}<93.5/94.5$, so $r_j\downarrow0$ and $\sum\lambda_j<\infty$. On $[r_j,r_{j-1}]$ put
$$
              r=\lambda_j^2 J(u),\qquad C(r)=\lambda_j^2 C_{N_j}(u).
$$
At $r_j$ both adjacent formulas give $q_j r_j$. On each open interval $C'(r)=-\beta$ by (5). On any positive closed scale interval there are only finitely many joins. The secant bounds therefore pass to the entire positive interval and give a continuous extension to zero, with
$$
               q_0r_0<C(0)\le(q_0+1/4)r_0 .
$$
All scales and action values vary linearly with the starting $r_0$. Compute the limit first with starting value one, then choose $r_0$ by scaling so $C(0)=a$. Both one-sided slopes at each join have the stated representatives, whether or not the slopes agree. Equation (1) holds as a real identity throughout.

## 5. A single square-free arc

Use a horizontal segment from $(0,0)$ to $(3,0)$. Replace successive intervals starting at abscissa $3/2$ by the pairs of §2 on their scales $\lambda_j$. Each pair is padded by straight axis segments to occupy the scaled copy of $[-10,30]$ before translation. Choose $N_0$ so large that $40\sum\lambda_j<1/2$. This is possible by (6), the geometric bound and $r_0\le a/q_0$. Let $P_*$ be the limiting right endpoint. Continue along the axis beyond $P_*$. The result is a simple arc, continuous at $P_*$ since each piece stays in its own vertical strip and its diameter tends to zero. For example use the old parameter intervals to traverse the replacements. Its trace is null by countable piecewise smoothness.

If a square uses points of two different modules, choose the largest scale $\lambda$ among the used ones. A second module in the same pair gives a horizontal separation of at least $16\lambda$. A module outside that pair gives separation at least $8\lambda$ from the chosen module by the padding. All vertical coordinates have absolute value at most $2\lambda$. Equal widths of a square in orthogonal directions rule out both possibilities. With just one module the remaining axis points are on its exterior rays, so L72 rules this out too. This proves square exclusion on the whole open lower arc.

Close by the right vertical, an upper horizontal at height $H$, and the left vertical. At height one the enclosed area differs from 3 by less than $1/40$, since changes from the horizontal base lie in disjoint boxes of combined width $<1/2$ and height at most $4\max\lambda_j<1/20$. The area for $H>1/2$ changes by exactly three times the height change. Thus one $1<H<3/2$ gives area $\pi$. The square $[0,H]^2$ has all four corners on this curve. This last step is used only to supply a Jordan completion and locate an explicit square away from the example.

## 6. The tests it passes and the test it fails

Every neighborhood of $P_*$ contains all the later pairs, hence the selected rectangles at all sufficiently small scales. For each such fixed rectangle the four patches and their intervening subarc are within **one** finite pair. The pieces are regular with no opposite traversal tangents at a join, by the nonzero angular velocity of the spirals at their radial and axial joins. Apply [L245](transversephase.md) to the restriction of any nearby simple polygonal approximation to a slightly larger subarc of the pair. All the primitive differences needed in (1) can be taken within that same subarc. Its common additive constant cancels. This proves the phase and error test even with a real tolerance on $B$ and the exact angle. It implies the version with nearby periods $P$ since $P B_N^{\rm scaled}/\pi\to B_N^{\rm scaled}$ as $P\to\pi$ at any fixed scale. The same fixed-scale assertion holds on smooth regular approximants by inscribing sufficiently fine simple polygons on each fixed approximant with uniform primitive convergence and taking limits in a smaller closed neighborhood. Uniform tolerances on compact subintervals of one scale band also follow. If they failed, take a convergent subsequence of failing parameters in that band and apply L245 at the limit. For the uniform version allowing angle tolerance as in L244, continuity of the tuple, angle and phase in the band suffices.

The independent essential loop test on the completion follows from L245 §6. The geometric solution at each prescribed angle is isolated locally by transversality, so a single rectangle is a component of the exact labeled fiber. There is no requirement that consecutive pieces use the same vertex tuple at a join.

**The square test is different.** Truncate after finitely many pairs, restoring the rest of the axis. Each truncated lower arc is square-free by exactly the same argument. At each fixed truncation take simple inscribed polygons converging in traversal and primitive, as in [L209 §5](squarephase.md). Their largest square side, taken to be zero if absent, tends to zero by compactness. By inverse continuity of the fixed arc all clocks of each such square then coalesce uniformly, so the real alternating primitive tends uniformly to zero as well. At truncation $n$ take polygon and primitive errors below $1/n$, with every square having $|B|<1/n$. These are approximations on the open patch, using its finite closed subinterval containing $P_*$ if desired. They disprove a local requirement of large phase at **zero error and square angle**, as in [L212](localdefect.md). Away from $P_*$ the primitive increments on shrinking intervals tend to zero by local finiteness and the choice of primitive errors. At $P_*$ the original large increments in (1) put the point in the marked set of L212 for any sufficiently small marking threshold.

The conclusion is a limitation on the proposed route through [L244 §5](pointangles.md#5-a-sufficient-local-obstruction). A proof based on square exclusion inside a neighborhood and the displayed rectangle data alone would have to exclude this square-free patch. The example leaves open the effect of requiring the actual global selector, or of linking the positive-scale tests to the approximating squares without losing the vertex information.

## Exact checks

Run `python3 -B spiralpairs.py --bands 5` and `python3 -B -m unittest -v test_spiralpairs` in the [lab directory](../README.md). The [checker](../spiralpairs.py) uses rational enclosures for the two graphs, the derivative and determinant signs, the bound in (4), both strict target comparisons and (6). It bounds the entire interval using inequalities for the exponential and inverse tangent, without attempting to store the radial errors of late turns as floating-point numbers. The printed integer sequence illustrates the rule. The uniform interval inequalities use all $N\ge10000$. The placement, existence of the roots, L72 square exclusion and phase stability use the mathematical arguments above.
