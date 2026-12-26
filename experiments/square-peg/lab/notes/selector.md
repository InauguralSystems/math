# A local spectral selector with one reference for all small perturbations

Status: Proof draft

[The earlier phase argument](squarephase.md) finds values close to a given positive phase in each approximation. Here we track one real action value across all sufficiently small perturbations. It may be realized by different spatial components at different parameters. [An exact crossing on a polygon](../ACTIONCROSS.md) illustrates why even equality of lifted actions alone does not resolve this ambiguity.

## 1. Statement and conventions

Use the field $\mathbf k=\mathbb F_2$. The references below are

* AI, Asano and Ike, [The Rectifiable Rectangular Peg Problem, arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5).
* D, Asano and Ike, [Completeness of derived interleaving distances and sheaf quantization of non-smooth objects, arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4).

Let $N=\mathbb R^2$ be the spatial base, so $T^*N$ is the two-plane product. Let $F=F_\Gamma$ be AI's twisted product quantization for a null-trace Jordan curve of enclosed area $\pi$. As in AI p. 28, use a compactly supported area-preserving chart taking the unit circle onto the curve. Put $\Theta=\pi/2$, let $\mathcal R$ be the quantized clockwise rotation about the diagonal through $\Theta$, and write $a=a(\Theta,\Gamma)$ for the number of AI p. 21. In the notation of L209 this is $\pi\sigma$. The same construction works at any fixed $0<\Theta<\pi$, with $a$ then as in AI Lemma 4.9.

Write $I=\mathbf k_{\Delta_N\times[0,\infty)}$ for the **ordinary** Tamarkin identity kernel. Write $K$ for an ordinary kernel acting on twisted objects as in AI §2.2, p. 7, and $E$ for an object of the same twisted category as $F$. Distances on objects and kernels are their respective interleaving distances with nonnegative costs in each direction. Unsubscripted Hom denotes the derived Hom complex, and a morphism means a degree-zero cohomology class. All comparisons below are equalities of morphisms in the homotopy category.

**Claim.** There is a $p>0$ and a simultaneous real-valued function $c(E,K)$ for
$$
                    d(E,F)+d(K,I)<p
$$
such that
$$
 \begin{split}
 c(F,I)&=a,\\
 |c(E,K)-c(E',K')|&\le d(E,E')+d(K,K').
 \end{split}                                                       \tag{1}
$$
For the spectral assertion suppose $E$ and $K\mathcal R E$ have compact reduced microsupports. Then
$$
   \operatorname{SS}^{\bullet}(E)\cap
   T_{-c(E,K)}\operatorname{SS}^{\bullet}(K\mathcal R E)
                         \ne\varnothing .                         \tag{2}
$$
Here $\operatorname{SS}^{\bullet}$ retains the translation coordinate modulo $\pi$ and normalizes its covector to one. In particular these compactness conditions hold for the smooth product quantizations and the compact Hamiltonian kernels of interest. A common translation of $E$ in both Hom arguments gives the same persistence module. For smooth approximations use representatives $E_n$ translated as in AI Proposition 5.1, so $d(E_n,F)\to0$. If translations were already allowed when computing a distance, choose the representative by absorbing one more translation to make the two costs equal. On every fixed smaller kernel ball the selectors $c(E_n,\cdot)$ converge uniformly to $c(F,\cdot)$.

For compactly supported smooth Hamiltonians $H,H'$ with $\|H\|_{\rm osc},\|H'\|_{\rm osc}<p-d(E,F)$, put $K_H=K(\varphi_H^1)$ and likewise for $H'$. In addition to the Hofer Lipschitz bound of (1), the comparison gives
$$
 \int_0^1\min(H'_t-H_t)\,dt
 \ \le\ c(E,K_{H'})-c(E,K_H)
 \le\int_0^1\max(H'_t-H_t)\,dt.                                \tag{3}
$$
The same $c$ works throughout. There is no need for a smooth family in the indexing parameter, a uniform bound on derivatives, or a common compact support for these individual Hamiltonians.

## 2. Half-line modules

Use
$$
 \begin{split}
 V_{E,K}&=\ell^!q_*\operatorname{Hom}^{\star}(E,K\mathcal R E),\\
 \mathcal Q_{E,K}(s)&=\operatorname{Hom}(E,T_{-s}K\mathcal R E)
          \simeq R\Gamma_{[s,\infty)}(\mathbb R;V_{E,K}),\\
 Q_{E,K}(s)&=H^1\mathcal Q_{E,K}(s).
 \end{split}                                                      \tag{4}
$$
Here $q$ projects to the translation circle and $\ell$ covers it by the line. AI (2.1) gives the identification, with $-s$ in the Hom argument. Write $\mathcal Q,Q,V$ without subscripts for the reference $(F,I)$. For $s'\ge s$ the structure map goes from $s'$ to $s$. A comparison with nonnegative translation cost $d$ sends level $s$ to level $s-d$. Increasing its cost by a structure map will be called padding.

Two facts about (4) are useful.

1. In the absence of positive microsupport over $[l,h)$ the map $\mathcal Q_{E,K}(h)\to\mathcal Q_{E,K}(l)$ is an equivalence. Indeed apply D, Proposition 2.2, to the identity function on the translation line, which is proper on the support, and take the fibers of restriction from the whole line to the two open left rays.
2. For compact reduced microsupports, the local test group at $s$ in the positive direction is
$$
 \begin{split}
 (R\Gamma_{[s,\infty)}V_{E,K})_s
 &\simeq\operatorname{cofib}\Big(
       \mathop{\rm colim}_{\epsilon\downarrow0}\mathcal Q_{E,K}(s+\epsilon)
              \longrightarrow\mathcal Q_{E,K}(s)\Big)\\
 &\simeq R\Gamma(\{\tau>0\};\mu\operatorname{hom}
                         (E,T_{-s}K\mathcal R E)).
 \end{split}                                                      \tag{5}
$$
This is AI Lemma 2.6 and its proof, applied after translation. The first equality also follows by taking the colimit of the local cohomology triangles for the supports $[s+\epsilon,\infty)\subset[s,\infty)$. The support of microlocal Hom is contained in the intersection of the microsupports, AI p. 5. Thus the test vanishes at every $s$ with no intersection as in (2) at $s$. If such intersections are absent on an open interval, positive microsupport is absent throughout the interval. A smooth test function on the line with positive derivative defines just this local half-line, by D, Definition 2.1. Further, the intersection condition is closed in $s$ since normalized microsupports lie over compact reduced sets with a compact translation circle. This proves that a positive microsupport point entails an actual intersection at that level. We do not assert that its individual test (5) has to be nonzero at the same level.

AI Lemma 4.8 and the definition just before Lemma 4.9 give a nonzero $u\in Q(0)$, the continuation of the degree-one generator in the notation of AI §4, satisfying
$$
       a=\sup\{s\ge0:u\in\operatorname{im}(Q(s)\to Q(0))\}.
                                                                    \tag{6}
$$
The identification from the conjugated circle model is AI Lemma 2.7 and p. 15. By AI Lemma 4.9 and (4.7), $0<a<\pi$ and at the quarter turn $a\le\pi/2$. Nothing here uses the separation hypothesis in AI Theorem 4.1.

## 3. Interleavings and coherence after a fixed enlargement

We use the two-map interleaving identities of AI p. 6, also D (3.15)–(3.16) and the two identities following them, pp. 11–12. An interleaving of $X,Y$ consists of maps $X\to T_rY$ and $Y\to T_tX$ with $r,t\ge0$ and composites the structure maps at $r+t$. Its cost is $r+t$. Interleavings compose, with costs in each direction added. This follows by translating the arrows, then using naturality of the structure maps. The structure maps arise by convolution with maps of closed half-lines. Kernel action, application of $\mathcal R$ and composition of morphisms respect these maps, by AI §2.2. In particular this holds for an ordinary kernel acting on a twisted object. No nonzero endomorphism calculation for twisted **kernels** will be required.

For interleavings
$$
 \alpha:E\to T_rE',\quad \beta:E'\to T_tE,\qquad
 \gamma:K\to T_\lambda K',\quad \delta:K'\to T_\nu K
$$
there is a forward comparison on (4) of cost $r+t+\lambda$. Explicitly, for a class $w:E\to T_{-s}K\mathcal R E$ of any cohomological degree, compose
$$
 E'\xrightarrow{\beta}T_tE
   \xrightarrow{T_tw}T_{t-s}K\mathcal R E
   \xrightarrow{\,\gamma,\,\alpha\,}
           T_{t-s+\lambda+r}K'\mathcal R E'.                      \tag{7}
$$
The reverse comparison costs $r+t+\nu$. The composites are the structure maps of the total cost $2(r+t)+\lambda+\nu$. Indeed the structure maps on the source and target of $w$ act by the same translation, by naturality. Formula (7) works degree by degree, commutes with all level maps, and composes by composing the legs in each slot, reversing the order on the source slot.

The two reference objects $A=I,F$ satisfy the following identity for $0\le z<\pi$.
$$
             H^0\operatorname{Hom}(A,T_z A)
                         =\mathbf k\cdot\tau_{0,z}(A)
                         \simeq \mathbf k .                       \tag{8}
$$
For $I$ this holds for all $z\ge0$ by D (5.3)–(5.4), p. 18, with connected spatial base $N$. For $F$ use AI Lemma 2.7 and the chart action exactly as on AI p. 15, with the rotation set to the identity, to reduce to the circle product $F_0$. Its normalized lift has one translation coordinate at each spatial point by AI Proposition 3.1. Thus the two lifts of $F_0$ and $T_{-s}F_0$ are disjoint for $-\pi<s<0$. Applying (5) to this pair without the rotation, and then fact 1 for $[-z,0)$, shows
$\operatorname{End}(F_0)\to\operatorname{Hom}(F_0,T_zF_0)$ is an equivalence. The endpoint $0$ is excluded in that Morse test. Now use $\operatorname{End}(F_0)\simeq H^*(S^1;\mathbf k)$, AI Proposition 3.1. Equivalently one can do this computation on the simple circle lift before transporting by the chart. The rough lift itself need not be a graph in the translation coordinate.

Here is the elementary coherence observation. Let $4p<\pi$, and suppose $X$ is connected to one of these $A$ by a chosen interleaving of cost $<p$, with arrows $i:A\to T_d X$ and $j:X\to T_e A$. Any path of interleaving legs $X\to T_l A$ of **total interleaving cost** below $3p$ agrees with $j$ after padding both arrows to cost $4p$. In fact its composite with $i$ is an interleaving leg from $A$ to $A$ of total interleaving cost below $4p$. It is nonzero because composing with the reverse leg gives a nonzero structure map by (8). Consequently it equals $\tau_{0,d+l}(A)$ by (8) and the field $\mathbb F_2$. Precompose this equality by $j$ with translations understood. The result says that the given arrow padded by $d+e$ equals $j$ padded by $d+l$. Their common cost $d+e+l$ is below $4p$. Pad further. The dual proof, postcomposing first with $j$, gives the same assertion for paths $A\to X$. This argument uses only equalities of individual Hom classes. It makes no choice of a family of higher homotopies.

Take one interleaving to the reference in each slot for every $(E,K)$ in the ball, with the **sum** of the two costs below $p$. At the reference choose identities. Use the two $E$ legs and the $K\to I$ leg in (7), padding each to $4p$. This gives a map to $Q$ of cost
$$
                         b=12p.                                 \tag{9}
$$
Let $l$ be any fixed target level and denote the composition with the level map to $Q(l)$ by
$$
        P_{E,K}(s):Q_{E,K}(s)\longrightarrow Q(l),
                              \qquad s\ge l+b.
$$
Given two pairs in the ball, use any interleavings between them with sum of costs below $2p$. Call the forward map of (7) $M$ and its cost $d'=r+t+\lambda$. Whenever $s-d'\ge l+b$ one has
$$
               P_{E',K'}(s-d') M = P_{E,K}(s).                 \tag{10}
$$
Indeed in each slot, the detour followed by the unpadded reference maps has total interleaving cost below $3p$. Apply the observation to each slot. The composite on the left uses padding to $4p$ on the last three legs, hence has at least the required padding on each composite leg. This is the direct map with the extra cost $d'$ distributed among its slots. Naturality moves that cost into the final level map, proving (10). The same argument applies to the reverse direction. In particular different choices of the comparisons to the fixed reference give the same padded maps.

## 4. The selector

Fix $0<p<a/100$. Choose $l=0$ in (10), keep $b=12p$, and use the single class $u\in Q(0)$ of (6). Define
$$
         c(E,K)=\sup\{s\ge b:u\in\operatorname{im}P_{E,K}(s)\}.    \tag{11}
$$
At the reference the padded map is just the structure map to level zero, so (6) gives $c(F,I)=a$. Transport reference witnesses with levels approaching $a$ to $(E,K)$ by (7). Their new levels are above $b$ since $a-p>b$, and their images still equal $u$ by (10). Thus the set in (11) is nonempty and $c(E,K)\ge a-p$. Conversely every witness at a level above $b+p$ transports back to a reference witness at a loss below $p$. Hence $c(E,K)\le a+p$. We use the gap between $a$ and zero to pay for the padding, so we need no finiteness or persistence-length information about the image of $u$ at levels below zero.

For two pairs in the ball, use (10) in both directions with the interleavings of (7), on witnesses approaching the suprema. The new levels stay above $b$ since $a-p>b+2p$. Consequently
$$
     -(r+t+\lambda)
     \ \le\ c(E',K')-c(E,K)
     \le r+t+\nu .                                                \tag{12}
$$
Taking interleavings with costs arbitrarily close to the two distances proves (1). Every morphism used for comparisons between two different pairs may be chosen anew. Equation (10) allows one fixed definition (11) for the entire ball.

If positive microsupport were absent on a neighborhood of $c(E,K)$, the level maps would be equivalences there by §2, and compatibility with $P_{E,K}$ would give a witness strictly above the supremum. Hence there is positive microsupport at that value. Under the compactness conditions (2) follows by §2.

For Hamiltonian kernels, D, Proposition 5.9, identifies the kernel by the time-one map, and Theorem 5.11 bounds its interleaving distance by the Hofer distance. For the signed bounds use the stronger two-map statement of D, Theorem 5.1. Apply it to the relative Hamiltonian $\overline H\#H'$, whose value at $z$ is $(H'_t-H_t)(\varphi_H^t z)$ by D (3.19). Act on the left by $K_H$, using D (3.23) and the kernel composition underlying (5.8). This gives a forward map $K_H\to T_\lambda K_{H'}$ with $\lambda=E^-(H'-H)+\epsilon$, and a reverse map with $\nu=E^+(H'-H)+\epsilon$, in the notation of D (5.1). Their summed cost is below $2p$ for sufficiently small $\epsilon>0$. Use (12) with $E'=E$ and let $\epsilon\downarrow0$. This proves (3), including monotonicity under pointwise increase. The estimates are for the same choice (11) as the ordinary Hofer bounds.

## 5. Sign check for the clockwise convention

Use $z=x+i\xi$, $\alpha=\xi\,dx$, $\omega=d\alpha$ and $\iota_{X_H}\omega=-dH$ as in AI p. 24 and D §2.1. The condition that the normalized lift at $\tau=1$ be Legendrian is $dt+\alpha=0$ on it. By D (3.20)–(3.22), its translation increment along a Hamiltonian trajectory is $\int(H-\alpha(X_H))\,ds$. A positive locally constant Hamiltonian translates the lift in the positive direction, as also used in the proof of AI Lemma 4.7.

Let $\lambda_{\rm sym}=(x\,d\xi-\xi\,dx)/2$. Then $\alpha=-\lambda_{\rm sym}+d(x\xi/2)$. Replacing $t$ by $t+x\xi/2$ on each plane gives the gauge with primitive $-\lambda_{\rm sym}$. This means adding the sum of the endpoint corrections to the common translation coordinate. In this gauge a smooth product has lift value $f(X)+f(Z)$ plus a constant, for $df=\lambda_{\rm sym}$ along the curve. Clockwise rotation of the relative vector has Hamiltonian $J=|v|^2$, $v=(X-Z)/2$. The symmetric canonical form on the relative plane is $-J\,d\arg v$, so the rotation adds zero in this gauge. For an additional radial Hamiltonian $h(J)$ on the region swept out by the relevant trajectories, the angle added clockwise is $h'(J)$ and the lift increment is $h(J)-Jh'(J)$. Thus at a spatial intersection, with the additional map applied to the rotated pair, (2) reads
$$
 c(E,K)\equiv -B+h(J)-Jh'(J)\pmod\pi,\qquad
 B=f(W)+f(Y)-f(X)-f(Z).                                        \tag{13}
$$
Indeed the lift of the *second* Hom argument is translated by $-c$, and has to equal the lift of the first. As a check, $h(J)=\Theta(r-J)_+$ smoothed over a shrinking band about $J=r$ gives the correction $(\Theta-\beta)r+o(1)$ there, with $\beta=\Theta+h'(J)$. On genuine smooth rectangle branches $dB=-J\,d\beta$ in the clockwise convention, consistent with the sign of (3).

**Source convention caveat.** The displayed parametrization in AI (3.1) as printed in v5 appears to have a sign discrepancy. For $(x,\xi)=(\cos s,\sin s)$ the derivative of $s/2-\sin(2s)/4$ is $+\sin^2s$, whereas $\xi\,dx/ds=-\sin^2s$. Thus with the stated $\tau=1$ convention the translation primitive has the positive derivative. In §§2–4 the circle formula is used only for single-valuedness over the spatial torus and for the cited categorical properties, never to infer a signed action. For the signed formula (13) use the normalized contact equation and D (3.22) throughout. Likewise the product rotation fixes the translation coordinate in the symmetric gauge. In the original $\xi\,dx$ gauge it has the exact endpoint corrections. No assertion of the rectangle theorem for a rough lift is needed here.
