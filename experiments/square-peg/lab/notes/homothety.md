# A48 · Two nearby homothetic convex levels

Status: Proof draft

## 1. Statement

Let $K$ be a planar convex body with $0$ in its interior, and $g$ its gauge. Assume that $K$ is not a disk centered at zero. Then some $d_0,c,s_0>0$ depending only on $K$ have the following property. For $0<d<d_0$, suppose two continuous paths $Z_1,Z_2$ on compact intervals satisfy
$$
 |g(Z_1)-1|\le c d^2,\qquad |g(Z_2)-(1+d)|\le c d^2
$$
and on each path the oscillation of the lifted polar argument about zero is at least $4\pi$. Their union contains a square of side at least $s_0$. No ordering, simplicity, monotonicity or differentiability of either path is required.

If $K$ has all square directions, we get adjacent vertices $A,B$ on the first path and $C,D$ on the second in counterclockwise geometric order $A,B,C,D$. We can replace $d^2$ by $d$ when $K$ is not invariant under the quarter turn $J$ about zero or when $K$ is a polygon. The exponent two works uniformly in $d$ for each fixed quarter-symmetric nondisk, including nonsmooth bodies with no strict convexity assumptions. A disk with a different center is included in the linear case. For such disks see also the explicit constants of [A42](offsets.md).

For a body missing one direction, [A34](directions.md) already supplies the result on the first path alone, with a positive size bound by the compact parameter box there. We therefore suppose that $K$ has every square direction. By A34 §§6–7 the CCW boundary has a Lipschitz homeomorphic parametrization
$$
 P(\theta)=c(\theta)+s(\theta)e(\theta),\quad e(\theta)=(\cos\theta,\sin\theta),\quad
 s>0
$$
with $c,s$ periodic of period $\pi/2$. Here and below the center function $c(\theta)$ is distinct from the tolerance constant. It vanishes identically precisely when $JK=K$, by uniqueness of each square in A34 and the concentric inscribed squares for a quarter-symmetric body.

## 2. A two-dimensional test

Choose continuously on a rectangle $(x,t)\in[0,1]\times[0,t_0]$ two points $A,B$ of $\partial K$. Complete the oriented square
$$
 C=(I+J)B-JA,\qquad D=(I-J)A+JB.
$$
At $t=0$ take $A=P(\theta(x)),B=P(\theta(x)+\pi/2)$, where $\theta(x)$ ranges in a compact interval of length strictly less than $2\pi$. Then all four vertices have positive distance from zero, the side length has a positive lower bound and each vertex has arguments in a fixed open interval of length $2\pi$, with room to spare. Indeed $P$ induces an increasing homeomorphism of polar angles. These properties persist for all sufficiently small $t_0$.

Write
$$
 F=\max\{g(C),g(D)\}-1-d,\qquad G=g(C)-g(D).
$$
It suffices to prove for some $p=1$ or $2$ that $F=-d$ at the bottom, $F\ge\kappa>0$ on top and, on the left and right sides whenever $|F|\le d/2$, $G$ has prescribed opposite signs with $|G|\ge\kappa d^p$. Here $\kappa$ is independent of small $d$. The boundary norm of $(F,G)$ is then bounded below by a constant times $d^p$. The degree is $\pm1$, since we can deform $G$ linearly to $\pm(2x-1)$ with the indicated signs, then $F$ to $2t/t_0-1$, preserving the exclusion of boundary zeros.

To transfer, take four independent times $u_A,u_B,u_C,u_D$ on the two paths in the indicated assignment. Set $\rho_j=g(Z_{i(j)}(u_j))$. Replace $A,B$ by $\rho_A A,\rho_B B$, recompute $C,D$, and in $(F,G)$ take the maximum and difference of $g(C)-\rho_C,g(D)-\rho_D$. All changes are $O_K(c d^p)$ by Lipschitz continuity of the gauge. The boundary exclusion persists for small enough tolerance constant, also if the four measured gauges are linearly interpolated back to their nominal values. Each vertex still has a lifted target argument $\beta_j$ in its original open interval. Restrict each path to a traversal between its angular extrema, reversing time if necessary and rescaling to $[0,1]$. Shift each target interval separately by a multiple of $2\pi$ to fit in the corresponding lifted range. Adjoin the equations $\arg Z_{i(j)}(u_j)-\beta_j=0$ in these lifts. Their signs exclude their respective time faces. Interpolate the gauges back to their nominal values and then deform the four timing equations to $2u_j-1$. Product degree gives a common zero of the initial six equations. Equal positive gauges and angles give the desired vertices.

## 3. A common top-face observation

Use $A=P(\theta),B=P(\theta+\pi/2+\tau)$ for $0<\tau<\pi/2$. Then
$$
 \max\{g(C),g(D)\}>1.
$$
Indeed take side coordinates for the original square with $A=(0,0)$ and the next old vertices $(1,0),(1,1),(0,1)$. Then $B=(1+u,v)$ with $u,v\ge0$ by convexity and cyclic order, as in A34 §7, and $u+v>0$. We get $D=(-v,1+u)$ and $C=(1+u-v,1+u+v)$. If $u,v>0$ then $D$ is strictly beyond the two supports of the *square* at the old fourth vertex, hence outside $K$ by A34 §2. If $u>0,v=0$, the same holds for $C$. If $u=0,v>0$ and $D\in K$, the old fourth vertex lies inside the segment from $D$ to $(1,1)$. Thus $y=1$ is a supporting line of $K$ and $C$ lies outside. This proves the observation. In particular any continuous compact family with $0<\tau<\pi/2$ along its upper face has the required uniform top gap for all sufficiently small $d$.

## 4. When the centers do not all vanish

At almost every $\theta$ write
$$
 P_j=P(\theta+j\pi/2),\quad v_j=P'(\theta+j\pi/2),\quad
 q_j=\det(P_j,v_j),\quad
 H=s^2+(s')^2-|c'|^2 .
$$
All $q_j$ and $H$ are strictly positive almost everywhere. To see this, in the frame $e,Je$ write $c'=(U,V)$. A34 §7 gives $|U|+|V|+|s'|\le s$ on passing to the derivative. Equality $H=0$ or any $v_j=0$ forces $s'=0$ and $c'$ equal to one of $\pm s e,\pm s Je$. Then some other velocity is nonzero and parallel to a side through its vertex. The velocity line supports $K$ by differentiating against any support normal there, so that side lies on a boundary face. The possible side directions are countable, since nontrivial maximal flat faces have disjoint relative interiors on a rectifiable boundary. Discard these angles. Each nonzero velocity determines a unique normal and gives $q_j>0$ by positive orientation and interiority of zero. The gauge is differentiable at $P_j$ with gradient $-Jv_j/q_j$ by uniqueness of the support there.

If $q_0=q_1=q_2=q_3$ almost everywhere, then $c\equiv0$. In fact, writing $e_j=J^j e$ gives
$$
 q_j=s^2+\det(c,c')+\big(s c+s'Jc-sJc'\big)\cdot e_j .
$$
Here $\det(c,s'e_j)=s'Jc\cdot e_j$ while $\det(se_j,c')=-sJc'\cdot e_j$. Equality of all four values forces the coefficient of $e_j$ to vanish by comparing opposite indices. Dividing by $s^2$ gives
$$
 (c/s)'=-J(c/s)
$$
almost everywhere. The positive continuous radius has a positive minimum, so $c/s$ is Lipschitz. It follows that $c/s=e^{-\theta J}v$ for a fixed vector $v$, which must vanish by quarter-periodicity.

Consequently, if $c$ is not identically zero, fix a good $\theta$ at which the four $q_j$ are not all equal. Holding $A=P_j$ and moving $B=P_{j+1}(\theta+t)$ (meaning $P(\theta+(j+1)\pi/2+t)$), the two gauge derivatives at $t=0$ are
$$
 \partial_t g(C)=H/q_{j+2},\qquad \partial_t g(D)=H/q_{j+3}.
$$
For the first, $(I+J)v_{j+1}=v_{j+2}+Jv_j$ by differentiating the original square identity, and $-v_{j+2}\cdot v_j=H$. For the second use $-v_{j+3}\cdot v_{j+1}=H$ directly. Among the four choices of $j$ the derivatives of $G$ therefore include both signs.

Use these two angles as lateral faces, interpolating $\theta(x)$ across a proper interval of length less than $2\pi$ and using $\tau=t$ in §3. On the two faces $G$ has opposite signs and $|G|\ge c_1 t$ for all sufficiently small $0<t\le t_0$. Since $F+d\le c_2 t$, this gives the required linear bound whenever $|F|\le d/2$.

## 5. Quarter symmetry and caps

Suppose $JK=K$ and $K$ is not a disk. Choose two unit normals $n$ for which the support point $p$ is unique, $T=p\cdot Jn$ is respectively positive and negative, and $K$ is contained in a disk tangent at $p$ of finite radius $M$ with this normal. Here is a construction. The nonconstant Lipschitz support function on angles has derivatives of both signs. At differentiability directions the support points are unique and the derivative is $p\cdot Jn$, as follows by the support inequalities. For such an initial $n_0$, maximize $|x+L n_0|$ over $K$. Any maximizer tends to the original support point as $L\to\infty$ by expanding the square, and the normal from $-L n_0$ tends to $n_0$. For large $L$ the sign persists. The enclosing disk has the claimed property and certifies uniqueness of contact with the new support line.

For either choice set $e=Jn$, $h=p\cdot n$. Since $\pm Jp\in K$ and the maximizer in direction $n$ is unique, $h>|T|$. Every normal $m$ at $p$ makes angle at most $\pi/4$ with $p$ by the same quarter symmetry. Thus $m\cdot n>0$ for every such normal. In particular $p-\delta n$ is interior for small positive $\delta$ by compactness of the support inequalities. Nearby sections $x\cdot n=h-\delta$ have tangential projection intervals containing $T$ in their interiors. They are strictly nested as $\delta$ increases from zero through a sufficiently short interval. Indeed use concavity of the right endpoint and convexity of the left endpoint. Each endpoint starts at $T$ and moves strictly away from $T$ on a small initial interval by the strict interior condition and continuity. The width $\ell$ is therefore a continuous strictly increasing parameter. Write the intervals as
$$
 [T+m(\ell)-\ell/2,\ T+m(\ell)+\ell/2].
$$
Then $m(0)=0$ and $m$ is $1/2$-Lipschitz by nesting.

Let $a,b$ be the left and right endpoints in these coordinates. They are ordered CCW across the short cap. Set $A=a,B=Jb$. In this case
$$
 -C=b+\ell n=:V,\qquad JD=a+\ell n=:U.
$$
The two gauges are $g(V),g(U)$ by symmetry. For
$r=\max(g(U),g(V))$ we have
$$
 c_1\ell\le r-1\le c_2\ell .
$$
The upper bound follows by Lipschitz continuity. The lower follows by evaluating at a support normal at $a$ since all such normals have uniformly positive dot product with $n$ for $a$ sufficiently close to $p$, by compactness.

The section of $rK$ containing $U,V$ has width at least $\ell$ and is in the same cap range for small $\ell$. Its tangential projection contains that of the $rK$ cap chord of width exactly $\ell$. The center of this shorter interval differs from the tangential midpoint of $U,V$ by
$$
 (r-1)T+r m(\ell/r)-m(\ell).
$$
The last two terms together have absolute value at most $(r-1)\ell$ by the Lipschitz estimate. If $T>0$ the right endpoint of the actual section therefore exceeds the coordinate of $V$ by at least $c_3\ell$. Its left endpoint is at least $\ell$ away, since $U$ is in the section. For $T<0$ the same two-sided clearance holds at $U$. Call the point with clearance $W$.

This tangential clearance gives $r-g(W)\ge c_4\ell^2$. Indeed, for any unit normal $m_*$ with $|m_*\cdot e|\ge\epsilon\ell$ evaluate the support gap at $W$ against the two available section points $W\pm c_5\ell e$. The gap is at least $c_5\epsilon\ell^2$. For the remaining normals near $n$, compare with $rp$. The cap depth $(rp-W)\cdot n$ is at least $\ell^2/(8rM)$, since a chord of length at least $\ell$ in the enclosing disk of radius $rM$ has at least this depth. Also $|(rp-W)\cdot e|\le |T|(r-1)+\ell=O(\ell)$. Choosing $\epsilon$ small gives a lower bound by a constant times $\ell^2$. Normals near $-n$ have a fixed positive gap, since $W\to p$ and $p\cdot n>0$. Dividing by the bounded positive support function and taking the infimum proves the gauge bound. Consequently $G<0$ for $T>0$, $G>0$ for $T<0$, and $|G|\ge c_4\ell^2$. This implies the lateral estimates when $|F|\le d/2$.

For a quarter-symmetric polygon choose the two normals strictly inside vertex cones with the requisite signs, possible by avoiding finitely many face normals in the initial choice. The depth estimate improves to $c_6\ell$ since the supporting wedge at the vertex bounds chord length by a constant times depth. The same argument with $\epsilon$ in place of $\epsilon\ell$ gives $|G|\ge c_7\ell$. This includes the ordinary square.

Finally fill the parameter rectangle. On each lateral side let $t=\ell$ and use the chosen cap points $a(t),b(t)$, with $a(0)=b(0)=p$. Lift their $P$-parameters to $\theta(t),\theta(t)+\tau(t)$ continuously so $\tau(0)=0$ and $0<\tau(t)<\pi/2$ for small $t>0$. Choose the two initial $\theta$ values in a proper interval of length less than $2\pi$. For each $t$ interpolate $\theta$ and $\tau$ separately between the sides, using $A=P(\theta)$, $B=P(\theta+\pi/2+\tau)$. This agrees on each side because $P(\alpha+\pi/2)=JP(\alpha)$. Take $t_0$ small. The top face now follows from §3, completing the proof.

## 6. Scale restriction

On a band $b\le g(Z)\le(1+d_0/2)b$ of any square-free path, two subintervals each carrying $4\pi$ angular oscillation must have midpoint gauges $r_1,r_2$ and widths $w_1,w_2$ satisfying
$$
 |r_1-r_2|^p\le C_K b^{p-1}\max(w_1,w_2)
$$
by scaling both intervals by the smaller midpoint gauge. The exponents are as above. Thus two disjoint concentrations of turns at nearby but distinct limiting homothetic scales are excluded, with no prescribed angular law. Common-center disks evade this argument. Concentration at a single level remains possible under this estimate alone.

## 7. Explicit constants for two square levels

There is a direct variant with explicit constants for $g(x,y)=\max(|x|,|y|)$. Put
$$
 0<r<R<3r,\qquad h=\min(R-r,3r-R)/8,\qquad \eta=h/4.
$$
Take two arbitrary continuous paths with $|g(Z_1)-r|\le\eta$, $|g(Z_2)-R|\le\eta$, and polar-angle oscillation at least $3\pi$ on each. Then there is a square with adjacent pairs as in §1 and squared side strictly greater than $(R+r-2h)^2/2$.

Use the following four-dimensional parameter box
$$
 R-2r-h<x<r+h,\qquad |u-r|, |v-r|, |z-R|<h .
$$
The parameterized CCW square is
$$
 A=(x,u),\quad B=(-v,b),\quad C=(z-v-x,-w),\quad D=(z,u-v-x),
 \quad b=x+u-z,\quad w=v+z-u.
$$
Indeed $D-A=J(B-A)$ and $C=B+D-A$. The squared side is $(x+v)^2+(z-x)^2\ge(z+v)^2/2$. On the closed box $u,v>0$, $x\ge-r+7h$, $b\le r-5h$, both $|z-v-x|,|u-v-x|\le r+3h$ and $w,z\ge R-3h>r+3h$. Consequently the four gauges are
$$
 \max(x,u),\quad \max(-b,v),\quad w,\quad z .
$$
If all four differ from $r,r,R,R$ by at most $\eta$, then $x,u,v\le r+\eta$, $b\ge-r-\eta$ and $|u-v|\le2\eta$. We cannot have both $u,v<r-\eta$, since that would imply $x-b\ge2r-2\eta$ whereas $x-b=z-u\le R-r+2h\le2r-6h$. Thus $u,v\ge r-3\eta$ and $x=b-u+z\ge R-2r-3\eta$. These bounds put every such point strictly in the box.

The degree of this gauge map at $(r,r,R,R)$ is $\pm1$. Indeed perturb the first target to $r+\eta$ without a boundary zero. At a solution $w=z=R$ implies $u=v\le r$, hence $x=r+\eta$. This gives $b\ge 2r-R-2\eta>-r$, so $u=v=r$. Conversely these coordinates work, and the four active affine equations $x=r+\eta,v=r,w=z=R$ have independent gradients. This perturbation resolves the interval of unperturbed zeros.

Each vertex stays in a fixed open half-plane through zero because $u,v,w,z$ are positive. Thus $3\pi$ of lift range suffices to fit each open target semicircle. Adjoin the four independent angle equations exactly as in §2, now using as radial equations the four vertex gauges minus the measured path gauges. The box boundary is excluded even throughout the interpolation to the nominal radii. The degree argument proves the claim. A similarity of the entire frame multiplies the squared side bound by its squared scale.

## Scope

The proof needs two nearby levels at which the error is small compared with their separation raised to the stated power. It gives no test for a path that concentrates its turns on just one level. Section 7 uses a special coordinate calculation for square levels.

[Exact tests for rotated and translated square levels](../HOMOTHETY.md)
