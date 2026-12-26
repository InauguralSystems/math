# A global extension test and an explicit lower bound for its square action

Status: Proof draft

## 1. The selected squares

Let $\Gamma$ be a Jordan curve of trace area zero enclosing area
$A$. Write $m$ for the **least width of its convex hull**, the
minimum length of an orthogonal projection onto a line. Use
the area chart and its smooth approximations of
[L298](chordtime.md), and the corresponding lifetime $B$.
There exists a real number $\lambda$ with
$$
 \boxed{\displaystyle
 \min\left(\frac{A^2}{8m^2},\frac A2\right)
       \ \le\ \lambda\ \le\ \min_{0\le s\le D}(B(s)+s^2/2)
       \ <\ A .}                                                \tag{1}
$$
For every sufficiently late approximation one can select a square
$P,Q,R,S$ in positive **geometric** order such that
$$
               A-\delta(P,Q)-\delta(R,S)\longrightarrow\lambda ,
                                                                    \tag{2}
$$
where $\delta(X,Y)$ integrates $\det(z,dz)/2$ on the forward
boundary arc from $X$ to $Y$. All smooth approximations enclose
the same area. The expression uses real integrals, with both
arcs directed as written. No clock order of the vertices is
prescribed.

In particular a noncollapsing subsequence of these squares would
suffice. Unlike the minimum test of [L305](sidemin.md), the
selection tests a morphism on the whole displacement plane. The
box example of [L306](sideconvex.md) shows why allowing other
lengths matters. The bound in (1) applies to the **directed**
quantity in (2). It gives no corresponding numerical lower bound
on its distance from $A$, or on the square size. We do not
identify this selector with the one in [L209](squarephase.md).

## 2. The extension level

Normalize to $A=\pi$ until the final rescaling. All the operations
use the ordinary positive representatives of L298 with real time,
over $\mathbf k=\mathbb F_2$. Write $J=\mathbf k_{[0,A)}$,
$\psi(u)=|u|^2/2$. For a displacement object $E$ put
$$
        GE=T_{-\psi(u)}E,\qquad (GE)(u,t)=E(u,t+\psi(u)).
$$
This pullback commutes with the half-line projector, constant
translations and their structural maps by base change for
proper-support convolution. For a continuous function $f\ge0$
there is a canonical map $E\to T_{f(u)}E$ for positive $E$,
given by restricting the time half-line to $t\ge f(u)$ before
convolution. These maps compose by addition and commute with
spatial restrictions. This follows from restriction of nested
epigraphs and identifying their convolutions by compact interval
fibers.

Use first a smooth displacement object $E=E_j$ of L298, with
$E|_{u=0}\simeq J$ by [L300 §2](sideintegral.md). Set
$$
 \lambda_j=\inf\left\{c\in[0,A):
   \exists M:E\to T_cGE,\quad M|_{u=0}=\tau_{0,c}(J)\right\},     \tag{3}
$$
with value $A$ for an empty set. The test is upward closed in
$[0,A)$ by postcomposition. For $0\le c<A$ the tested target
group $\operatorname{Hom}^0(J,T_cJ)$ is one-dimensional with
the stated generator by the half-open interval calculation.
All identifications of the central stalk give the same test.


**Continuity.** If $E_j,E_k$ are interleaved at total cost
$\epsilon$, then $|\lambda_j-\lambda_k|\le\epsilon$.
Indeed insert a witness on $E_j$ between the incoming leg from
$E_k$ and the image by $G$ of the outgoing leg to $E_k$, with
the indicated translations. On the central stalk this is the
structural map at $c+\epsilon$ by naturality and the round trip.
If $c+\epsilon\ge A$, the required bound needs no witness.
Interchange $j,k$. By L298 the levels therefore converge to a
number $\lambda$.

**Upper bound.** If $B_j(s)+\psi(se)<c<A$ with $s>0$ and
$|e|=1$, take the canonical variable translation on the closed
disk $|u|\le s$ for $f=c-\psi$. On the boundary it vanishes
by the definition of $B_j(s)$. The open–closed triangle on the
disk lifts this map through the extension by zero of its target
from the open disk. Push forward by the closed inclusion, use
the restriction map from $E$ to its closed-disk restriction
pushed forward, and the natural map from open extension by zero
to the full target. This gives a witness for (3). Hence
$\lambda_j\le B_j(s)+s^2/2$. The uniform convergence of the lifetimes
from L298 and L300 includes $s=D$ since we extend by zero past
each diameter. Take the limit at each $s$ and use [L303](sideinitial.md) for strictness of the right end of
(1).

## 3. A lower bound by restriction to one line

We prove the following estimate on a smooth model. Let $w$ be
the width of its closed domain in the $ie$ direction for a fixed
unit vector $e$. Then for any $0<L<A/(2w)$,
$$
                    \lambda_j\ge\min(L^2/2,A-Lw).               \tag{4}
$$
The proof uses two comparisons with the constant interval and
nilpotence. It does not require a uniform lower bound on the
length of a smooth graph patch.

Restrict to $u=xe$, $-L<x<L$. The normalized momentum along
this line is $z=m_{\rm mid}\cdot ie$, as in L301 (3), with
$m_{\rm mid}$ a physical midpoint. At zero it comes from the
diagonal disk. All these values belong to one interval of width
$w$. Center this interval by pulling back in time by a linear
function of $x$, subtracting its midpoint from the momentum.
This commutes with the translations and changes nothing at
zero. Call the resulting family $H$. Compare it with the constant
family $\underline J$ by contraction $x\mapsto vx$, $0\le v\le1$.
The parameter covectors satisfy $|\sigma_v|\le Lw\tau/2$ by
the same pullback estimate. Use the original family on a slightly
larger line interval for $v$ near the endpoints.

Suppose (3) holds at $c<\min(L^2/2,A-Lw)$. Choose
$a>Lw/2$ so close that $4a<A$ and $2a+c<A$. By D Proposition
3.9 and Definition 3.2(iii) as in [L298](chordtime.md), we have
weak comparison maps, with all shifts equal to $a$,
$$
  \alpha,\delta:\underline J\longrightarrow T_a H,\qquad
  \beta,\gamma:H\longrightarrow T_a\underline J .
$$
In compositions suppress the shifts of the arrows themselves.
Then $\beta\alpha=\tau_{0,2a}(\underline J)$ and
$\delta\gamma=\tau_{0,2a}(H)$. The two forward maps agree after
padding by $a$, as do the two backward maps. These are precisely
the weak identities, with thickening identified with translation
on positive representatives.

Restrict the witness to the line and then pad the target by
$\psi(xe)$, giving $N_c:H\to T_c H$. The sandwich
$\beta N_c\alpha$ is the structural map at $2a+c$ on the
constant family. Indeed it is so at zero, and the degree-zero
group of these constant-family maps is just the line group
since the base interval is contractible.

Take $x$ with $x^2/2>c$, possible by the assumed bound on $c$.
Put $d=x^2/2-c>0$ and $U=H|_x$. At this point the original
witness gives $U\to T_{-d}U$. Follow by the structural map
to $U$ to obtain an endomorphism $N$. Thus $N_c|_x$ is $N$
padded by $c$. Moreover $N$ is nilpotent. By naturality its
$n$th power factors through the map $T_{-nd}U\to U$, which
vanishes for $nd\ge A$ by L298 §2 and translation linearity.

For each $n\ge0$ let $a_n\in\mathbf k$ be the coefficient of
$\beta N^n\alpha:J\to T_{2a}J$ on the generator. The sandwich
above shows $a_1=1$ since the further padding to $2a+c$ is
nonzero. Either comparison can be replaced by its other version
without changing $a_n$, since they agree after padding and
$3a<A$. We now have
$$
                 a_i a_j=a_{i+j}.
$$
Indeed compute the product at shift $4a$ as
$(\beta N^i\delta)(\gamma N^j\alpha)$, using translated maps.
The middle pair is the round trip on $U$, giving
$\beta N^{i+j}\alpha$ padded by $2a$. The generator survives
since $4a<A$. Thus $a_n=1$ for every positive $n$, contradicting
nilpotence. This proves (4).

Let $L$ increase to $A/(2w)$. Take the direction of least
width of the limiting hull for $ie$ and let $j$ tend to
infinity. Widths in that direction converge by uniform
convergence of traversals. This proves the left side of (1).

## 4. Spectrality and the four corners

For large $j$ the level $\lambda_j$ is interior by (1).
Form $V=Rq_*\operatorname{Hom}^{\star}(E,GE)$ where $q$
forgets the displacement. The groups in (3) before restriction
are the degree-zero level groups with support in $[-c,\infty)$
as in L298 §6. At $-\lambda_j$ there must be a positive time
covector of $V$. Otherwise the level maps are isomorphisms
through that level by the Morse argument there. Restriction to
zero intertwines these maps with isomorphisms of the central
degree-zero groups throughout the interval inside $(0,A)$.
Hence existence of a witness cannot change, a contradiction.

Apply the same internal Hom and proper projection estimate as
L298 §6. Both smooth inputs have compact support and every
nonzero covector has strictly positive time entry. At some
displacement $u$ the normalized momenta agree and the output
time minus input time is $-\lambda_j$. Before the shear denote
the input and output covectors of $E$ by $(p_i,t_i)$ and
$(p_o,t_o)$, using time as the second coordinate here. The
shear gives
$$
                p_i=p_o+u,\qquad
                t_i-t_o+\psi(u)=\lambda_j .                     \tag{5}
$$
Indeed $GE$ is pullback under $t\mapsto t+\psi(u)$.
At $u=0$ the only possible times are $0,A$ on the smooth
model, since on the diagonal the simultaneous chart generator
vanishes and the canonical one-form on the displacement movie
pairs to zero with the diagonal velocity. Interior $\lambda_j$
excludes this case.

Thus $u\ne0$ and both covectors come from chords. Write $P,Q$
for the output chord before shear, $Q=P+u$. Since $p=-im_{\rm mid}$
the input chord is $S,R$ with
$$
                    S=P+iu,\qquad R=Q+iu .
$$
These are the four corners of a positive geometric square.
The real action formula L298 (4), with the common constant
canceled, yields
$$
 \begin{split}
 \lambda_j
 &=\delta(S,R)-\delta(P,Q)
   +\tfrac12\big(\det(S,R)-\det(P,Q)\big)+|u|^2/2\\
 &=\delta(S,R)-\delta(P,Q)
   = A-\delta(R,S)-\delta(P,Q).
 \end{split}
$$
The determinant difference is $\det(iu,u)=-|u|^2$. The final
equality uses the two complementary forward arcs between distinct
vertices. This proves (2). Rescaling multiplies all terms of
(1) and (2) by the same area factor.

For comparison, on a circle of radius one every square has
$\lambda_j=\pi/2$ by its forward quarter arcs. On a rectangular
boundary of sides $1,a>1$ any square has two opposite edges on
the long sides. Choosing those as the two tested forward arcs
gives $a-1/2$ for (2), and choosing the short-direction edges
instead gives $1/2$. Indeed the two unit segments on the long
sides contribute a total of $1/2$ to the area primitive, and
the two remaining forward arcs contribute the rest of the area. These are possible geometric readings on the polygon.
No claim that (3) selects both readings is needed.

The remaining obstruction is a sequence with $u\to0$ but
$\delta(P,Q)+\delta(R,S)$ separated from both zero and $A$.
The signed area controls in (1) do not exclude such behavior
without additional regularity.
