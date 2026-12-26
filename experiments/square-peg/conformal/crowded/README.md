# A continuous shrinking square with divergent hyperbolic separation

Status: Proof draft

[L195](../../../../lemmas/analysis/L195-crowded.md) · [L196 and the L41 endpoint](quartermodulus.md) · [Conformal experiments](../README.md)

On one fixed Jordan curve, each pair of positive integer turn indices gives a continuous family of positive cyclic squares on all sufficiently deep concentric levels. Its side and its smallest fixed-clock gap tend to zero while $H$ tends to infinity. The implicit function theorem constructs a single family through the limit in rescaled coordinates. This rules out the inference that divergent hyperbolic separation forces survival, even without switching families.

The shrinking squares fail a lifted-angle test. Eight other families persist through the boundary in the interval checks, and at least one of them passes all four tests. The list is not exhaustive. For comparison, [L193](../../../../lemmas/analysis/L193-powerclock.md) gives two all-good families on a different spiral. [L194](../../../../lemmas/analysis/L194-movingclock.md) studies changes of observer.

## 1. Map, seat and ruler

Write

$$
 W(z)=4-\operatorname{Log}(1-z),\qquad
 F(W)=W^{-1/4}\exp(-i\sqrt W/2),\qquad f=F\circ W.
$$

Use principal branches and $f(1)=0$. The seat stays at $f(0)=2^{-1/2}e^{-i}$. A level has $|z|=r=1-d$. The clock is the source angle in turns. Write $D_\Gamma=\operatorname{diam} f(\mathbb S^1)$ for the fixed ruler and $s$ for the physical side. If $c$ is the smallest Euclidean chord among all six source pairs, the smallest circular gap and hyperbolic reading are

$$
 m=\pi^{-1}\arcsin(c/(2r)),\qquad
 H=\frac{c}{1-r^2}=\frac{2r\sin(\pi m)}{1-r^2}.
$$

Thus $H$ is the minimum of the hyperbolic half-distance sinh values in the disk of curvature $-1$. This is the convention in [L191](../../../../lemmas/analysis/L191-sizelaw.md). At the boundary the table reports the limit of $dH$, which is $c(1)/2$ for a persistent family.

### Injectivity on the closed disk

Set $w=\sqrt W=u+iv$. Away from $z=1$, we have $u\ge\sqrt{4-\log 2}>1.8$ and $|v|<\pi/(4u)<1/u$. Now $f=\exp[-(\operatorname{Log}w+iw)/2]$. Its modulus $e^{v/2}/\sqrt{|w|}$ tends to zero at the tip, and is positive elsewhere.

If two points away from the tip have equal images, order their square-root coordinates by $u_2\ge u_1$. Equality of moduli gives $|w_2|/|w_1|=e^{v_2-v_1}\le e^{2/u_1}$. It follows that

$$
 u_2-u_1\le u_1(e^{2/u_1}-1)+e^{2/u_1}/u_1
 \le e^{2/u_1}(2+1/u_1)<8.
$$

The difference of the imaginary parts of $\operatorname{Log}w+iw$ is less than $8+\pi<4\pi$ in absolute value. Equality of exponentials requires a multiple of $4\pi$, hence zero. The two values of $\operatorname{Log}w+iw$ coincide. Along the connecting segment the derivative of $\operatorname{Log}$ has modulus at most $1/1.8<1$. Therefore $|\operatorname{Log}w_2-\operatorname{Log}w_1|=|w_2-w_1|$ forces equality of $w_1,w_2$ and then of $z_1,z_2$. The compact disk maps homeomorphically onto its image. Its boundary is Jordan. Holomorphy and injectivity in the open disk make $f$ a conformal map. The positive source order is the counterclockwise order in $z$.

In the [L175 convention](../../lab/notes/fourgood.md) a square corner is good if the directions from it to the other three corners span less than $\pi$ after lifting their arguments continuously on the closed Jordan disk with the pole removed. The lifted differences can be computed along any paths there. We apply the definition to the filled level disk in the image plane for each level separately.

## 2. Which existing results apply?

On one boundary arm write $W=t^2+i y(t)$, where $t\to\infty$ at the tip and

$$
 y(t)=\pm\arccos(e^{4-t^2}/2).
$$

With $F=\rho e^{i\phi}$ and a continuous lifted angle, expansion gives

$$
 \rho=t^{-1/2}(1+O(t^{-1})),\quad
 \phi=-t/2+O(t^{-2}),\quad
 \phi'=-1/2+O(t^{-3}).
$$

These expansions can be differentiated on the tail since $y$ differs from its limiting constant by an exponentially small smooth term.

**Li and Pan.** Theorem 1.1 in [Rectangular Pegs on Jordan Curves of Finite p-Variation](https://arxiv.org/pdf/2609.04918) assumes a parametrization of finite $p$-variation for some $1\le p<2$. At $t_n=2\pi n$ consecutive chords have length asymptotic to $2/\sqrt{2\pi n}$. The partition sum diverges for every $p\le2$, including length and quadratic variation in the supremum-over-partitions sense. Reparametrization preserves these ordered samples. For $p>2$ the variation is finite. Each block $[n,n+1)$ has length $O(n^{-1/2})$ from the derivative bound, and at most one outgoing partition chord to a later block, also $O(n^{-1/2})$. Sum the $O(n^{-p/2})$ costs over blocks, then join the two arms and the smooth remainder.

**Asano and Ike.** Their full hypothesis is a continuous limiting Liouville primitive obtained from uniformly approximating embeddings. See [The rectifiable rectangular peg problem](https://arxiv.org/pdf/2412.21057), Definition 1.1 and Theorem 1.3, and [Liouville regular Jordan curves](https://arxiv.org/html/2609.11598v3), Definition 1.2 and Lemmas 2.2 and 6.2. Restriction to an arm preserves regularity. On every compact smooth portion the primitive increments must coincide with the classical integral. Writing the physical point as $X+iY$,

$$
 Y\,dX=\tfrac12 d(XY)-\tfrac12\rho^2\,d\phi,\qquad
 \int_{t_0}^T Y\,dX=\tfrac14\log T+O(1).
$$

This excludes a continuous limit at the tip on just one arm. Opposite traversal of the other arm cannot fix it. The curve fails the full Liouville regularity condition. The displayed map also fails the radial-tail length test, since the radius toward $z=1$ maps to $t^{-1/2}e^{-it/2}$, of infinite terminal length. [The endpoint argument](quartermodulus.md) computes the signed radial integrals directly, proves the sharp power for the interior-clock Liouville implication of [L41](../../../../lemmas/analysis/L41-harmonic-measure.md), and relates the same arms to [L33](../../../../lemmas/analysis/L33-radial-growth.md).

## 3. A branch crossing nearby turns

### Choose the depth first

Put $h=1/S$ and choose the exact level

$$
 d=h\,e^{4-S^2},\qquad r=1-d,\qquad \delta=1-r^2=d(2-d).
$$

Increasing $S$ continuously sweeps all levels near 1. For each fixed pair of positive integers $k,l$ take

$$
 (n_A,n_B,n_C,n_D)=(0,k,k+l,l),\quad
 (\sigma_A,\sigma_B,\sigma_C,\sigma_D)=(1,1,-1,-1),\quad K_j=4\pi n_j.
$$

For four real unknowns $b_j$, define

$$
 x_j=(S-K_j)^2-b_j,\quad u_j=e^{4-x_j},\quad
 y_j=\sigma_j\arccos((u_j+\delta/u_j)/2),\quad W_j=x_j+i y_j.
$$

Then $z_j=1-u_j e^{-iy_j}$ is exactly on the desired circle. This solves the source equation before doing any square search. For bounded $b_j$ the arccosine is admissible when $S$ is large. Write $Y_j=\sigma_j\pi/2$. At $A$ we have $y_A=Y_A-h e^{-b_A}+O(h^3)$. At the other three corners $y_j-Y_j$ is flat at $h=0$, meaning it and all its derivatives vanish there. Indeed $u_j$ decays like $\exp(-1/h^2+2K_j/h+O(1))$, while $\delta/u_j$ is $O(h\exp(-2K_j/h))$ for $K_j>0$.

### Resolve the singular square equation

In a translated, rotated and enlarged frame write

$$
 Z_j=4S\left(\sqrt S e^{iS/2}F(W_j)-1\right),\qquad X_j=2K_j+Y_j.
$$

One full turn corresponds to $K=4\pi$, which removes the constant phase $e^{iK/2}$. Expansion at fixed $b$ gives

$$
 Z_j=X_j+i b_j+O(h),\qquad
 \Re Z_j=X_j+h\left(\frac38 X_j^2-\frac14 Y_j^2+
 b_j-\frac18 b_j^2-\mathbf1_{j=A}e^{-b_A}\right)+O(h^2).
$$

For example, set $B=b-iy$ and $V=(1-Kh)^2-Bh^2$. The logarithm of the normalized image after removing the whole turn is

$$
 -\tfrac14\operatorname{Log} V-\frac{i}{2h}\big(\sqrt V-1+Kh\big).
$$

Its first two coefficients for fixed $y$ are $K/2+iB/4$ and $(K^2+B+iKB)/4$. Exponentiating and inserting the change in $y_A$ gives the displayed term. The expansion is smooth locally in $h,b$ after extending flat terms by zero to negative $h$.

Set $L=Z_A+Z_C-Z_B-Z_D$ and $Q=Z_D-Z_A-i(Z_B-Z_A)$. The four equations are

$$
             \Im L=0,\quad\Re Q=0,\quad\Im Q=0,\quad \Re L/h=0.
$$

The division is regular because $X_A+X_C=X_B+X_D$ identically. Write $P=8\pi k$, $Q_0=(8l-1)\pi$, the radial displacements from $A$ to $B,D$. At $h=0$ the first three equations have full rank in the relative vertical coordinates. They give

$$
 (b_A,b_B,b_C,b_D)=(b,b-Q_0,b+P-Q_0,b+P).
$$

The alternating sum of the $X_j^2$ is $2P Q_0$ and that of the $b_j^2$ is $-2P Q_0$. The $Y_j^2$ terms cancel. The last equation reduces to

$$
 P Q_0-e^{-b}=0,\qquad b=-\log(P Q_0).
$$

Its derivative in the remaining translation direction is $P Q_0>0$. The implicit function theorem now gives one locally unique smooth branch near this limiting root for all sufficiently small positive $h$. This is a separate statement for each fixed pair of turn indices. No uniform threshold over all pairs is asserted.

The limiting normalized side is $P-iQ_0$. In the signed interval $(-\pi,\pi)$ the source angles of $A,B$ are positive and increasing and those of $C,D$ are negative and increasing. Indeed their angles are asymptotic to $\sigma_j u_j$ since $y_j\to Y_j$. The ordered labels distinguish the families for any two fixed choices of indices and all sufficiently large $S$. Changing $k$ or $l$ changes $x_B$ or $x_D$ by order $S$ while the corrections $b_j$ stay bounded. Thus the square is positive cyclic. The side and observer readings satisfy

$$
 \frac{s}{D_\Gamma}\sim\frac{\sqrt{P^2+Q_0^2}}{4D_\Gamma S^{3/2}},\qquad
 m\sim\frac{\min(u_B,u_D)}{2\pi},\qquad
 H\sim\frac{\min(u_B,u_D)}{2d}.
$$

Indeed $u_A$ is negligible compared with either $u_B$ or $u_D$, and $u_C$ dominates both. The middle points $B,D$ lie on opposite sides of the clock cut. For $j=B,D$ the ratio $u_j/d=S\exp(2K_j S-K_j^2+b_j)$ diverges. In particular $m\to0$ and $H\to\infty$ along one fixed continuous family. The square spans several strands close to the tip, with size smaller than its distance to the tip by order $1/S$.

For $k=l=1$, the smallest gap is asymptotically from $A$ to $B$ and

$$
 s\sim\frac{\pi\sqrt{113}}{4S^{3/2}},\qquad
 H\sim\frac{S\exp(8\pi S-16\pi^2-7\pi)}{112\pi^2}.
$$

### The lifted angle that fails

In the $W=x+iy$ coordinate the filled level disk is the convex set $e^{4-x}+\delta e^{x-4}\le 2\cos y$ in $|y|<\pi/2$. Follow the straight segments from $W_A$ to $W_j$, $j=B,C$, and use $g(W)=-\operatorname{Log}W/4-i\sqrt W/2$. Along either segment with parameter $t\in[0,1]$, the real part of $\Delta g=g(W_A+t(W_j-W_A))-g(W_A)$ has derivative

$$
 \frac{X_j-X_A}{4S}+O(S^{-2})>0
$$

uniformly for large $S$, by substituting $g'(W)=-1/(4W)-i/(4\sqrt W)$ directly. For $t>0$ a common argument lift relative to $F(W_A)$ is

$$
 \Im\Delta g+\operatorname{Arg}(1-e^{-\Delta g}).
$$

The last factor lies in the right half-plane. The lifts match near the pole because both initial tangent vectors have positive real projection in this frame, as do directions between them. At the endpoints the two imaginary parts approach $2\pi k$ and $2\pi(k+l)$. The last arguments converge to those of $P-iQ_0$ and $(1+i)(P-iQ_0)$, both with positive real part. The lifted change from $B$ to $C$ is therefore eventually $2\pi l+\pi/4$ exactly, since its residue is fixed by square geometry. The angular span at $A$ exceeds $\pi$. These examples leave the all-four-good version of the question open.

## 4. Measurements

The diameter enclosure is $1.16649411<D_\Gamma<1.16649412$. The following limiting values use the same ruler for every family. The parameter in the numerical tables for the persistent roots is the signed variable $t$ in $x=4-\log 2+t^2$, $\sigma=\operatorname{sign}(t)$. This $t$ differs from the unsigned parameter of §2.

| Branch | Source order | $s/D_\Gamma$ | $m$ in turns | $dH$ |
|---|---|---:|---:|---:|
| P1 | Positive cyclic | 0.172260 | 0.0269307 | 0.0845044 |
| P2 | Positive cyclic | 0.400267 | $2.32923\cdot10^{-72}$ | $7.31749\cdot10^{-72}$ |
| P3 | Positive cyclic | 0.438000 | $2.83223\cdot10^{-67}$ | $8.89772\cdot10^{-67}$ |
| U1 | Other | 0.453480 | $6.36573\cdot10^{-66}$ | $1.99985\cdot10^{-65}$ |
| U2 | Other | 0.445097 | $5.11244\cdot10^{-67}$ | $1.60612\cdot10^{-66}$ |
| U3 | Other | 0.408115 | $1.13461\cdot10^{-71}$ | $3.56449\cdot10^{-71}$ |
| U4 | Other | 0.393213 | $1.65656\cdot10^{-73}$ | $5.20423\cdot10^{-73}$ |
| U5 | Other | 0.0760561 | $4.74984\cdot10^{-225}$ | $1.49221\cdot10^{-224}$ |

For every row $H$ diverges like the last column divided by $d=1-r$. Even a large persistent square can have a tiny fixed-clock gap. The U rows have a different curve order from the geometric order. The minimum gap always uses the circular ordering of the four source points. The checker bounds all eight families over $0\le d\le10^{-300}$, including the genuine boundary at $d=0$. Their different sides separate them. P3 alone bounds the largest positive cyclic side away from zero on this tail.

For the shrinking families the two clock readings require logarithms. Selected values follow. All nine samples, all coordinates and additional digits are in [crowded_results.csv](crowded_results.csv).

| Branch | $S$ | $s/D_\Gamma$ | $\log_{10}m$ | $\log_{10} H$ |
|---|---:|---:|---:|---:|
| T(1,1) | $10^4$ | $7.17916\cdot10^{-6}$ | $-43\,320\,378.03$ | $109\,072.92$ |
| T(1,1) | $10^6$ | $7.15747\cdot10^{-9}$ | $-434\,283\,566\,972.36$ | $10\,914\,935.66$ |
| T(1,1) | $10^8$ | $7.15726\cdot10^{-12}$ | $-4.34294\cdot10^{15}$ | $1\,091\,501\,009.90$ |
| T(1,2) | $10^4$ | $1.14958\cdot10^{-5}$ | $-43\,320\,389.31$ | $109\,061.64$ |
| T(2,1) | $10^4$ | $1.18077\cdot10^{-5}$ | $-43\,320\,346.89$ | $109\,104.06$ |

### P1 passes the four lifted-angle tests

The P1 vertices in the $W$ plane all lie in $3.8<x<6.7$, $|y|<\pi/2$ throughout the tested range. This also holds on their convex hull. There $1.9<\Re\sqrt W<2.7$, $|\arg W|<0.4$, and

$$
 F'(W)=F(W)\frac{-i}{4\sqrt W}(1-i/\sqrt W).
$$

A continuous argument of $F'$ has range of width at most $0.4+0.6+2\arcsin(1/1.9)<\pi$. This follows from the contributions of $-\Re\sqrt W/2$, $-3\arg W/4$, and the final factor, respectively. The sector is convex. Every divided difference on the hull is an average of derivatives along a segment, hence lies in this same sector away from zero. At any pole, successive rays to the other three vertices in the convex $W$ disk turn by an amount between zero and $\pi$. The change in the argument of the divided difference lies in $(-\pi,\pi)$. The resulting lifted change lies in $(-\pi,2\pi)$ and is congruent to $\pi/4$. Only $\pi/4$ fits. The total span is $\pi/2$ at each pole. No all-good claim is made for P2 or P3.

## 5. Verification details

### Independent evaluation and diameter

[crowded_spiral.py](crowded_spiral.py) solves numerically at 95 decimal digits. The code keeps $1-z$ and $1-r^2$ separately so the tiny terms never have to be recovered from rounded unit values. The numerical seeds are included. Root searches can miss additional families.

[verify_crowded.py](verify_crowded.py) recomputes the equations and derivatives in real interval arithmetic. For each proposed root use a box of radius $10^{-21}$ in the four parameters. Let $B$ approximate the inverse center Jacobian. The checker re-encloses its entries and bounds $\|BE(x_0)\|_\infty$ and $\|I-BDE\|_\infty$. Both the first bound divided by the radius and the second bound are below $10^{-4}$. The map $x\mapsto x-BE(x)$ is a contraction of the box into itself, and $BDE$ is invertible. The unique fixed point is a root. The same argument over an interval of depths gives a continuous branch, since the contraction is uniform. The P and U boxes cover the full interval stated above. For T the narrow boxes are individual samples, connected by the separate test below.

The diameter lower bound uses two explicit boundary parameters. For the upper bound the modulus estimate in §1 bounds any pair with one parameter outside $[-25,25]$. The remaining pair domain is subdivided. A rectangle is discarded when either the direct interval bound or the midpoint value plus first-derivative error bounds its squared distance strictly below the target. Here $y' = 2|t|/\sqrt{\exp(2t^2)-1}\le\sqrt2$ with continuous extension at zero. Both parameter signs and all pairs are covered. The checker uses the conservative interval $[0,2]$ for $y'$ when a box touches zero.

### Uniform test from $S=10^4$ to the limit

[check_tail.py](check_tail.py) verifies the same branch throughout the interval for T(1,1), T(1,2) and T(2,1). It uses the four regular equations of §3, with a common box of radius $0.24$ about each limiting solution, and 20 closed subintervals covering $0\le h\le10^{-4}$. The following upper bounds are rounded outward.

| Branch | Derivative norm | Displacement | Displacement plus norm times radius |
|---|---:|---:|---:|
| T(1,1) | 0.3020 | 0.0348 | 0.1073 |
| T(1,2) | 0.3405 | 0.1145 | 0.1962 |
| T(2,1) | 0.3357 | 0.1240 | 0.2045 |

Each combined bound is below 0.24. On each subdivision the inverse used for the contraction is fixed across the subinterval. The solution is unique in the same box on every subdivision and therefore agrees at their shared endpoints. The small sample boxes lie inside the corresponding common box. This links the numerical samples to the implicit-function branches.

For auditability, the following bounds explain how the calculation avoids division by zero in the radial correction. Write $\ell=(y-Y)/h$ and $\ell_b=\partial_b\ell$. At $A$, with $c=(u+\delta/u)/2$, both $c/h$ and $-c_b/h$ differ from $e^{-b}$ by less than $10^{-100}$. Use $1\le\arcsin(c)/c\le1/\sqrt{1-c^2}$ to enclose $\ell$ and differentiate to bound $\ell_b$. For $12<K<38$ both $|\ell|,|\ell_b|<10^{-100}$. Indeed $u/h\le S\exp(64-(S-38)^2)$ and $\delta/(uh)\le2\exp(-24S+38^2+60)$ for $S\ge10^4$, $|b|<60$. Both estimates decay from the left endpoint. For $A$ use $u/h\le S\exp(64-S^2)$ and the exact identity $\delta/(uh)=(2-d)e^{-b}$.

Freeze the interval values of $\ell,\ell_b$ at the evaluation depth and use a complex dummy variable $t$ for a Taylor series. Put

$$
 V=(1-Kt)^2-t^2(b-iY-it\ell),\quad U=\sqrt V,\quad
 G=\exp\left[-\tfrac14\operatorname{Log}V-\frac{i}{2t}(U-1+Kt)\right].
$$

At $t=h$ the radial and tangential corrections are the real and imaginary parts of $(4G-4-t(X+ib))/t^2$. For the derivative, the exact expression for $\partial_b Z$ at that depth is

$$
 J=(1-it\ell_b)G(t/V+i/U).
$$

Use $(J-i)/t$ for the derivative of the correction. Coefficients come from $U^2=V$, $(\operatorname{Log}V)'=V'/V$ and $G'=g'G$ for $g=\operatorname{Log}G$ near zero. No numerical differentiation is used.

On $|t|\le1/200$, $K<38$, $|b|<60$ and $|\ell|,|\ell_b|<2000$ imply $|V-1|<0.42$. Rationalizing $U-1+Kt$ with $U+1-Kt$ gives $|G|<2$ and $|J|<40$. The rationalizing denominator has modulus above $1.5$ since $|U-1|\le 1-\sqrt{1-0.42}$. Cauchy estimates with $200h\le0.02$ bound the discarded terms after degree 10 of $G$ and degree 9 of $J$, respectively, by

$$
 \frac{8(200h)^{11}}{h^2(1-200h)},\qquad
 \frac{40(200h)^{10}}{h(1-200h)}.
$$

Both are below $10^{-8}$ after continuous extension to zero. The checker adds that much slack in each component.

### Reproduction

From this directory, run the standard-library controls in [test_crowded.py](test_crowded.py) with Python 3.10+.

~~~sh
python3 -m unittest -v test_crowded
~~~

The optional computer-assisted checks use mpmath 1.3.0 with assertions enabled. They read the included CSV relative to their source file. The first checks the diameter, eight persistent boxes and nine tip samples. The second checks the three full tip families over the stated range.

~~~sh
python3 verify_crowded.py
python3 check_tail.py
~~~

To recompute the candidate centers separately, run the following commands. Very small gaps should be read from their logarithm columns or as text when using a spreadsheet.

~~~sh
python3 crowded_spiral.py reproduced.csv
diff -u crowded_results.csv reproduced.csv
~~~

The interval checks rely on mpmath and the analytic bounds above. They have not been formalized in a proof assistant. The implicit function argument of §3 and the exact endpoint estimates of [L196](quartermodulus.md) are independent of these numerical checks.
