# A lower bound for moving the product off its rotation

Status: Proof draft

## 1. The pair of sets

Let $\Gamma$ be a Jordan curve of trace area zero enclosing area
$\pi$. Use the area chart $\phi$ of [L221](balancedlevels.md).
Set
$$
 L=S^1\times S^1,\qquad \Phi=\phi\times\phi,\qquad
 D=\Phi^{-1}R_{\pi/2}\Phi(L)\subset\mathbb C^2.
$$
Write $a=a(\pi/2,\Gamma)>0$ for the number in
[Asano and Ike, Lemma 4.9](https://arxiv.org/pdf/2412.21057v5)
in this chart. We use the same reference, abbreviated AI, as
[L209](squarephase.md).

**Claim.** If a compactly supported Hamiltonian diffeomorphism
$\psi$ satisfies $\psi(L)\cap D=\varnothing$, then
$$
                         \|\psi\|_{\rm Hofer}\ge a.             \tag{1}
$$
Here the Hofer norm is the infimum of integrated oscillations of
compactly supported generating Hamiltonians. In particular, on any
open $U$ admitting a compactly supported Hamiltonian diffeomorphism
$\chi$ with
$$
           \chi(U)\cap L=\varnothing,\qquad
           2\|\chi\|_{\rm Hofer}<a,
$$
**every** Hamiltonian diffeomorphism $\psi$ supported in $U$ has
$\psi(L)\cap D\ne\varnothing$, without a cost bound on $\psi$.
Indeed the commutator
$\psi\chi\psi^{-1}\chi^{-1}$ agrees with $\psi$ on $L$, since
$\chi\psi^{-1}\chi^{-1}$ is supported in $\chi(U)$. Its norm is
at most $2\|\chi\|_{\rm Hofer}$ by conjugation invariance and the
triangle inequality, both immediate by conjugating and concatenating
generators.

If $\Gamma$ is square-free, then
$$
                  L\cap D=\{(z,z):|z|=1\}.
$$
Indeed the two possible orders of output are the two assignments
of the endpoints of the rotated diameter. Every nondiagonal
intersection gives a square. When $U$ contains that entire diagonal,
every intersection in the preceding assertion has to be **inside**
$U$, since elsewhere $\psi(L)$ is unchanged.

## 2. Proof of the cost estimate

We include the persistence argument to clarify why the constant is
the lift length $a$. In AI §4, the class
$x=\tau_{0,0}^{0,\pi/2}(\phi)v$ in degree one at level zero is
nonzero by Lemma 4.8. By the definition preceding Lemma 4.9, it
lifts from level $s$ for every $0<s<a$. Here level $s$ means
$$
  H^1\operatorname{Hom}(F,T_{-s}\mathcal R_{\pi/2}F)
$$
for the limiting quantization $F$, with the corresponding
conjugation identification of AI Lemma 2.7 and §4. Equivalently
these are the cohomology groups with support in $[s,\infty)$ of
$V(F)$ by AI (2.1). In particular the structure map from $s$
to zero is nonzero. Thus the interleaving distance from $V(F)$
to the zero object is at least $a$. Indeed an interleaving with
zero of total shift $s$ makes the natural translation by $s$
zero, hence kills that structure map. This uses the sum-of-shifts
distance convention of AI §2.2.

Approximate $\phi$ uniformly by smooth Hamiltonian diffeomorphisms
$\phi_n$ as in L221. Write $\Phi_n=\phi_n\times\phi_n$. Suppose
$\psi(L)$ and $D$ are disjoint. Then for all large $n$ the two
smooth sets
$$
             \Phi_n\psi(L),\qquad R_{\pi/2}\Phi_n(L)
$$
are disjoint by compactness and uniform convergence on the fixed
compact sets. For $F_n$ quantizing $\Phi_n(L)$ use the pair
$$
               K(\Phi_n\psi\Phi_n^{-1})F_n,\qquad
                         \mathcal R_{\pi/2}F_n .
$$
The conjugated map has compact support even though the product
chart need not. The translated internal Hom on the line for this
pair is zero in the Tamarkin category of a point. In fact its
positive microsupport is empty. The smooth reduced microsupports
are disjoint in spatial coordinates, so no translation gives a
microsupport intersection at a positive covector. The half-line
identification of AI Lemma 2.6, used in L209 §3, gives vanishing
of every corresponding local support group. In one dimension
these suffice since a test function with positive derivative
defines a right half-line locally. The quotient by objects with
no positive microsupport is the defining quotient in AI §2.2.

By [Asano and Ike, Theorem 5.11](https://arxiv.org/pdf/2201.02598v4)
the kernel distance of this conjugation from the identity is at
most $\|\psi\|_{\rm Hofer}$. Convolution and the internal Hom
comparison cost at most that distance when just one argument is
changed. Explicitly an interleaving of the first arguments with
shifts $u,v$ induces by precomposition and translation maps of
the internal Homs with shifts $v,u$. The two composites are the
natural translations by $u+v$. The remaining pushforward and
pullback in $V$ commute with these translations. Thus
$d(V(F_n),0)\le\|\psi\|_{\rm Hofer}$. Since $V(F_n)\to V(F)$ by
AI Proposition 5.1 and L209 §3, this proves (1).

## 3. A band around the diagonal

Use $t_i,u_i$ as in L221 for the two coordinates. Near the diagonal
take the real difference of angles with magnitude below $\pi$ and
write
$$
 w=t_1-t_2,\qquad t=(t_1+t_2)/2\bmod 2\pi,\qquad
 p=u_1+u_2,\qquad d=(u_1-u_2)/2.
$$
These coordinates are independent of the simultaneous lift of the
angles. The symplectic form is $\mathrm dp\wedge\mathrm dt+\mathrm d(d)\wedge\mathrm dw$, where
the second momentum variable is $d$. In this band $L$ has $p=d=0$.

Fix $0<b<\pi$ and take $k>0$ small with $4k<1/2$ and $8kb<a$.
Use
$$
                  U=\{|w|<b,\ |p|<k,\ |d|<k\}.
$$
This fits §1. Indeed the Hamiltonian $-2kw$ translates $d$ by
$2k$ in unit time. Cut it off to a compactly supported Hamiltonian
in the chart, equal to the original on a neighborhood of the
trajectories of the closed box. This is possible since
$|u_i|\le k/2+3k<1/2$ there. Support the cutoff within $|w|<b'$
for some slightly larger $b'<\pi$ with $8kb'<a$. Taking cutoff
values in $[0,1]$ bounds the oscillation by $4kb'$. The image of
$U$ has $d>k$, so misses $L$.

## 4. Connected sets of balanced squares in two coordinates

Suppose $\Gamma$ is square-free. In the closed rectangle
$[-b,b]\times[-k,k]$ let
$$
  B=\{(w,d):\text{ for some }t,\ (t,w,0,d)\in D\}.
$$
Thus $B$ is compact, and $B\cap\{d=0\}=\{(0,0)\}$. Each point
with $d>0$ gives a positive square. The inputs $X,Z$ are on
$\Gamma$ and the two outputs are on the levels $d,-d$ of the area
chart. Their clock difference is $w$. This section strengthens
the constant opposite-profile test of L221.

**Conclusion.** On the side $d>0$ there is a connected subset
of $B$ accumulating at $(0,0)$ and reaching some fixed positive
height. The same holds for $d<0$. The sets can be confined to
any prescribed neighborhood of the origin by shrinking the box.
The connectedness assertion is in the $(w,d)$ plane. There is no
continuous selection of the other variables in this assertion.

We first show that $B$ intersects every simple smooth arc in the
rectangle which agrees with $d=0$ near its two end faces, otherwise
lies in the open rectangle and has zero signed area relative to the
horizontal segment. Here zero signed area means $\int d\,dw=0$
on the arc directed from left to right.

In fact any such arc is the image of the horizontal segment under
a Hamiltonian isotopy supported in the open rectangle. For detail,
first match the two arcs by a smooth diffeomorphism equal to the
identity near the boundary, using tubular coordinates on the
embedded arcs and smooth disk extension on the two complementary
pieces after rounding the outer corners. The integrals of the
area form over corresponding pieces agree by the zero area
condition. To correct area, the pullback area form minus the
original has a compactly supported primitive in the open rectangle
by its vanishing integral. The primitive integrates to zero along
the original segment by Stokes on either half. Its tangential
part there is thus the derivative of a compactly supported
function on the segment. Extend this function with a transverse
cutoff and subtract its differential. The relative Moser argument
of [L213 §2](completiongate.md) now gives an area-preserving
diffeomorphism $g$ matching the arcs, fixed near the boundary.

For a direct isotopy, shrink $g$ by conjugation with homotheties
of ratios $s\in[s_0,1]$ toward a point of the open rectangle off
the segment. These conjugates $g_s$ preserve area and have supports
in a fixed compact subset by convexity. For small $s_0>0$ the
support of $g_{s_0}$ misses the segment. Then $g_s g_{s_0}^{-1}$
is the desired isotopy. It is Hamiltonian since compactly supported
closed one-forms on the open rectangle have compactly supported
primitives.

Use that planar Hamiltonian in the $(w,d)$ variables, multiplied
by a cutoff of $p$ equal to one near zero and supported in
$|p|<k$. It is independent of $t$. On $L$ in the box the motion
keeps $t$ fixed and $p=0$ and realizes the prescribed arc.
The resulting Hamiltonian diffeomorphism is supported in $U$.
Sections 1 and 3 give an intersection with $D$ inside $U$,
proving the arc assertion.

Now restrict to $|w|\le b/3$. There cannot be left-to-right paths
missing $B$ here in arbitrarily thin strips $0<d<\delta$. Otherwise
choose one such path and make it a simple smooth crosscut, transverse
to the end faces, in the open strip except at the faces. This uses
positive clearance, polygonal approximation, loop erasure and
rounding. It can have straight horizontal ends. The absolute
integral of $d\,dw$ on the crosscut is at most $2b\delta/3$,
by closing along the faces and the bottom of the strip. In the
two remaining side strips $b/3\le |w|\le b$, the compact set $B$
has positive separation from $d=0$ if it is present at all. Join
the path horizontally near the ends and taper to zero by smooth
graphs of height at most $\delta$ in those strips. On a fixed
spare subinterval there add a bump with the integral needed to
make the total signed area zero. Its amplitude is $O_b(\delta)$,
so all added pieces miss $B$. This contradicts the arc assertion.

There is therefore a fixed small upper height and for every
sufficiently small positive lower height a compact connected
crossing of $B$ between them, by planar rectangle separation as
in L213 §6. Apply the nested subcontinuum and diagonal limit argument
of [L214 §3](twogates.md) to obtain the connected set off $d=0$.
Its only possible limit on that axis is the origin. Reflection
$(w,d)\mapsto(-w,-d)$ preserves $B$ by exchange of the two factors,
giving the claim for negative heights.

One can replace the chart by any of the charts allowed in L221.
The bound uses a displaceable neighborhood of the angular diagonal
in the **model product**. We have not bounded the side away from
zero on approaching the axis or shown that the resulting set of
balanced squares is impossible.
