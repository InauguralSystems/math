# Two narrow cones on a finite range of scales

Status: Proof draft

## 1. A local test with a free inner disk

Assume no all-good inscribed square. Choose an arc $I$ between two distinct contacts $A,B$ of a common open interior disk $B(O,r)$, and a point $X$ on the open arc. Write $d=\operatorname{diam}I$. Choose two unit vectors $u_-,u_+$ with smaller angle $2\beta\in(0,\pi]$, in that order about a bisector $m$, so $u_\pm=e^{\pm i\beta}m$. Put
$$
                   s=\sin\beta,\quad q=\cos\beta,\quad
                   \eta=s^2/256 .
$$
Translate $X$ to zero. Make the following test on the **whole trace** in an open annulus:
$$
  sr/512<|Z|< 2.1d/s
  \quad\Longrightarrow\quad
  \min_{\sigma\in\{-,+\}}\left|Z/|Z|-u_\sigma\right|\le\eta .       \tag{1}
$$
Require $A,B$ to admit opposite assignments in (1). A point in the closed inner disk may be assigned either sign. Both contacts lie below the outer cutoff.

**If the test passes then $\mu(I)=0$.** The inner disk is entirely free. The directions, including their separation, can be chosen afresh on every arc.

Consequently a positive cyclic all-good square exists if every point of a Jordan curve meets at least one of these conditions.

* An interior disk touches it.
* The curve is locally a graph there in some direction.
* On a punctured neighborhood of the point its two arms separately lie in the two cones of (1), one arm in each, with no inner cutoff.

Indeed [L183](capchain.md) would supply one noncontact point strictly inside shrinking odd arcs. A local graph is impossible there by [L179](arcflux.md). At sufficiently short span all four vertices are in the graph piece, where strictly ordered projections contradict $V+Q=S+R$. In the third case, fix the two directions. Eventually the annulus lies in the prescribed neighborhood and the two contacts are on opposite arms.

In particular the last condition covers **distinct one-sided tangent rays**, including opposite rays. Here one takes both limits of unit directions away from the point. Neither arm has to be radially monotone. No claim of priority about regular subclasses is intended.

## 2. Choosing a shear by the far vertex

Suppose $\mu(I)\ne0$. Write $V=\gamma(u)$, $R=\gamma(u+g)$ and let $F$ be the argument increment on the complementary arc $R$ to $V$ as in [L181](midarc.md). For any continuous $\Psi$ from the plane to $[0,\pi]$ one can require
$$
 \begin{gathered}
 w=R-V=Le,\quad |e|=1,\quad
 W=(-i+t e^{-i\psi})w,\qquad t>0,\quad \psi=\Psi(S),\\
 S=V+W,\qquad Q=R+W,\qquad
 S,Q\in I^\circ,\qquad F(O)=\pi .                                 \tag{2}
 \end{gathered}
$$
The four vertices are on the curve, in positive cyclic order, and all good. In particular
$$
 V=O-ve,\quad R=O+be,\qquad v,b\ge r,\quad L=v+b\ge2r,\qquad
        (-ie)\cdot W=(1+t\sin\psi)L\ge L .                         \tag{3}
$$

To prove this start with the joint angular degree at $\pi$ of [L182 §1](capwidth.md) at zero shift. Add a variable $\psi$ and last equation $\psi-\pi/2=0$ to the rectangle problem. Replace the translation by the displayed formula, first interpolating its angle from $\pi/2$ to the variable $\psi$ with that last equation fixed. Now homotope the last output to $\psi-\Psi(S)$. Let $\psi$ range over a slightly enlarged interval, since at every zero it stays in $[0,\pi]$. This avoids solving an implicit equation for $S$.

At every selected zero the angle places $O$ on the open base, giving (3). Both far vertices are at distance at least $L>r$ from $O$, so neither can pass a contact endpoint. The square face is excluded. The gap stays on a compact band since $L\ge2r$. The parameter $t$ is bounded by size since $|W|^2=(1+2t\sin\psi+t^2)L^2$. The open and closed good tests of [L174](sidefan.md) apply throughout to positive strict parallelograms. Thus the signed degree stays nonzero, proving (2).

## 3. Bounding the translation

Let $P$ be scalar projection onto $im$. Choose $\Psi$ equal to $\beta$ on the closed lower cone about $u_-$ for $|S|\ge r$, and $\pi-\beta$ on the corresponding upper cone about $u_+$. Interpolate with values between them by weighting each value by distance to the other closed set and dividing by the sum of distances. The sets are disjoint. This choice rotates the assigned rays onto the bisector line,
$$
             e^{i\beta}u_-=m,\qquad e^{i(\pi-\beta)}u_+=-m .
$$

Take a hit of (2). For any trace point below the outer cutoff we have an assignment with
$$
           |Z-|Z|u_{\sigma_Z}|\le\eta |Z|+sr/256.                 \tag{4}
$$
Inside the free disk use $2|Z|\le sr/256$. Now $L=|S-Q|\le d$, and the opposite assignments at $A,B$ give
$$
 (s-\eta)(|A|+|B|)\le 2r+2sr/256,\qquad
 |O|\le r+\min(|A|,|B|)<1.1 L/s .
$$
In fact the last coefficient is at most $(1+257/255)/2$. Hence
$$
 |V|,|R|<2.1L/s,\qquad |V|+|R|<3.1L/s.
$$
All four vertices are below the outer cutoff since $S,Q\in I$, so (4) applies.

We have $|Pe|\ge0.96s$. For opposite base signs the transverse difference has magnitude at least $(s-\eta)(|V|+|R|)-2sr/256$, with sign given by the assignment of $R$. The same argument works for the far chord when its signs differ. For equal base signs, $w$ differs from $(|R|-|V|)u_{\sigma_V}$ by at most $4.1sL/256$. Thus $|Pe|\ge s(1-4.1s/256)-4.1s/256$.

We claim $t\le5.5/s$. If $|S|<r$, use $tL\le |W|\le|S|+|V|$. Otherwise $\psi$ is one of the two assigned angles and
$$
 |P(e^{i\psi}S)|\le\eta |S|,\qquad
 |P(e^{i\psi}V)|\le(2s+\eta)|V|+sr/256 .
$$
The second bound uses $|\sin(2\beta)|\le2s$. Taking the transverse component of $tLe=e^{i\psi}(S-V+iw)$ gives
$$
    0.96s t\le\eta(3.1/s+t)+(2s+\eta)2.1/s+s/512+1 ,
$$
which gives the claim. Thus all vertices satisfy $|Z|\le8.6L/s$, with errors in (4) bounded by $\epsilon L$ for $\epsilon=9.1s/256$.

## 4. The two parallel chords

Suppose one of $VR,SQ$ has both ends assigned to the same ray $u$. Taking its determinant against $u$ gives $|\det(e,u)|\le2\epsilon$. Hence every vertex assigned to this ray has absolute normal coordinate relative to $e$ at most $\epsilon L+2\epsilon|Z|$. The other chord either has a vertex with this same assignment or has both assigned to the other ray, where the same estimate then applies. Use one such vertex on each line. Their normal separation is at most
$$
          (2\epsilon+2\epsilon(2.1+8.6)/s)L<0.84L,
$$
contrary to (3).

Otherwise both chords span the rays. The common transverse sign of $R-V=Q-S$ implies $V,S$ are assigned alike, and likewise $R,Q$. Put $f=W/|W|$. The two translations have length at least $L$, so $|\det(f,u_\pm)|\le2\epsilon$. Resolving the base against $f$ gives
$$
 |\det(e,f)|\le (2\epsilon+\eta)(|V|+|R|)/L+s/256<0.24 .
$$
But $2sq=|\det(u_-,u_+)|\le4\epsilon$ by resolving along and perpendicular to $f$. Thus $q<1/2$, $s>\sqrt3/2$, and
$$
 |\det(e,f)|=\frac{1+t\sin\psi}{|-i+t e^{-i\psi}|}
           \ge\frac{1+ts}{1+t}\ge s .
$$
This contradiction proves the test.

The [checker](../CONEBAND.md) verifies the cone condition along entire polygon edges, including those crossing the two cutoff circles. It also checks the numerical margins with rational bounds. The argument leaves coincident tangent rays and unrestricted oscillations open.
