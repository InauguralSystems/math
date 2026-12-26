# A129 · Equal chords on the original curve

Status: Proof draft

Suppose a Jordan curve $\Gamma$ has no inscribed square. Use **either** conformal clock
$$
                  p(t)=f(e^{2\pi it})
$$
where $f$ maps the open disk onto the interior, or the exterior disk onto the exterior with infinity fixed. Both clocks traverse the curve positively. Use the homeomorphic boundary extension in each case. The interior origin can be chosen freely.

For **every** $0<h\le1/2$ there are $0<a<b<h$ with the following property. Translate the four times
$$
                      t,\quad t+a,\quad t+b,\quad t+h
$$
as one block. Write $U,V,W$ for the three successive chord vectors and $u,v,w$ for their angles in radians, using one continuous real lift of the forward secant angle on $s<t<s+1$.

* With $|U|=|W|$, the rise $w-u$ takes values **strictly above and strictly below $\pi$**.
* With $w-u=\pi$, the ratio $|W|/|U|$ takes values strictly above and strictly below one.
* For **the same offsets**, both assertions hold also for $(U,V)$ and for $(V,W)$ with threshold $\pi/2$.

The translations may differ. Section 3 gives strict quantitative margins. Section 4 compares an integral of the two square errors together in the two clocks.

Thus a sufficient square test is to have **one span in one clock** at which equal-length disjoint forward chords never rise by more than $\pi$. It also suffices to bound that rise by $\pi$ on all sufficiently short chronological arcs in any positive parametrization, by uniform continuity of the change of clock. Only the upper bound at equal lengths is needed. For example, on a curve locally given by graphs the forward chords on a sufficiently short arc lie in one open half-plane. This recovers the locally monotone case of Stromquist, also checked directly in [L144](graphends.md).

## 1. Finding the offsets

Use the degree calculation of [L142 §3–4](levelgap.md). Under square exclusion, for any fixed forward gap other than a quarter, its positive cyclic type with all eight angle defects zero has odd degree on the exterior levels. The corresponding interior degree is its negative when both radii increase. Thus in **each** chosen clock there is a level of radius $\rho$ with a square of this type having first gap $1-h$. Relabel it cyclically so this is the gap from the fourth vertex back to the first. The other three gaps are positive and sum to $h$, as required. No common offsets on the two sides are assumed.

For the exterior alone there is another input. On the connected family of [L150 §4](quartercut.md), one minus the largest successive gap varies continuously, tends to zero at the collapsing end and to $3/4$ at the round end. At value $h$ the largest gap is unique. This gives the same choice of labels.

At the chosen level the **real** angle rises of the successive chords satisfy
$$
                      v-u=\pi/2,\qquad w-v=\pi/2.                  \tag{1}
$$
Indeed reversal to the following lap adds $\pi$ to the secant lift, by continuation from the round end. At the second vertex the change from the third to the first, seen in the interior lift, is $\pi/2$ by the vanishing defect. It can be read on the forward boundary arc avoiding the second vertex. Subtracting from $\pi$ gives the first equation. The third vertex gives the second. Physical square angles alone would give only congruences.

## 2. Moving the tests to the original curve

Put $s=(0,a,b,h)$, $z_j=e^{2\pi i s_j}$ and write $H_j$ for the following three normalized chords, $0\le j\le2$.
$$
\begin{aligned}
 H_j(x)&=(f(xz_{j+1})-f(xz_j))/x &&\text{inside},\\
 H_j(x)&=x(f(z_{j+1}/x)-f(z_j/x)) &&\text{outside}.
\end{aligned}
$$
They are holomorphic on the disk, continuous and nonzero on its closure. The removable values at zero are $c(z_{j+1}-z_j)$ where $c=f'(0)$ inside, and $f(w)=cw+c_0+O(1/w)$ outside. The linear terms in $x$ vanish outside.

Choose the logarithms $L_1=\log(H_1/H_0)$ and $L_2=\log(H_2/H_1)$ with imaginary parts $\pi b,\pi(h-a)$ at zero. These are the actual rises on every level, by continuation from the round end. The common normalization cancels. Put $L=(L_1,L_2)$ and let $t_*$ be the starting time at the selected square. Then
$$
 L(x_*)=L_*=(i\pi/2,i\pi/2),\qquad
 x_*=\begin{cases}
 \rho e^{2\pi it_*}&\text{inside},\\
 e^{-2\pi it_*}/\rho&\text{outside}.
 \end{cases}
$$
The three scalar tests are
$$
       L_1-i\pi/2,\qquad L_2-i\pi/2,\qquad L_1+L_2-i\pi .
$$
Each vanishes at $x_*$ and is nonzero at zero because $b,h-a<1/2$ and $b+h-a<1$.

For any such scalar $G$, every open ray from zero meets its boundary image. Indeed the image contains a neighborhood of zero by the open mapping theorem. The farthest point on the ray in the compact image must be attained on the boundary by the same theorem. The vertical rays impose equal physical lengths and strict angular inequalities. The horizontal rays impose the exact angle and strict length inequalities. This proves all three tests, even if some translations hit a scalar zero exactly.

If a test avoids zero on the boundary, its winding with increasing translation time is strictly positive inside and strictly negative outside, by the argument principle and the orientation of $x$. The same ray and winding rules hold for every holomorphic scalar of the log pair that vanishes at $L_*$ and is nonzero at $L(0)$.

## 3. How far along each ray?

Put $R=1/|x_*|>1$. Suppose $G(x)-G(0)=O(x^m)$, taking $m=1$ inside and at least $m=2$ outside. Every ray of argument $\theta$ is reached on the boundary at distance at least
$$
                   |G(0)|\,\frac{(R^m-1)^2}{4R^m}.               \tag{2}
$$
Indeed for $p$ greater than the farthest distance reached, the image avoids the slit $e^{i\theta}[p,\infty)$. Take the square root with positive real part and put
$$
 Q=\frac{\sqrt{1-e^{-i\theta}G/p}-1}{\sqrt{1-e^{-i\theta}G/p}+1}.
$$
Then $|Q|<1$, $Q(x_*)=0$ and $Q(x)-Q(0)=O(x^m)$. Compose with a disk automorphism sending $Q(0)$ to zero. The Schwarz lemma of order $m$ gives $|Q(0)|\le R^{-m}$. Use $G=-4p e^{i\theta}Q/(1-Q)^2$ at zero and decrease $p$ to the farthest distance to obtain (2).

For the exterior opposite-chord test the two rises at exact equality of lengths reach at least $\pi+\Delta$ and at most $\pi-\Delta$, where
$$
 \Delta=\frac{(R-R^{-1})^2}{4}
 \sqrt{\log^2\frac{\sin\pi(h-b)}{\sin\pi a}+\pi^2(1-b-h+a)^2}.
$$
At exact rise $\pi$ the length ratio reaches at least $e^\Delta$ and at most $e^{-\Delta}$. This margin can go to zero as the level approaches the curve.

There is a simultaneous bound in four real dimensions. The convex hull of the boundary log pairs contains
$$
                     L_*+\frac{R^m-1}{2}(L_*-L(0)).             \tag{3}
$$
Here $m$ is a common order for the two increments. Subtract a real linear functional of $L$ from its boundary supremum. The result is the real part $u$ of a holomorphic function with nonnegative real part and the same order of flatness. If nonconstant, remove the constant imaginary part at zero and use the Cayley transform sending $u(0)$ to zero. Schwarz gives $u(x_*)\ge (R^m-1)u(0)/(R^m+1)$. Rearranging gives precisely the support inequality for (3). Constant functionals give equality.

## 4. One integral for the two errors

The two physical errors $P=(V-iU,W-iV)$ never vanish together on the original curve under square exclusion. Normalize this pair to the unit sphere in $\mathbb C^2$ by $g=P/\|P\|$. Define its mean turn by the absolutely convergent series
$$
             T(g)=\sum_{n\in\mathbb Z} n\|\widehat g(n)\|^2,\qquad
 \widehat g(n)=\int_0^1 g(t)e^{-2\pi int}\,dt.
$$
For a smooth loop this is $(2\pi)^{-1}\int\operatorname{Im}\sum_j\bar g_j\,dg_j$. For one smooth unit component this gives the winding number. With two it need not be integral.

At **any** offsets as above, put $B=(H_1-iH_0,H_2-iH_1)$. Let $N$ count common zeros of its entries in the open disk with minimum multiplicity. Divide $B$ by the product of their linear factors with these multiplicities and call the resulting pair $C$. Then
$$
 \begin{aligned}
 A&=\frac1\pi\int_{|x|<1}
       \frac{|C_1 C_2'-C_2 C_1'|^2}{\|C\|^4}\,dA(x)\ge0,\\
 T(g)&=\begin{cases}
      1+N+A&\text{inside},\\
      1-N-A&\text{outside}.
      \end{cases}
 \end{aligned}\tag{4}
$$
In particular at the offsets found in §1,
$$
                T(g_{\rm in})\ge2,\qquad T(g_{\rm out})\le0.
$$
In fact $N\ge1$ at those offsets. Each integral uses the actual physical errors in its own boundary clock. These are different loops. One cannot cancel the two area terms by a change of parametrization.

**Proof.** The common zeros are finite by compactness, absence of boundary zeros and $B(0)\ne0$. First normalize on circles of radius $r<1$ containing all common zeros. With increasing argument the common factors contribute $N$ by the argument principle. For the remainder integrate the form $\operatorname{Im}\sum_j\bar C_j\,dC_j/\|C\|^2$ and divide by $2\pi$. Its exterior derivative is twice the area integrand before division. Stokes gives the truncated area. In the original positive traversal the parameter $x$ goes around positively inside and negatively outside. On either side the unnormalized chord vectors have an extra common factor of phase $e^{2\pi it}$, contributing one.

For the boundary passage, $B$ has finite Dirichlet integral. Inside this follows from the finite area of the bounded disk and the power series for $f$ after removing its constant term and dividing by $x$. Outside the Laurent coefficients $c_n$ of $w^{-n}$ satisfy $\sum_{n\ge1} n|c_n|^2<\infty$ by the area theorem, and the normalized chords use the powers $x^{n+1}$. In both cases the coefficients $B_n$ satisfy $\sum n\|B_n\|^2<\infty$. Thus $B(r\,\cdot)$ converges uniformly and in the half-derivative norm on the circle.

Here the squared seminorm $\sum |n|\|\widehat g(n)\|^2$ is also the double integral of
$$
         \frac{\|g(t)-g(s)\|^2}{|e^{2\pi it}-e^{2\pi is}|^2}
$$
in normalized times, by Fourier orthogonality applied to differences. Normalization preserves this convergence. Indeed use a smooth cutoff of $z/\|z\|$ near zero, immaterial on the final collar. For the difference between the normalized loops write the input difference times the average derivative along their connecting segment. These matrices are uniformly bounded, with bounded seminorms by the Lipschitz bound on the derivative and the double integral. The product difference estimate now gives convergence since the input difference tends to zero both uniformly and in seminorm. Multiplication by the common phase and reversal of time preserve convergence. Cauchy–Schwarz gives continuity of $T$ in this norm. Taking $r\uparrow1$ proves (4), including finiteness of the area.

**Strictness.** The integral $A$ vanishes precisely when all the coefficient vectors of $B$ lie on a single complex line. Indeed a zero integrand makes the ratio of the components constant wherever defined, with the coordinate axes allowed. For
$$
       u_j(n)=z_{j+1}^n-z_j^n,\qquad
       M_n=(u_1(n)-iu_0(n),u_2(n)-iu_1(n))^t,
$$
the vectors are scalar multiples of $M_n$ using the corresponding Taylor or Laurent coefficients of $f$.

Inside, if the coefficients of $w,w^2,w^3$ are all nonzero, $A>0$ at **every** admissible set of offsets. Indeed the vectors $(z_j^n)_{j=0}^3$ for $0\le n\le3$ form a basis by Vandermonde. The linear map sending them to $M_n$ has rank two and kills the constant vector. Hence $M_1,M_2,M_3$ span two dimensions. This gives $T>2$ at the offsets of §1.

One can always arrange this by choosing the interior clock once. Precompose any interior map $f$ by $(w+p)/(1+\bar p w)$ for $|p|<1$. The coefficient of $w^n$ is real analytic in $p$. In its series near zero the pure $\bar p^{n-1}$ term has coefficient $(-1)^{n-1} f'(0)$, as one sees by formally setting $p=0$ while keeping $\bar p$ in the expansion. Thus none of these coefficients is identically zero. A finite intersection of their open dense nonzero sets is dense.

Outside, if the Laurent coefficient of $w^{-1}$ is nonzero then $A>0$ and the selected offsets give $T<0$. Indeed
$$
  \Re\det(M_1,M_{-1})=2\Im\big(u_0(1)\overline{u_2(1)}\big)<0
$$
since the rise from the first to the last chord of the unit circle is $\pi(b+h-a)\in(0,\pi)$.


Thus **one** span at which every admissible exterior pair of offsets gives $T>0$, or every interior pair gives $T<2$, would suffice to force a square. In the chosen interior clock with $A>0$ everywhere, even $T\le2$ at all offsets of one span would suffice. A proof that some such bound holds is missing. Neither (4) nor the sign change in §2 identifies the two loops.

## 5. A square on a Cassini oval

Put
$$
 c=24/25,\quad F(w)=w\sqrt{1+c/w^2},\qquad R=(128/125)^{1/4}.
$$
Use the square root taking value one at infinity. The map is holomorphic and univalent on $|w|>\sqrt c$: squaring determines $w$ up to sign, and the two signs give opposite nonzero values. Also $F'=w/F$. Its level $|w|=r\ge1$ maps onto the smooth positive Cassini oval $|z^2-c|=r^2$, with bounded side $|z^2-c|<r^2$.

**Rational physical data.**

At the strict exterior level $R>1$ take
$$
    (A,B,C,D)=\tfrac15(2-2i,\ 6-2i,\ 6+2i,\ 2+2i).
$$
The upper vertices have preimage squares
$$
                w_C^2=(8+24i)/25,\qquad
                w_D^2=(-24+8i)/25.
$$
The upper right quadrant supplies the square roots. Indeed $\operatorname{Im} F(w)^2=\operatorname{Im} w^2$ and the sign on the positive real axis fixes the quadrant. The lower points follow by conjugation. Put $\delta=\arctan(1/3)$, $\alpha=\pi/4-\delta/2$, $\beta=\pi/2-\delta/2$. The four arguments are
$$
            -\beta,\ -\alpha,\ \alpha,\ \beta .
$$
The short span in turns is $h=1/2-\delta/(2\pi)<1/2$. In the notation of §1, $a=1/8$, $b=h-1/8$. All four interior angle tests pass. Indeed
$$
           |z^2-c|^2=(x^2+y^2-c)^2+4cy^2
$$
is increasing in $y^2$ and strictly convex in $x^2$. Throughout the filled square it attains the maximum only at the four vertices. Thus the three target rays at each vertex (including their intermediate directions in the geometric square) can use a single branch on that wedge.

**The equal-length test on the original oval.**

In §§5–6 use radians for the translation parameter $t$. Translate the above four arguments by $t$ on the original level $|w|=1$. Let $U=B-A$, $V=C-B$, $W=D-C$ now denote these boundary chords. At $t=0$, $|U|=|W|$. Put $k=1/\sqrt{10}$. Vary the coefficient of $1/w^2$ in the map from 0 to $c$. At coefficient $q$ the two upper vertices have squares
$$
                    C^2=q+k+3ik,\qquad D^2=q-3k+ik .
$$
Their positive real parts satisfy $x_C>x_D$, since both the real parts and moduli of their squares are ordered (the latter strictly for $q>0$). The upper heights are equal at $q=3k$, which is the normalized exterior square. For $q>3k$ we have $y_C>y_D$, since
$$
      \frac{d}{dq}\log(y_C/y_D)
            =\frac{1}{2|D|^2}-\frac{1}{2|C|^2}>0.
$$
Here $c>3k$ by squaring. Consequently $U$ points to the right and slightly down, $V$ up, and $W$ to the left and slightly down. The lifted argument of $W$ minus that of $U$ exceeds $\pi$, by continuous choice from $q=0$ with $U$ in the right and $W$ in the left half-plane. Both successive rises exceed $\pi/2$.

At $t=\pi/2$ reflection is about the vertical axis and $W=\bar U$. Now
$$
                      A^2=q+3k+ik,\qquad B^2=q-k+3ik .
$$
Both points are in the first quadrant with $x_A>x_B$ and $y_A<y_B$ (use $2xy=\operatorname{Im}z^2$). So $U$ is in the second quadrant and $W$ in the third on the continuous angle lift. Thus $|U|=|W|$ with rise strictly less than $\pi$. Both successive rises are below $\pi/2$.

## 6. Three exact windings

Let $\zeta_j$ be the unit vectors with the four arguments in §5. Extend the translated vertices to the disk by $Z_j(x)=x F(\zeta_j/x)$, agreeing up to a common rotation on $x=e^{-it}$. Write $A,B,C,D$ for these normalized analytic coordinates and put $q=c x^2$. Their squares are
$$
  (A^2,B^2,C^2,D^2)=q+k(-3-i,\ 1-3i,\ 1+3i,\ -3+i).
$$
If $W+U=0$, write $A=m-v,C=m+v,B=m+u,D=m-u$. Then
$$
          mv=k(1+i),\quad mu=k(1-i),\quad v=iu .
$$
Also $4ik=A^2+C^2-B^2-D^2=-4u^2$, so $u^2=-ik$ and $m^2=2k$. Averaging the four squared coordinates gives $q-k=m^2$, hence $q=3k$.

If $V=iU$ put $p=U$. Then $2Bp-p^2=4k-2ik$ and $2iBp-p^2=6ik$. This gives $p^2=2k$ and $q=B^2-k+3ik=3k$. The condition $W=iV$ is the reflected version, so likewise requires $q=3k$.

Conversely at $q=3k$ all three identities hold by §5. Each root as a function of $q$ is simple. Put $p=\sqrt{2k}$ there, so the four vertices are $p(1-i,3-i,3+i,1+i)/2$. Since $dZ/dq=1/(2Z)$, direct substitution gives
$$
 \frac{d}{dq}(W+U)=-\frac{4i}{5p},\qquad
 \frac{d}{dq}(V-iU)=\frac{-2}{5p}.
$$
The third follows by reflection. Thus each residual has just the two simple zeros $x=\pm1/R$ inside the disk, with none on the boundary. At both roots the angle lifts are the desired ones (the analytic coordinates depend only on $q$ and at positive $x$ use §5). Therefore each of
$$
 \log(W/U)-i\pi,\qquad \log(V/U)-i\pi/2,\qquad \log(W/V)-i\pi/2
$$
with the canonical branches in §2 has winding **$-2$** as the boundary translation $t$ increases by $2\pi$.

For the opposite-parallel comparisons one can also use §5 and continuity to obtain a translation in $(0,\pi/2)$ with lifted rise $\pi$. It has unequal lengths since $W+U$ has no boundary zero. Reflection $t\mapsto-t$ exchanges the lengths and preserves the lifted rise. This example tests the holomorphic transfer with a genuine level square. No square exclusion is asserted for the original oval.

Here $N=2$ in (4) and the coefficient of $w^{-1}$ is $c/2\ne0$. Thus the normalized pair of physical errors has $T<-1$, where the extra unit in (4) accounts for the physical rotation. The [checker](../CHORDRISE.md) certifies the three normalized residual windings directly on the boundary by rational enclosures, independently of the elimination. At $c^2=89/100$ it gives $(0,0,0)$. At $c^2=9/10$ the residuals hit zero and it withholds a result. At $c^2=576/625$ it gives $(-2,-2,-2)$.

```
python3 chordrise.py examples/chordrise.json
python3 -m unittest -v test_chordrise
```
