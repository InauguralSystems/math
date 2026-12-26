# A turn bound at comparable distances from a tip

Status: Proof draft

## 1. A local version of the angle test

Consider an inward tip as in [L187](cuspray.md). Near the origin the interior lies between continuous graphs $f<b$ over $0<x\le c$, with $f(0)=b(0)=0$. Assume
$$
 f(x)=o(x),\qquad b(x)=o(x),\qquad
 |f(x)-f(y)|\le |x-y|.
$$
Require the angle bound of [L188](cuspmeasure.md) only on pairs at comparable distances from the tip,
$$
 \arctan f'(x)-\arctan f'(y)\le\pi/4
 \qquad\text{for almost every }0<y<x<2y,\quad x<c.              \tag{1}
$$

**Claim.** If there is no all-good inscribed square, every sufficiently short arc between interior disk contacts strictly containing the tip has $\mu(I)=0$. Reflection and reversal give the test on $-b$. Thus [L183](capchain.md) excludes such a tip as the point in its nested odd arcs.

The common tangent has two uses. It confines possible self-intersections in the area argument to one range of scales. It also gives a stopping level without a bound on the upward slopes of $b$.

## 2. A family of paths from the lower equation

Assume $\mu(I)\ne0$ for an arc inside the graph chart. In the notation of [L190 §2](cuspfold.md) put
$$
 \begin{aligned}
 h&=b(q)-f(x), &d&=x-q, &s&=q-h, &z&=x-h,\\
 F&=f(x)-d-f(z), &&&Y&=f(z)+h.
 \end{aligned}
$$
By L188 §2 and L190 §2, for all sufficiently small $q>0$ there is a selection of roots in $x$ of degree $-\mu(I)$ satisfying
$$
          F=0,\qquad h,s,z>0,\qquad Y=b(q)-d<b(s).               \tag{2}
$$
These steps of the earlier arguments use only the lower Lipschitz bound of one and the square exclusion. The selection is isolated and compact on each compact positive band of small $q$. All its data tend uniformly to zero as $q\downarrow0$.

On this selection $|d|=|f(x)-f(z)|\le h$. For any small $\delta>0$, eventually
$$
           h\le\delta(q+x)\le\delta(2q+h).
$$
Thus $h=o(q)$, $z=q+d-h\sim q$. Fix $q_0>0$ so small that $h<z/10$ holds throughout the selection for $0<q\le q_0$, and $b(r)+r/4>0$ for $0<r\le q_0$. Choose $s_*>0$ strictly below the minimum of $s$ at $q=q_0$ on the selection, with
$$
     b(r)+r/4\ge b(s_*)+s_*/4 \qquad(s_*\le r\le q_0).          \tag{3}
$$
Indeed minimizers on $[\epsilon,q_0]$ tend to zero as $\epsilon\downarrow0$.

Use bands $[\epsilon_n,q_0]$ with $\epsilon_n\downarrow0$. As in L190 §3, choose a relatively open isolating neighborhood on each band within distance $1/n$ of its selection, with compact closure satisfying the strict inequalities of (2) and $h<z/10$. Keep all graph arguments interior. Take $m_n>0$ below the minimum of $z$ on this closure. Interpolate both functions linearly on a common finite mesh of maximum step less than $m_n/10$ and multiply their heights by $0<\lambda_n<1$ tending to one. Denote the resulting functions by $f_n,b_n$.

Choose the mesh sufficiently fine and $\lambda_n$ sufficiently close to one on each band to preserve the strict inequalities, including $z>m_n$, for the new data on the closure. Require uniform errors tending to zero and preserve nonvanishing on the relative boundary throughout straight interpolation of $F$ to $F_n$. Compactness permits all these choices. The degree in $x$ stays nonzero. The continuation argument of L187 §5 gives a component of the isolated zero set meeting both ends of the band. Since $F_n$ is piecewise affine on a finite subdivision, we may join the ends in this component by a simple polygonal path, as in L190 §3.

## 3. Why the generated image is simple

Use the approximating functions on one band, suppressing subscripts on coordinates. Suppose two path points give the same $(s,Y)$. On $F_n=0$,
$$
       Y=f_n(z)+x-z,\qquad s=z+f_n(z)-f_n(x).                   \tag{4}
$$
If $z$ agrees then $x,h,q$ agree. Otherwise write $z_1<z_2$ and $h_i=x_i-z_i$. The second equation gives
$$
 z_2-z_1=
 [f_n(x_2)-f_n(z_2)]-[f_n(x_1)-f_n(z_1)]
 \le\lambda_n(h_1+h_2)<(z_1+z_2)/10 .
$$
Hence $z_2/z_1<11/9$ and $x_2<(11/10)z_2<(7/5)z_1$.

Keep $Y$ fixed and put $X(r)=r+Y-f_n(r)$ for $z_1\le r\le z_2$. This function is strictly increasing from $x_1$ to $x_2$ because $f_n$ is strictly Lipschitz with constant below one. Also $X(r)>r$ throughout. Otherwise $f_n(r)\ge Y$ at some intermediate $r$, which gives
$$
 h_1+h_2=2Y-f_n(z_1)-f_n(z_2)\le\lambda_n(z_2-z_1),
$$
contrary to the preceding bound.

Consider $P(r)=r+f_n(r)-f_n(X(r))$. Away from the finitely many breakpoints, with $v=f_n'(r)$ and $u=f_n'(X(r))$,
$$
                    P'(r)=1-u+v+uv.                              \tag{5}
$$
If the two arguments lie in one mesh interval, this is $1+v^2$. Otherwise their mesh intervals are ordered. Every pair of interior points $y,x$ in those intervals satisfies
$$
       (9/10)z_1<y<x<(3/2)z_1<2y
$$
by the mesh bound and the estimates on $X$. Thus (1) holds almost everywhere on the product of the intervals. For slopes in $[-1,1]$ the bound is equivalent to $1-u+v+uv\ge0$ with the later slope $u$ and earlier slope $v$. Averaging over the product gives this same weak inequality for the two uncontracted interpolation slopes $u_0,v_0$, by absolute continuity of $f$ and the product term's factorization.

Contraction makes (5) strictly positive. If $u_0\le v_0$, it is at least $1-\lambda_n^2$. If $u_0>v_0$, the angle difference
$\arctan(\lambda u_0)-\arctan(\lambda v_0)$ is strictly increasing on $0<\lambda<1$ since $t/(1+\lambda^2 t^2)$ increases strictly on $[-1,1]$. So the contracted difference is strictly below $\pi/4$. Consequently $P$ is strictly increasing, contradicting $P(z_1)=s=P(z_2)$.

This argument compares two **ordered mesh intervals** at each intermediate height calculation. The full intervals $[z_1,z_2]$ and $[x_1,x_2]$ may overlap.

## 4. The sign of the action

Along the path set
$$
 A_n=\int_s^q b_n(r)\,dr-\int_z^x f_n(r)\,dr-(h^2-d^2)/2 .
$$
By the shrinking neighborhoods, limits with $q>0$ are original selected points, while all data tend to zero at $q=0$. Hence the initial $s$ tends to zero and the final $s$ eventually exceeds $s_*$. Stop at the first attainment of $s_*$ and start at the last earlier attainment of the initial $s$ value.

The generated arc is simple by §3 and lies strictly below $b_n$. Its intermediate abscissae lie strictly between the endpoint abscissae. By [L189 §3](cuspaction.md), $\mathrm dA_n=(Y-b_n(s))\,\mathrm ds$ on the path, and closing the generated arc by verticals and the graph gives
$$
                  A_n(\mathrm{stop})<A_n(\mathrm{start}).
$$
The start data tend to zero since any positive limiting $q$ would have $s>0$. Pass to a convergent subsequence of stop data. Its limit is an original selected point with $s=s_*$ and $q\ge s_*>0$. Uniform convergence gives $A\le0$ there for the same action using $f,b$.

Write $a=d/h\in[-1,1]$ at this point. By (3) and $b(s)>Y$,
$$
         \int_s^q b(r)\,dr>hY-h^2/8 .
$$
For $0\le t\le1$ the lower graph satisfies
$$
 f(z+th)\le f(z)+h\min\{t,a+1-t\}.
$$
The two affine functions meet at $(1+a)/2$, giving
$$
 \int_z^x f(r)\,dr\le hf(z)+h^2\left(\frac a2+\frac{1-a^2}4\right).
$$
Since $Y=f(z)+h$, we obtain
$$
 \frac{2A}{h^2}>\frac14+\frac32a^2-a
               =\frac32(a-1/3)^2+\frac1{12}>0 .
$$
This contradiction proves the claim. The terminal estimate used no angle bound. Without (1) the generated image may fold, and the simple arc argument would need a replacement.

## 5. Turns on separated intervals

For $0\le x\le1/8$ let $r_n=4^{-n}$, $n\ge2$. Set $f=0$ off the intervals $[r_n,r_n+r_n^2]$. Starting at zero on each interval, give $f$ slope $(-1)^n/2$ on the first third and $-(-1)^n/4$ on the last two thirds. It returns to zero. Take $b(x)=2x^2$ plus a triangular bump of height $r_n^2$ on each $[r_n,r_n+r_n^3]$, vanishing at both ends with peak at the midpoint.

Both graphs are $O(x^2)$, and $b>f$ at positive $x$ since $|f|\le r_n^2/6$ on each modified interval. The lower graph is $1/2$-Lipschitz. A pair with $y<x<2y$ can meet at most one modified interval of $f$ between its two abscissae. Thus its angle increase is at most $\arctan(1/2)+\arctan(1/4)<\pi/4$. Across separated intervals the increase can reach $2\arctan(1/2)>\pi/4$ on sets of positive measure arbitrarily near zero, outside L188's ordered angle hypothesis. The upper graph has arbitrarily steep rises and drops, outside L190's one-sided bound in this frame.

This example distinguishes the local hypotheses. It makes no assertion about an arc of nonzero value on an actual Jordan curve.
