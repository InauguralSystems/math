# An interior disk chosen at a far vertex

Status: Proof draft

## 1. A moving version of the annulus test

Let $\Gamma$ be a positive Jordan curve bounding $\Omega$, with $K=\overline\Omega$ and $\rho(O)=\operatorname{dist}(O,\Gamma)$. Suppose there is a continuous $h:\Gamma\to\Omega$ such that
$$
          |X-h(X)|\le(1+\sqrt2)\rho(h(X))\quad(X\in\Gamma).
                                                                    \tag{1}
$$
Then $\Gamma$ inscribes a square of side at least $\sqrt2\min_X\rho(h(X))$, in positive cyclic order with all four corners good in the sense of [L175](fourgood.md). The center path may double back, surround a region or follow a bent corridor.

**Comparison.** For a constant center the ratio and size conclusion are exactly the Jordan instance of Benjamin Matschke, [On the Square Peg Problem and Its Relatives](https://arxiv.org/abs/1001.0186), Theorem 1.3. He treats any continuous loop generating the fundamental group of the closed annulus with radii $1,1+\sqrt2$ and gives side at least $\sqrt2$. We use injectivity. The variable center and the size dependence on its range are the points of the calculation here. We make no priority claim.

## 2. Quantitative statement

Let $E\subset\Omega$ be compact and connected, containing the image of $h$. Assume $\rho\ge r>0$ on $E$. Let $d$ be twice the radius of its smallest enclosing disk. Using just its diameter in the following bound also works. Put
$$
 f_r(d)=
 \begin{cases}
 (d+\sqrt{8r^2-d^2})/2,&0\le d\le2r,\\
 2r,&d\ge2r .
 \end{cases}
$$
Choose continuous disk radii $r\le u(X)\le\rho(h(X))$. Set a target side $s>0$ with
$$
      s\le 2r,\qquad s\le\max\{ f_r(d),\sqrt2\max_E\rho\}.          \tag{2}
$$
For $v\ge s/2$ put
$$
 P_s(v)=\min\{v\sin(\pi/8),\sqrt{v^2-s^2/4}\},\,
 c_s(v)=\sqrt{v^2-P_s(v)^2},\,
 G_s(v)=\sqrt{c_s(v)^2+(P_s(v)+2c_s(v))^2}.
$$
**A square as in §1 of side at least $s$ exists if**
$$
                      |X-h(X)|\le G_s(u(X))\quad(X\in\Gamma).       \tag{3}
$$
For (1) take $E=h(\Gamma)$, $u=\rho\circ h$, $r=\min u$, $s=\sqrt2 r$. Then $P_s(u)=u\sin(\pi/8)$ and $G_s(u)=(1+\sqrt2)u$.

## 3. When can a square contain a center?

Suppose an inscribed square of side $\ell<2r$ contains one point of $E$. No edge can meet $E$, since this would put an endpoint within $\ell/2<r$ of that set. Connectedness puts all of $E$ inside. Half a diagonal bounds the distance of any point in a square to its nearest vertex. Thus $\ell\ge\sqrt2\max_E\rho$.

In square-centered coordinates set $a=\ell/2$ and reflect each point of $E$ into $0\le x,y\le a$. With $b^2=x^2+y^2$,
$$
 r^2\le(a-x)^2+(a-y)^2\le 2a^2-b^2 .
$$
Indeed $x^2\le ax$ and $y^2\le ay$. Since $a<r$ this implies $b<a$. Also $x+y\ge b$ yields $r^2\le(a-b)^2+a^2$. So $E$ lies in the centered disk of radius $a-\sqrt{r^2-a^2}$. Hence
$$
                        d\le\ell-\sqrt{4r^2-\ell^2}.
$$
Inverting this increasing bound gives $\ell\ge f_r(d)$. In particular no square of side less than $s$ contains a point of $E$.

## 4. Moving the observer without losing degree

Suppose there is no all-good square of side at least $s$. By §3 the signed degree of [L176](observerbase.md) at a fixed $O_0\in E$ is odd. Use its coordinates
$$
 w=R-V,\quad L=|w|,\quad n=-iw/L,\qquad
 S=V+(1+t)Ln,\quad Q=R+(1+t)Ln .
$$
All four vertices lie on $\Gamma$ at a zero. The observer must lie on the open base segment $RV$, with $t>0$.

**First move.** Move the constant observer to $h(S)$. To justify this for arbitrary connected $E$, choose $0<r'<r$ so close to $r$ that all all-good inscribed squares have side less than $2r'$. This is possible even if $s=2r$. A sequence reaching that length would have a separated all-good limit by compactness. Use the component $U$ containing $E$ in
$$
                   \{O\in\Omega:\rho(O)>r'\}.
$$
This component is simply connected. A Jordan loop in $U$ encloses only points of $\Omega$ by the Jordan disk property. A point of the enclosed region at distance at most $r'$ from $\Gamma$ would have a segment to the trace crossing the loop, an impossibility. Thus each such loop fills in $U$, which is the planar criterion for simple connectivity.

Identify $U$ with the open unit disk by a homeomorphism. Extend the disk coordinates of $h$ from $\Gamma$ to the plane by coordinatewise continuous extension and projection onto a smaller closed concentric disk containing the image and the coordinates of $O_0$. Interpolate linearly there and map back. This gives a compact interior homotopy evaluated at $S$ even off the zeros. Every incidence has $L>2r'$ since both endpoints are on the trace. No selected square can occur on the $t=0$ face.

**Second move.** Extend $u$ to the plane with values in its closed range interval and write $v=u(S)$, $p=P_s(v)$, $c=c_s(v)$. Now move the observer to
$$
                       h(S)+\lambda p n,\quad 0\le\lambda\le1 .
$$
Only on the first two zeros of L176 must the observer be interior. There $S\in\Gamma$ and the clearance is at least $v-p\ge r(1-\sin(\pi/8))$. Hence the compactness argument of L176 §1 applies to this extension. At incidence the endpoints $V,R$ are on opposite sides of the observer along the base. Each is at distance at least $v$ from $h(S)$, so both distances to the observer are at least
$$
                     \sqrt{v^2-\lambda^2p^2}\ge c\ge s/2 .
$$
Thus $L\ge s$ and the square face stays clear throughout. The degree remains odd.

At $\lambda=1$ take a forced nonsquare rectangle. Relative to $h(S)$ the transverse coordinate of $S$ has magnitude at least $c$ and its coordinate in direction $n$ is
$$
                   p+(1+t)L>p+2c .
$$
This gives $|S-h(S)|>G_s(v)$, contradicting (3). Strictness comes from the longer side, so equality in (3) causes no difficulty.

## 5. Convex cores and sharp examples

For the closed unit disk $B$ and a nonempty compact convex set $E$, suppose
$$
                       E+rB\subset K\subset E+qrB ,
                \qquad 1\le q\le 1+\sqrt2 .
$$
Use the nearest point of $E$ as $h(X)$ and $u=r$. The guaranteed side is at least $\min(f_r(d),s_*)$, where
$$
 s_*=\begin{cases}
  2r,&q\le\sqrt5,\\
  r\sqrt{(q^2+1+\sqrt{-q^4+6q^2-1})/2},&\sqrt5<q\le1+\sqrt2 .
 \end{cases}
$$
Indeed for $z=s^2/r^2\le 2+\sqrt2$ the ratio $G_s(r)/r$ equals $1+\sqrt2$. Above that cut its square is $1+z+\sqrt{4z-z^2}$, decreasing to $5$. Solving for the upper endpoint gives the formula. At full ratio it gives $s_*=2r\cos(\pi/8)$. A stadium with center segment of length $10r$ and radius $r$ cannot meet the fixed-center annulus bound at any center. Its vertical width bounds any inner radius by $r$ and its horizontal width forces any outer radius to be at least $6r$.

**Sharpness for $q\le\sqrt5$.** Take $E=[-d/2,d/2]\times\{0\}$ and $K=E+rB$. By convexity and central symmetry any square in $K$ can be centered at zero with the same orientation and side by averaging it with its negative as sets. With half-side $a$, some vertex has $|y|\ge a$, hence $|x|\le a$ by $x^2+y^2=2a^2$. Its squared distance to the segment is
$$
             2a^2-x^2+(|x|-d/2)_+^2\ge a^2+(a-d/2)_+^2.
$$
The right side is the squared distance of each vertex of the centered axis-aligned square. Hence the largest possible side is exactly $f_r(d)$, obtained by equality with $r^2$. These examples work for every $d$. No sharpness claim is made for the other branch of $s_*$.

## 6. Interpolating disks

The function $G_s(v)$ is increasing and concave on $v\ge s/2$. Up to $v=s/(2\cos(\pi/8))$ set $z=\sqrt{v^2-s^2/4}$. Here $G_s=\sqrt{(z+s)^2+s^2/4}$, with second derivative
$$
          \frac{s^2}{4}\frac{zv^2-(z+s)G_s^2}{G_s^3 z^3}<0
$$
in the open interval. At the join its value and first derivative agree with those of the remaining linear piece $(1+\sqrt2)v$. This permits interpolation of assigned disks along polygon edges. The outer inequality follows by the triangle inequality and concavity. The inner disks must still be checked along the whole path.

The [checker](../MOVINGDISK.md) verifies (2) and (3) with rational data. On a bent thirteen-edge example the center path runs along two perpendicular segments and returns. Its squared diameter is $128$, the disk radius is one and the largest squared radius ratio is $89/16$. The test certifies a side of at least $39/20$. Increasing the requested side to two fails the test and says nothing about actual existence at that size.

Neither (1) nor the existence of a suitable field in (3) follows here from the Jordan condition. The proof provides a sufficient geometric condition in both L104 parity cases.
