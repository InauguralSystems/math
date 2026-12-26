# Continuous barriers in the triangle comparison

**Post hoc proof draft.** The [preregistration](collar-prereg.md) allowed
only its specified diagonal triple as a barrier witness. Under the full
rule, the [recorded outcomes](../collarablation.csv) at **each** threshold ($A/16$ and $A/8$) and
on **each** grid ($8$, $16$ and $32$ cells per side) were two base
clearances, $(8,7)$ and $(9,6)$, six late barriers and ten unresolved
cases. The original prediction failed. The following analysis leaves
those scores unchanged.

All ten unresolved cases have continuous barriers at both thresholds.
The six early cases have a second triple over the very same diagonal.
The four remaining base cases have a different segment of missing corners
coming from two points on the hypotenuse.

## Setup

Use the counterclockwise polygons of the registration, with legs $a,b$
and area $A$. Write $f$ for the integral of
$\lambda=(x\,dy-y\,dx)/2$ along the polygon from the origin. A triple
on the trace must satisfy $Z-Y=i(Y-X)$, with $i(u,v)=(-v,u)$.
Its missing corner $W=X+Z-Y$ is marked if
$$
 d_A(G-H(W))\ge h,\qquad G=f(X)+f(Z)-f(Y),\qquad
 d_A(s)=\min_{k\in\mathbb Z}|s-kA|.
$$
Here $H(x,y)=f_0-5/8+y-xy/2$, with $f_0=5/8$ on base and late,
and $f_0=5/8+ab/8$ on early.

Throughout, $5/4\le t\le 7/4$. Each witness below gives a continuous
graph $W=(x(t),t)$ with $1<x(t)<2$. Any left-to-right path in
$[1,2]\times[5/4,7/4]$ must meet this graph, since its horizontal
coordinate minus $x$ evaluated at its height changes sign.

## Early detours

Put $D=ab/8$, the added area, so $A=5D$ and $D\ge35/8$.
Let $r=15/16$ be the abscissa of the upward wall. Take
$$
 X=(0,t-r),\qquad Y=(r,-r),\qquad Z=(t+r,0).
$$
These lie respectively on the left side, the upward wall and the
horizontal edge after the detour. Indeed $0<t-r<b$, $0<r<ab$ and
$r<t+r<a$. We have $Y-X=(r,-t)$ and $Z-Y=(t,r)$, so the triple
is nondegenerate and $W=(t,t)$.

The left side contributes zero to the primitive, giving $f(X)=A$.
At the upper end of the upward wall the primitive is $D$, since the
detour together with its return chord encloses area $D$ and the chord
lies on the horizontal axis. The last length $r$ of the upward wall
contributes $r^2/2$. Thus $f(Y)=D-r^2/2$ and $f(Z)=D$, whence
$$
 G-H(W)=A-\left(D-r^2/2+t-t^2/2\right).
$$
Since $7/32\le t-t^2/2\le15/32$, the quantity in parentheses lies in
$$
 [D-113/512,\ D+15/512]\subset (A/8,A/2).
$$
It is exactly the gap. The entire diagonal is therefore marked even
though the registered triple at these same missing corners has small gap.

## Four base triangles

Here $A=ab/2$. Put
$$
 q=\frac{a(b-t)}{a^2+ab+b^2},\qquad
 X=((a+b)q,t+a q),\quad Y=(b q,t+(a+b)q),\quad Z=(0,t+b q).
$$
Both $X$ and $Y$ have positive coordinates and satisfy $b x+a y=ab$,
so both belong to the hypotenuse. Also
$0<b q=ab(b-t)/(a^2+ab+b^2)<b-t$, placing $Z$ on the left side.
The differences $Y-X=(-a q,b q)$ and $Z-Y=(-b q,-a q)$ give the
required quarter turn with $q>0$. Hence $W=(a q,t)$.

The horizontal coordinate $x(t)=a q$ decreases affinely. Its endpoint
values verify the band condition in precisely the four unresolved
base cases.

| $(a,b)$ | $x(5/4)$ | $x(7/4)$ |
|---|---:|---:|
| $(5,7)$ | $575/436$ | $525/436$ |
| $(7,5)$ | $735/436$ | $637/436$ |
| $(6,9)$ | $31/19$ | $29/19$ |
| $(7,8)$ | $1323/676$ | $1225/676$ |

For $(8,7)$ and $(9,6)$ the same formula gives $x(5/4)=368/169$
and $9/4$ respectively, both beyond the right edge.

The hypotenuse is traversed from $X$ to $Y$, giving
$f(Y)-f(X)=\det(X,Y)/2=abq/2=Aq$. As $f(Z)=A$ and
$H(W)=t-x(t)t/2$, we obtain
$$
 G-H(W)=A-\left(t+\frac{x(t)(b-t)}2\right).
$$
The subtracted term lies between $(b+t)/2$ and $b$. For these four
pairs $5\le a\le7$, so $A/8=ab/16<b/2$ and $b<A/2=ab/4$.
Again the subtracted term is the gap and exceeds both thresholds.

## Two walls force marks for any anchor at the primary threshold

On either detour write $\ell,r$ for the abscissas of the downward and
upward walls. Use the early formula with $s$ in place of $r$ for each
$s\in\{\ell,r\}$. The domain checks still hold because
$0<\ell<r\le19/16<5/4$, $t+s\le47/16<a$ and $t+s>r$.
Both triples have $W=(t,t)$, $f(X)=A$ and $f(Z)=D$.
On the downward wall $f(Y)=-\ell^2/2$, while on the upward wall
$f(Y)=D-r^2/2$. Therefore
$$
 G_\ell\equiv D+\ell^2/2,\qquad G_r\equiv r^2/2\pmod A.
$$
Their distance modulo $A=5D$ is $D-(r^2-\ell^2)/2$, since this is
positive and smaller than $A/2$. The correction is $7/64$ on early
and $9/64$ on late. For **any** function $H$ of the missing corner,
the triangle inequality on the circle gives
$$
 \max_{s\in\{\ell,r\}} d_A(G_s-H(W))
 \ge \frac{D-9/64}{2}>\frac{A}{16}.
$$
Thus the marked diagonal persists at the primary threshold for any
anchor choice. The wall supplying the larger gap may vary along the
diagonal. This last bound alone does not settle arbitrary anchors at
$A/8$.
