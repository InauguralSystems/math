# Splitting a compact-time object by disjoint reduced supports

Status: Proof draft

This supplement to [L299](chordcomponent.md) gives a finite splitting
and a compactness argument for translation lifetimes. It only uses
objects of compact time support in the splitting step.

## 1. Statement and sources

Use the ordinary real time variable. Let $N$ be a compact smooth
manifold without boundary, e.g. $S^1$, and take a sheaf of complexes
$W$ on $N\times\mathbb R_t$ in the positive representative of the
ordinary Tamarkin category. Thus
$$
          \mathbf k_{N\times[0,\infty)}\star W\simeq W
$$
by the projector map. Assume that $W$ has compact time support, and
for disjoint compact subsets $A_1,A_2\subset T^*N$,
$$
 (q,t;\xi,\tau)\in\operatorname{SS}(W),\quad \tau>0
                  \quad\Longrightarrow\quad
       (q;\xi/\tau)\in A_1\cup A_2 .                                  \tag{1}
$$
Then there is an actual sheaf isomorphism
$$
                         W\simeq W_1\oplus W_2                           \tag{2}
$$
where $W_i$ are positive representatives, supported inside
$\operatorname{supp}W$, with the right side of (1) reduced to $A_i$.
The proof allows spatial covectors at $\tau=0$. The result iterates
for any finite disjoint compact family. The decomposition is unique
up to the unique isomorphism compatible with the direct-sum maps.

### Sources

* D denotes [Asano–Ike, arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4).
  The convolution projector, positivity and translation maps are in
  §3.2, Definition 3.5 and (3.14)–(3.16), pp. 11–12. Use the
  **unprojected** homogeneous GKS kernel $\widetilde K^H$ of Theorem
  3.12, with (3.20)–(3.22), p. 13. The composition estimate is
  Proposition 2.6 on p. 7, and the Morse estimate is Proposition 2.2.
* For characteristic restrictions use [Kuo, *Wrapped sheaves*,
  arXiv:2102.06791v3](https://arxiv.org/pdf/2102.06791v3),
  Definition 2.38 and Proposition 2.39(2)–(3), pp. 15–16,
  following KS Corollaries 6.4.4 and 6.4.5. In affine coordinates a
  restriction can only have limits of tangential components of nearby
  covectors. Normal components can go to infinity. The tensor estimate
  permits limits of sums at nearby points. We spell out the rectangle
  argument from [the rectangle argument](rectglue.md) so that the sheaf-level maps can be
  distinguished from their stalk tests.

## 2. A family with pure time directions

Choose $c<C$ with the time support of $W$ compactly inside $(c,C)$.
Take an autonomous smooth compactly supported $H:T^*N\to\mathbb R$
equal to one on a neighborhood of $A_1$ and zero on a neighborhood
of $A_2$. Use its flow for $r\in(-R,R)$, where
$R>\max(C-c,1)$. In particular both positive and negative flow times
are allowed. The time length can depend on this one object.

Form the ordinary GKS movie
$$
       V=\widetilde K^H\circ_{N\times\mathbb R}W
           \qquad\text{on }N\times\mathbb R_t\times(-R,R)_r .
$$
Here the composition uses one input variable $(q_0,t_0)$, and the
output includes $r$. Projection is proper on the common support
because the input is in $\operatorname{supp}W$, a compact set.
In the graph of D (3.21), a nonzero input cotangent vector has a
nonzero output cotangent vector in $(q,t)$, by the homogeneous
diffeomorphism. Thus the no-cancellation hypothesis of D Proposition
2.6 holds. Restriction at $r=0$ gives $W$ by proper base change and
the diagonal normalization of the kernel. This uses the actual
sheaf movie.

There are no negative time covectors of $W$ by D §3.2. Write
$\sigma$ for the movie covector of $r$. For $\tau>0$ the reduced
Hamiltonian flow fixes $(q;\xi/\tau)$ in (1). For input over $A_i$
put $a_1=1$, $a_2=0$. The full graph formulas give
$$
                t=t_0+a_i r,\qquad
                \sigma=-a_i\tau,
                \qquad (q,\xi,\tau)=(q_0,\xi_0,\tau_0).               \tag{3}
$$
Indeed the contact increment is the integral of
$H-\alpha(X_H)=a_i$, and the parameter covector is $-\tau H$.
At $\tau=0$ the flow is the identity and $\sigma=0$ by the same
formulas. The zero section adds no nonzero directions.

Pull back by $x=t-r,\ y=t$, i.e. evaluate $V$ at
$(q,t,r)=(q,y,y-x)$, to obtain $Z$ near the closed square
$[c,C]^2$. The time covector is $(-\sigma,\tau+\sigma)$.
The diagonal restriction $Z(q,t,t)$ is $W(q,t)$. Every nonzero
covector of $Z$ has one of the following forms, listing
$(\xi,\xi_x,\xi_y)$.
$$
 \begin{array}{lll}
   (\xi,\tau,0),&\tau>0,\ (q;\xi/\tau)\in A_1,
                 & x=t_0,\\
   (\xi,0,\tau),&\tau>0,\ (q;\xi/\tau)\in A_2,
                 & y=t_0,\\
   (\xi,0,0),&\xi\ne0,&y=t_0 .
 \end{array}                                                          \tag{4}
$$
Here in every row $t_0$ belongs to the original time support.
In particular near $y=c$ the second and third rows are absent.
Near $x=c$ the first row is absent.

## 3. The rectangle isomorphism with spatial variables retained

On $B=N\times(c,C)_t$ define a proper projection and a map
$$
 \begin{split}
  p &: B\times[0,1]^2\longrightarrow B,\\
  k(q,t,u,v)&=(q,c+(t-c)u,c+(t-c)v).
 \end{split}
$$
Set $J=Rp_*k^{-1}Z$. Evaluation at the four constant sections of
$p$ gives honest morphisms of sheaves on $B$ to the four corner
pullbacks. We claim the resulting diagram contains two isomorphisms
$$
 W|_B\ \xleftarrow{\ \mathrm{ev}_{11}\ }\ J  \xrightarrow{(\mathrm{ev}_{10},\mathrm{ev}_{01})}    Z(q,t,c)\ \oplus\ Z(q,c,t).                                      \tag{5}
$$
The notation on the right means inverse images to $B$ along the
indicated embeddings. In particular the spatial coordinate $q$ and
the diagonal variable $t$ are retained throughout the diagram.

It suffices to test the morphisms on stalks. By proper base change
the stalk of $J$ is the complex of sections over the closed unit
square of the inverse image for fixed $(q,t)$. Call this sheaf on
a neighborhood of the square $F$. By (4) and the characteristic
restriction bound above,
$$
       \operatorname{SS}(F)\subset
        \{(\lambda,0):\lambda\ge0\}
                   \cup\{(0,\lambda):\lambda\ge0\}                    \tag{6}
$$
in cotangent directions. Indeed fixing $q$ projects away the
spatial component and the two remaining entries are both multiplied
by $t-c>0$. Limits preserve the closed union of pure rays.

For a sheaf $A$ on a neighborhood of $[0,1]$ with nonnegative
covectors, evaluation $R\Gamma([0,1];A)\to A_1$ is an equivalence.
Its fiber is the global sections of $A\otimes\mathbf k_{[0,1)}$.
The latter sheaf has nonnegative covectors by the characteristic
tensor estimate, has compact support, and admits the negative
coordinate as a Morse function with no microsupport hit. Thus these
sections vanish by D Proposition 2.2. Applying this argument twice
by proper base change proves evaluation at the upper right corner
of the closed square is an equivalence.

Restriction of square sections to the union of the two lower edges
is also an equivalence. Its fiber consists of global sections of
$F\otimes\mathbf k_{(0,1]^2}$. The interval factors here have
nonpositive covectors. By (6) and the tensor estimate all resulting
covectors belong to $\{\xi_u\le0\}\cup\{\xi_v\le0\}$, a closed set.
The differential of $u+v$ avoids them, so the same compact-support
Morse argument applies. Closed Mayer–Vietoris on the edges now
gives the homotopy pullback of the two outer edge stalks over the
lower left stalk. This last stalk is $W(q,c)=0$ since the lower
left corner lies on the diagonal. Hence restriction to the two
outer corners is an equivalence. This proves both isomorphisms
of (5), without a choice of maps varying from stalk to stalk.

## 4. Microsupport of the summands

By (4), restriction along $(q,t)\mapsto(q,t,c)$ is
noncharacteristic. A conormal there would require a nonzero
$\xi_y$ and the second row is absent at $y=c$. Similarly
restriction along $(q,t)\mapsto(q,c,t)$ is noncharacteristic since
the first row is absent at $x=c$. D Proposition 2.3(ii) therefore
gives exactly the desired **upper** bounds on the positive reduced
microsupports of the two edge objects in (5). The possible third
row cannot yield a positive time covector on either edge.

Let $j:B\hookrightarrow N\times\mathbb R$ be the open inclusion
and extend both edge objects by $j_!$. By (5) their direct sum is
$j_!(W|_B)\simeq W$. Each edge object vanishes in the open collars
of $c$ and $C$ where the diagonal vanishes, since it is a summand
there. Extension thus introduces no boundary microsupport. The
summands are supported in $\operatorname{supp}W$. They lie in the
positive representative since the latter is the left orthogonal
of the nonpositive subcategory in D Definition 3.5 and is closed
under retracts. This proves (2).

The construction for fixed $H,c,C$ is natural in $W$. It also proves
orthogonality. For compact-time positive objects supported in the
two respective reduced pieces, apply (5) to any morphism between
them, using a common window. Each object's summand on the opposite
piece has no positive microsupport, since its microsupport is
contained in the original object's as well as satisfying its own
piece bound. Such a positive representative is zero, by the left
orthogonal description. Naturality shows the morphism is zero.
The same holds with either object shifted in degree or translated
by any finite amount by enlarging the common window. This proves
uniqueness in (2) and independence of the auxiliary choices.

## 5. One limiting component carries a positive lifetime

For a positive representative put
$$
      l(U)=\inf\{b\ge0:\tau_{0,b}(U)=0\}\in[0,\infty].
$$
For a nonzero positive representative this is positive by
[L298 §1](chordtime.md), including without a compact support
assumption.

If comparison maps between $U,V$ of costs $a,b\ge0$ have a round
trip on $U$ equal to $\tau_{0,a+b}(U)$, then
$l(U)\le l(V)+a+b$. Insert a translation map of $V$ between the
legs and use naturality. Consequently convergence in interleaving
distance to a nonzero positive representative gives an eventual
common lower bound $l(W_n)\ge\epsilon>0$. On a finite direct sum
the lifetime is the maximum by naturality for inclusions and
projections.

Suppose now that the compact-time $W_n$ have this common lower
bound, and their positive reduced supports are eventually in
every neighborhood of a fixed compact set $M\subset T^*N$.
The latter assumption requires no escape to fiber infinity.
It follows, for example, from a common compact bound and an
upper limit inclusion.

Enumerate the clopen subsets of $M$ and at stage $j$ take the finite
partition generated by the first $j$. There are at most countably
many clopen sets since each is a finite union of members of a
countable base. For each stage choose disjoint compact neighborhoods
of the partition atoms, each lying at distance $<1/j$ from its
atom. Choose strictly increasing $n_j$ so the reduced support of
$W_{n_j}$ lies in their union. Split by (2) and choose a summand
$G_j$ of lifetime at least $\epsilon$.

Take a point in the selected atom and pass to a subsequence on
which these points converge to $v\in M$. Every fixed clopen
neighborhood of $v$ eventually contains the entire selected atom,
by the partition construction. Components and quasi-components
agree on compact Hausdorff spaces. By compactness, every relatively
open neighborhood of the component of $v$ contains a clopen
neighborhood of $v$, using a finite intersection to exclude the
compact complement. Thus the reduced supports of $G_j$ are eventually
in every neighborhood of that single component. No compatible
splitting of a limiting object is needed.
