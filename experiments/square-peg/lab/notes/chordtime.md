# A real-time object for chords and its nonzero circle restrictions

Status: Proof draft

For a given side length, the test below forces two chords on
**each late smooth chart approximation**, with a common record and
a gap in their real actions bounded below independently of the
approximation index. Section 6 describes the resulting obstruction
to losing a prescribed side in the limit. The argument uses no
assumption on the area or topology of the record set.

## Statement and normalization

Let $\Gamma$ be a null Jordan curve of enclosed area $\pi$ and diameter $D$. Use $\mathbf k=\mathbb F_2$. Choose a compactly supported area-preserving plane homeomorphism $\phi$ taking the unit circle onto $\Gamma$, and smooth Hamiltonian diffeomorphisms $\phi_j$ converging uniformly to $\phi$ with supports in one compact set. The chart and approximation input is the one in [AI, p. 28](https://arxiv.org/pdf/2412.21057v5), following Schoenflies and Oxtoby–Ulam. In particular the smooth approximants here are $\Gamma_j=\phi_j(S^1)$. Inverse maps converge uniformly too, by uniform continuity of $\phi^{-1}$.

For any fixed $0<s<D$ there are objects $W_j,W$ in the ordinary Tamarkin category of the angular circle, with translation variable in $\mathbb R$, such that

* $W_j$ has a positive representative of compact support in circle and time, $d(W_j,W)\to0$, and $W\ne0$.
* Write $e=(\cos\theta,\sin\theta)$, $u=R-V=se$, $m=(R+V)/2$, $h=m\cdot e$. The reduced microsupport of $W_j$ is contained in $\{(\theta,-s h):V,R\in\Gamma_j,\ R-V=se\}$. The same inclusion holds for $W$ and $\Gamma$. The nonzero microsupport of each representative is entirely in $\tau>0$ with uniformly bounded normalized momenta.
* With $T_c$ translating the sheaf by $+c$ and $\tau_{0,c}$ the structural map, define
  $$
             b(B)=\inf\{c\ge0:\tau_{0,c}(B)=0\}.
  $$
  Then $0<b(W)=\lim_j b(W_j)\le\pi$.

* On every sufficiently late approximation two distinct chords of length exactly $s$ have identical records and differ in real action by $b(W_j)$ in absolute value. The real action is defined in (4) below.

No uniform bound on the time supports of all $W_j$ is asserted. There is no passage to a translation circle.

## 1. Category facts used below

Here [D](https://arxiv.org/pdf/2201.02598v4) is Asano–Ike, [AI](https://arxiv.org/pdf/2412.21057v5) is their rectangle paper, and [GKS](https://arxiv.org/pdf/1005.1517v4) is Guillermou–Kashiwara–Schapira. References refer to these versions.

Use the full subcategory of positive representatives $B=P_l B$ in the ordinary derived category on $X\times\mathbb R$, where $P_l B=\mathbf k_{[0,\infty)}\star B$ uses addition with proper supports in the time variable only. Here and below an identification with $P_l$ uses its map to the identity. This is D §3.2, Definition 3.5 and the surrounding discussion. In particular $SS(B)\subset\{\tau\ge0\}$. We use interleavings by two maps
$$
       A\longrightarrow T_a B,\qquad B\longrightarrow T_b A
$$
with the two translated composites equal to the structural maps for $a+b$, where $a,b\ge0$. The distance is the infimum of $a+b$. A symmetric convention for distance changes only constants in convergence. The kernel product $\bullet$ is D (2.17). It is associative and takes the translation maps to translation maps, by the projection formula and composition of direct images with proper supports. In particular it preserves interleavings in either variable, as in D (3.11), (3.15)–(3.16), (3.27). The structure maps can be computed by the maps of closed halflines in the proper-support convolution. In (3.15) D also uses ordinary direct image. For a positive representative the natural map from proper-support to ordinary convolution with the halfline is an isomorphism by comparison to the point kernel, using $P_l B=B$ and D (3.14). A spatial inverse image or spatial extension by zero commutes with $P_l$ and the translations by base change for $!$ and the projection formula.

Two elementary separation facts will avoid needing any general assertion that a pseudometric is a metric.

**(i) Distance zero from zero.** For a positive representative, every stalk satisfies
$$
 \varinjlim_{d\downarrow0} H^k(B_{x,t+d})\ \simeq\ H^k(B_{x,t})
 \tag{1}
$$
using the translation maps from higher to lower time. Indeed for
$d_n>0$ decreasing strictly to zero the telescope of the closed
half-line sheaves $\mathbf k_{[-d_n,\infty)}$ with their restriction
maps is $\mathbf k_{[0,\infty)}$ by the stalk calculation (D §2.4).
Convolve with $B$ using proper supports. This commutes with
telescopes, and the projector identity gives (1) on stalks. In
particular any finite list of classes lifts from a common slightly
higher time. If $b(B)=0$, all positive translation maps vanish by
composition, so (1) forces $B=0$. By the two-map definition
$b(B)=d(B,0)$.

**(ii) Distance zero from the identity kernel.** On $X\times X\times\mathbb R$, put $I=\mathbf k_{\Delta_X\times[0,\infty)}$. If $d(B,I)=0$ then $B\simeq I$. For an interleaving with sum $d$ the map from $B_{x,t+d}$ to $B_{x,t}$ factors through an intermediate stalk of $I$, with $x$ now a point of $X^2$. By (1) and interleavings of arbitrarily small sum the stalk cohomology of $B$ has dimension at most one, in degree zero, and vanishes off $\Delta_X\times[0,\infty)$. To see the bound, lift any finite list to one slightly higher time, then factor its map through an interleaving of still smaller sum. On $t>0$ along the diagonal the other composite is the identity on a copy of $\mathbf k$ for sufficiently small shifts. More precisely for maps $I\to T_aB$ and $B\to T_b I$, the composite
$$
 I_{x,t+a}\longrightarrow B_{x,t}\longrightarrow I_{x,t-b}
$$
is the identity there if $t>b$. Thus locally on $t>0$ the second map is an isomorphism onto the constant sheaf on the diagonal, extended by zero. That rank-one local system is trivial over $\mathbb F_2$. Finally, with $j$ the open inclusion $t>0$, the map $B\to Rj_*j^{-1}B$ is an isomorphism at $t=0$ since the local cohomology with support $t\le0$ vanishes there by $-dt\notin SS(B)$. It is also an isomorphism elsewhere. The same applies to $I$. This proves (ii).

## 2. The round object

Use symplectic coordinates $(\bar V,R)$ with complex conjugation on the first physical plane. The linear map
$$
 A:(\bar V,R)\mapsto (u,p),\qquad
 u=R-V,\quad p=-i(R+V)/2
$$
is symplectic. Indeed $p\cdot du=-\det(m,du)$ and $d\det(m,du)=dR_x\wedge dR_y-dV_x\wedge dV_y$. This gives $\sum du_j\wedge dp_j$ equal to the physical product form with the first sign reversed.

Define
$$
 g(r)=\int_0^{\min(r,2)}\sqrt{1-v^2/4}\,dv,\qquad
 a(u)=g(|u|),\quad b(u)=\pi-a(u),\qquad
 E_0=\mathbf k_{\{a(u)\le t<b(u)\}} .
$$
Since $g(2)=\pi/2$, its support is compact. Use the triangle
$$
 E_0\longrightarrow\mathbf k_{\{t\ge a(u)\}}
        \longrightarrow\mathbf k_{\{t\ge b(u)\}}\xrightarrow{+1}.
$$
Both epigraphs are positive by direct proper-support convolution with the halfline, whose fibers are empty or compact intervals. Thus $E_0$ is positive. Its degree-zero endomorphism ring is $\mathbf k$, since extension by zero of the constant sheaf on a locally closed subset is fully faithful and the strip is connected. In particular $E_0$ is indecomposable. Its structural map for $\pi$ vanishes. The actual stalk loci of $E_0$ and $T_\pi E_0$ are disjoint, and these are sheaves in degree zero, so any degree-zero morphism is zero.

For an epigraph of a 1-Lipschitz function the nonzero microsupport satisfies $\tau>0$, $|\xi|\le\tau$. One check uses a vector $(v,w)$ with $w>|v|$, strictly inward at the boundary. A test covector negative on that vector is excluded. In coordinates along the vector the epigraph is locally the region above a continuous graph, and the strict lower sublevel of a test function with that derivative is locally the region strictly above a second graph. In shrinking boxes at a boundary test point their intersection and the epigraph alone are contractible, by contracting along the vector to a common horizontal slice above both graphs. The local cohomology in the microsupport test vanishes. Taking the polar gives the stated bound. At a $C^1$ graph the same argument with every strictly inward direction gives just the positive conormal ray, which must occur since the epigraph sheaf is not locally constant at the boundary.

For $0<|u|=r<2$, the two graphs are separate and both momenta occur.
$$
             p=\pm\sqrt{1-r^2/4}\ u/r .
$$
These are exactly the unit circle pairs in the coordinates $A$. At $r=2$ both functions are $C^1$ with zero derivative, and the momentum zero occurs by closure. At $u=0$ we only need the upper inclusion $|p|\le1$, corresponding to the diagonal disk. Thus the reduced support $L_0$ is compact and
$$
 A^{-1}L_0\subset
 \{(\bar V,R):|V|=|R|=1\}\cup\{(\bar V,V):|V|\le1\},
 \tag{2}
$$
with every off-diagonal unit pair present. Here reduced support denotes the projection of $SS\cap\{\tau=1\}$ forgetting time. For $E_0$ this projection is compact.

## 3. Smooth changes of coordinates and the limit kernels

We detail the cutoffs and the passage to a uniform limit because an upper bound on limiting support alone would be insufficient.

For a compactly supported smooth Hamiltonian diffeomorphism of a cotangent bundle use the ordinary projected GKS kernel. The facts about the smooth action that we use are as follows.

* Its action is invertible, with the inverse obtained from the inverse isotopy. It preserves compact support of the input in space and real time. On nonzero microsupport in $\tau>0$ it applies the given symplectomorphism to normalized spatial coordinates and preserves $\tau$. If the input has no nonzero covectors with $\tau=0$, neither does the output.
* The same assertions hold for application in just one spatial factor with the other factor a spectator.

Indeed D (3.20)–(3.27), Theorem 3.12 and Definition 3.13 identify the action on positive representatives with the unprojected homogeneous kernel on space and time, with graph (3.21)–(3.22). GKS Proposition 3.2(i),(ii) and Theorem 3.7 give the properness and inverse calculation. For clarity, the homogeneous lift here is invariant under simultaneous time translations. Even without compact support in that coordinate the proof of GKS Proposition 3.2(i) applies. Off the closed projection of the graph swept from parameter zero to the current parameter, the kernel is locally constant back to its zero initial value. Over a compact parameter interval the swept projection has uniformly bounded spatial displacement and real time displacement by D (3.22), so its two projections to space and time are proper. The inverse also follows from D (3.23). Apply D Proposition 2.6 to composition. The transversality condition follows from invertibility of the homogeneous graph, which never pairs a zero covector with a nonzero one. The inverse gives the opposite inclusion. This argument also applies to input without a compact time bound by properness of the kernel over the output. A spectator is implemented by exterior product of the homogeneous kernel with the spatial diagonal sheaf on the spectator. The graph is then the corresponding graph times the identity, allowing the zero covector in either factor. In particular a nonzero output cannot arise from a zero input, and the same properness argument works. In the ordinary projected formulation this is the exterior product with the spectator's unit using time addition, by D (3.27). This avoids any claim that the Hamiltonian on the two-factor product has compact support.

Write $C$ for complex conjugation and $P_j=(C\phi_j C)\times\phi_j$, $P=(C\phi C)\times\phi$. Choose a physical ball containing $A^{-1}L_0$ and all its $P_j$ and $P$ images in its interior. There is a single compactly supported Hamiltonian diffeomorphism $\widehat A$ agreeing with $A$ on this ball. Take a smooth path in the linear symplectic group from the identity to $A$, and cut off its quadratic generating Hamiltonian outside a neighborhood of the compact sweep of the ball. We use the fixed quantization and its actual inverse. Write
$$
 \Psi_j=\widehat A P_j\widehat A^{-1},\qquad
 \Psi=\widehat A P\widehat A^{-1}.
$$
Let $S_j$ denote the composite kernel of these smooth operations, $R_j$ its inverse. On $L_0$ their spatial forward map is $A P_j A^{-1}$. The smooth objects $E_j=S_j\bullet E_0$ have compact support, nonzero covectors only at $\tau>0$, and reduced support $\Psi_j L_0$.

The only uniform-continuity input required is the **one-plane kernel estimate in AI §2.3, p. 8**, in the ordinary category. For smooth Hamiltonian diffeomorphisms supported in a fixed compact set their kernel distance tends to zero with their uniform distance. AI uses the identification with the spectral distance and its $C^0$ estimate there. Apply this separately to $\phi_j,C\phi_j C$ and the inverses, which all have fixed compact support bounds. Taking the spectator product, conjugating by the two fixed kernels, and composing preserve the Cauchy property by interleaving functoriality. In particular this step assumes no Hofer convergence of the charts.

Take limits $S,R$ of $S_j,R_j$ by D Theorem 4.3 and Corollary 4.5. Use the explicit construction there, a homotopy colimit on a subsequence after time shifts tending to zero. If necessary one common subsequence can be used by making the successive distances of both sequences summable. Continuity of composition and $R_j\bullet S_j\simeq S_j\bullet R_j\simeq I$ show that $R\bullet S$ and $S\bullet R$ are at distance zero from the identity. By §1(ii) they are isomorphic to it. Thus the limit action is an equivalence.

## 4. Recovering the spatial support

Put $E=S\bullet E_0$. Then $d(E_j,E)\to0$ and $E$ is indecomposable. In this paragraph write $L(B)$ for the **closure** of the reduced support in the spatial cotangent bundle. We claim
$$
                         L(E)=\Psi L_0 .                    \tag{3}
$$
Using closure prevents a loss of information from time escaping to infinity.

Indeed $E$ is the homotopy colimit of the same shifted subsequence of $E_j$ since the kernel product preserves direct sums and cones, by its $!$ formula. D Lemma 2.9 bounds its microsupport by the intersection of the closed tail unions. The $\Psi_j L_0$ lie in a common compact set and converge to $\Psi L_0$. Thus $L(E)\subset\Psi L_0$ and the entire nonzero microsupport has $\tau>0$ and $|\xi|\le C_0\tau$ for a fixed $C_0$. In particular no unaccounted pure spatial conormals appear.

Conversely $E_0\simeq R\bullet E$ is the homotopy colimit of the corresponding time shifts of $R_j\bullet E$. Each has reduced support contained in $\Psi_j^{-1}L(E)$ by the proper homogeneous-kernel calculation in §3. These sets have a common compact bound since $L(E)$ is compact and the inverse maps converge uniformly on compacta. D Lemma 2.9 now gives $L_0\subset\Psi^{-1}L(E)$, proving (3). The argument uses no graph claim for a possibly nonproper limiting kernel.

By (2)–(3), off $u=0$ the closed reduced support of $E$ consists of precisely the transformed pairs of distinct points of $\Gamma$. The diagonal disk stays over zero. In particular the restrictions to the spatial opens $|u|<s$ and $|u|>s$ are both nonzero. For the former use a sufficiently short nonzero chord, for the latter a diameter. Being in the closure in an open set ensures actual nonzero microsupport there.

## 5. Restriction and lifetime

Let $i_s(\theta,t)=(se,t)$, and set $W=i_s^{-1}E$, $W_j=i_s^{-1}E_j$. These are positive representatives and converge in distance by §1. The embedding is noncharacteristic by the bound on $|\xi|/\tau$. D Proposition 2.3(ii) gives the claimed upper inclusion since the angular momentum is
$$
                      p\cdot si e=-s m\cdot e=-s h.
$$
The same estimate excludes any nonzero covector of time component zero and is uniform in $j$.

If $W$ vanished in the positive category it would vanish as an actual sheaf by full faithfulness. Apply the open-closed localization triangle to the circle times the time line. It would identify $E$ with the sum of extensions by zero of its restrictions to the two complementary opens. These summands are positive by §1 and both nonzero by §4, contradicting indecomposability. Thus $W\ne0$.

Finally $b(W)>0$ by §1(i). All operations used to produce $W_j$ respect the structural maps, so $b(W_j)\le\pi$ by §2. Since $b(B)=d(B,0)$ the triangle inequality gives $|b(W_j)-b(W)|\le d(W_j,W)$ once finiteness is known, which also follows from that inequality. This proves the statement.

## 6. The two real actions on the smooth approximations

Write $\gamma_j(a)=\phi_j(e^{ia})$ with positive period $2\pi$.
Use the primitive and chord action of [L296 §3](chordoverlap.md),
now in these clocks.
$$
 df_j=\tfrac12\det(\gamma_j,d\gamma_j),\qquad
 \Lambda_j(a,b)=f_j(b)-f_j(a)
              +\tfrac12\det(\gamma_j(a),\gamma_j(b)),
                  \qquad a<b<a+2\pi.                              \tag{4}
$$
The forward convention makes the action single valued. All the
positive covectors of $E_j$ over nonzero displacements have time
$\Lambda_j(a,b)$ up to **one common additive constant** for this
approximation.

Indeed for the unit circle the two times on the open chord
cylinder are exactly (4). For $\alpha=b-a$ one gets
$(\alpha+\sin\alpha)/2$, equal to $g(2\sin(\alpha/2))$ up to
$\alpha=\pi$ and to $\pi-g(2\sin(\alpha/2))$ thereafter. At the
joining point use closure and the two epigraph bounds. The lifted
smooth action transports the time by an increment with differential
$\lambda-\Psi_j^*\lambda$, where $\lambda=p\cdot du$, by D (3.22)
and the following identity there. This also holds for the spectator
operations because the passive term cancels. In physical coordinates
$d\Lambda_j=\det(m,du)=-\lambda$ on the transported pairs. The two
new time functions therefore agree up to one constant on the
connected cylinder. No diagonal point is carried to a nonzero
displacement. Restriction to $|u|=s$ preserves the times and
projects the normalized momenta to $-sh$ as in §5.

Here is the endpoint argument in the ordinary category. For a
compactly supported positive representative $B$ on the angular
circle with nonzero covectors only in $\tau>0$, set
$$
             V_B=Rq_*\operatorname{Hom}^{\star}(B,B)
$$
where $q$ forgets the angle. Adjunction (D Definition 2.7) and the
left projector give
$$
 R\operatorname{Hom}(B,T_cB)
   \simeq R\operatorname{Hom}(\mathbf k_{[-c,\infty)},V_B)
   \simeq R\Gamma_{[-c,\infty)}(\mathbb R;V_B).
$$
Indeed convolving the first half-line factor with $B$ gives
$T_{-c}B$. Increasing $c$ uses restriction of the half-line
sheaves before applying the contravariant Hom, hence the usual
structure map on the left and enlargement of supports on the right.

At a positive covector of $V_B$ over $r$ there must be two positive
covectors of $B$ with the same angle and normalized momentum and
with time difference $r$. To check this, use D (2.11) with time
coordinates $(r,t)$, first input at $t$ and second at $r+t$.
In the internal Hom estimate the two covectors before subtraction
are of the forms
$$
                    (\xi,0,\tau),\qquad (\xi',\tau',\tau').
$$
They can coincide only at zero, so D Proposition 2.4(ii) applies.
Projection forgetting angle and $t$ is proper on their common
support by compactness of the two copies of $B$. Proposition
2.3(i) forces $\xi=\xi'$ and $\tau=\tau'>0$. This proves the claim.

If $0<b(B)<\infty$, the positive direction must occur at $-b(B)$.
Otherwise a small interval about that time misses positive
microsupport. The Morse lemma D Proposition 2.2 on open left rays
and passage to fibers from global sections show that the above
groups have isomorphic structure maps across the interval.
The image of the identity is nonzero just before the lifetime
and zero just after it, a contradiction.

Apply this to $B=W_j$ for all large $j$. The two times differ
by $b(W_j)>0$. By the preceding lift calculation the same ordered
chord cannot supply both times. Hence the two chords give a genuine
rectangle with one side $s$, and
$$
          |\Lambda_j(a,b)-\Lambda_j(a',b')|=b(W_j)
                                      \longrightarrow b(W)>0 .   \tag{5}
$$
The equality is real, including when the limiting gap is $\pi$.

## 7. Where a collapse can occur

Define the extended nonnegative oscillation
$$
  \omega(a)=\lim_{\delta\downarrow0}\limsup_j
              \operatorname{osc}_{[a-\delta,a+\delta]} f_j
$$
in a lifted clock. If the original curve has no rectangle of side
$s$, some ordered chord of length $s$ with clocks $(a,b)$ satisfies
$$
                         \omega(a)+\omega(b)\ge b(W).              \tag{6}
$$
Here $b(W)$ denotes the lifetime, unrelated to the second clock.
Indeed pass to convergent subsequences of both ordered pairs in
(5). Since the records agree, the two limiting chords must agree.
Lift both pairs near the same forward lift of the limit, possible
since $s>0$. The determinant difference tends to zero. The two
primitive differences are bounded in the limit by the indicated
oscillations, proving (6). In particular, continuity of the
primitives uniformly at both ends of every length-$s$ chord
suffices for an actual rectangle at that length.

The conclusion concerns these chart approximations. Neither
bounded oscillation at every point nor separation of the two
limiting chords follows just from nullity of the trace.
