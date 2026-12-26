# Two strictly obtuse base angles on a contact arc

Status: Proof draft

## 1. What one end must see

Assume no inscribed square has all corners good in the sense of
[L175](fourgood.md). Take a proper positive arc $I=\gamma([a,b])$
with interior disk contacts $A=\gamma(a),B=\gamma(b)$ and
$\mu(I)\ne0$ as in [L178](contactlift.md). The disks can differ.

For **each** $k>0$ there are points in strict traversal order $V,S,Q,R$
on the closed arc, with $V=A$ or $R=B$. Writing $w=R-V$, they satisfy
$$
 S=V-ktw-i(1+t)w,\qquad Q=R+ktw-i(1+t)w,\qquad t>0.             \tag{1}
$$
Both base angles exceed $\pi/2$, both legs exceed the base in length,
and the opposite side is parallel to the base and strictly longer.
All corners are good.

Look from $A$ along the arc, or from $B$ along the reversed arc with the
plane reflected. In at least one reading there are points $E,P,T$ in
that order, starting at the endpoint $E$, with
$$
 \det(P-E,T-E)>0,\qquad (P-E)\cdot(T-E)<0,\qquad
                    |P-E|>|T-E|.                               \tag{2}
$$
Use $(A,S,R)$ or the reflected $(B,Q,V)$. The determinant is
$(1+t)|w|^2$ and the dot product is $-kt|w|^2$. This works through a
change of endpoint in [L186](endfan.md), including hits based on $AB$.

For (2) alone, perturb the rectangle system on a compact isolating
neighborhood in [L185 §3](basecut.md), taking $k$ sufficiently small.
Its nonzero degree persists. Proving (1) for every finite $k$ requires
more care with the cuts.

## 2. A more general family

Allow independent tilts and leg lengths
$$
 S=V-\lambda(c+id)w,\qquad Q=R+\nu(e-if)w,
 \qquad c^2+d^2=e^2+f^2=1.                                    \tag{3}
$$
Here $c,e\ge0$, $d,f\ge m>0$, $\lambda,\nu\ge1$. The coefficients
vary continuously with $t\ge0$ and a homotopy parameter in $[0,1]$.
Start the homotopy at rectangles $\lambda=\nu=1+t$, $c=e=0$.
Keep the square at $t=0$ throughout, and require
$\lambda+\nu\to\infty$ uniformly as $t\to\infty$.
For (1) take $k$ from zero to any finite $K$ and normalize the leg
vectors. Then $m=1/\sqrt{1+K^2}$ works.

In coordinates $V=0,R=1$, the positive turns at $S,Q$ have determinants
$\lambda[c\nu f+d(1+\nu e)]$ and $\nu[f(1+\lambda c)+e\lambda d]$.
At the base ends they are $\lambda d,\nu f$. Thus all shapes are
strictly convex and positive. Goodness gives the order by
[L180 §1](rhombfan.md).

## 3. Keeping the endpoint cuts

Use the two sequences of cuts of L185 §2 refined as in L186 §2.
Consider a first cut $Y=\gamma(\alpha)$ just after $A$ and a putative
hit $V=A,S=Y$. Then $L=|R-A|\le l=|Y-A|$. In the accumulation case
choose $Y$ so close at its fixed accessible radius $r$ that the span
from $A$ to $R$ has diameter below $r$. This uses inverse continuity
and the last clock bound $b<a+1$. L180 §3 at $Y$ would put $Y$ strictly
inside the diameter disk of $AR$, impossible since $l\ge L$.

In the adjacent gap case take the direct coordinates of L186 §2.
Here $A=0$, $Y=(l,0)$ and a disk of radius $r$ centered at
$O=(l/2,H)$ is interior, with $H=\sqrt{r^2-l^2/4}$ and $l/r\to0$.
We have $R=L(-c,d)$, so
$$
 |R-O|^2-r^2=L(L+lc-2Hd)\le 2L(l-Hm)<0
$$
for all sufficiently late cuts, again impossible.

Reflection and reversal exchange the two legs, excluding
$R=B,Q=\gamma(\beta)$ at the last cut. For the opposite faces, if $V=A$
and $Q\to B$ in the arc then $R\to B$ by order, contradicting
$|Q-R|\ge|R-A|$. Likewise $R=B$ excludes $S\to A$. These exclusions
are uniform throughout this homotopy.

## 4. The degree

Choose cuts late enough for §3 and the rectangle formula of L185.
On the oriented path of base clocks
$$
 (a,a+h)\longrightarrow(a,b)\longrightarrow(b-h,b)
$$
retain all-good hits with both middle clocks strictly between
$\alpha$ and $\beta$. Choose $h$ as in L185 §3 smaller than both end
margins. Neither path end can then contribute. The base has positive
minimum length on this compact path. The bound
$(\lambda+\nu)|w|\le 2\operatorname{diam} I$ at hits gives a uniform
upper truncation in $t$. The bottom $t=0$ is excluded by hypothesis.
No selected zero can escape through a cut by §3, and the angle labels
are locally constant at nondegenerate hits.

Thus the degree of the signed distances of $S,Q$ in increasing path
coordinate and $t$ is constant. At the start it is $-\mu(I)$ by
L185 (3), with its parameter replaced by $2t$. It is nonzero throughout.
A single compact connected set of selected hits projects onto the
whole homotopy interval by the clopen partition argument of L180 §4.
This proves (1).

## 5. Scope

If neither end admits (2), the arc has value zero under square exclusion.
For example this applies when viewed from each end the whole arc lies
in a closed right angle, even with repeated perpendicular returns.
Compare the finite cover argument of [L75](sectors.md).

By [L183](capchain.md) a counterexample would have one noncontact point
for which (2) succeeds on every sufficiently small accessible gap around
it. To conclude existence it suffices to exclude (2) at both ends of
such a gap at arbitrarily small radii for each noncontact point. This
last condition has not been proved in general.

The cuts in §3 depend on $m$. Even at large $k$, a hit could have $t$
so small that $kt$ stays small. No limit at $k=\infty$, continuous
choice of hits, or passage through a square follows from the argument.

[Exact polygonal test for (2)](../STRICTPAIR.md)

[Four-corner checks at prescribed ratios](../ENDFAN.md)
