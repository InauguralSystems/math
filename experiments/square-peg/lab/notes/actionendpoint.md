# The left derivative of the Asano–Ike action at the half turn

Status: Proof draft

## 1. Result and conventions

Let $\Gamma$ be a Jordan curve of planar trace measure zero enclosing area $\pi$. Let $D=\operatorname{diam}\Gamma$ and $M=D^2/4$. Write $a(\theta)$ for the action defined immediately before Lemma 4.9 of Asano and Ike, in their units and with clockwise relative rotation. Then
$$
              a(\pi-\delta)=\pi-M\delta+o(\delta)
                        \qquad(\delta\downarrow0).               \tag{1}
$$
More precisely, on a sufficiently short left neighborhood of $\pi$ the action agrees with the half-turn selector in [L274 §§2, 5](oneside.md), evaluated on the negative rotation perturbation there. The endpoint in (1) means the continuous extension by $\pi$. The definition via a class at level zero in the open angle interval is not used at the endpoint. In fact $H^1\operatorname{Hom}(F,R_\pi F)=0$.

We give a direct proof and specify the categorical inputs. Write

* AI for Asano and Ike, [The Rectifiable Rectangular Peg Problem, arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5).
* DAI for Asano and Ike, [Completeness of derived interleaving distances and sheaf quantization of non-smooth objects, arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4).

Use AI's twisted category over $\mathbb F_2$, with $T_\pi=[2]$. The level of a Hom is the **negative** of the translation on its second slot. A structure map lowers the level. Write $R_\theta$ for the rotation functor, $F_0$ for the standard circle product and $F$ for the product on $\Gamma$ given by the action of an area chart $\Phi=\phi\times\phi$ taking the circle product to $\Gamma^2$. Such a compactly supported Hamiltonian homeomorphism $\phi$ of the plane exists by AI p. 28 under the nullity hypothesis. Write
$$
 Q_\theta(s)=H^1\operatorname{Hom}(F,T_{-s}R_\theta F),\qquad
 u_\theta\in Q_\theta(0)
$$
for the level groups and, for $0<\theta<\pi$, the continued degree-one generator of AI §4. We transport the class from the conjugated circle model by AI Lemma 2.7 and p. 15. Thus $a(\theta)$ is the supremum of $s\ge0$ from which $u_\theta$ lifts, meaning that $u_\theta$ is in the image at level zero. AI Lemmas 4.8 and 4.9 give $u_\theta\ne0$ and $0<a(\theta)<\pi$. Continuation in the angle takes $u_\theta$ to $u_{\theta'}$ for $\theta\le\theta'<\pi$ and commutes with lowering levels, by AI pp. 15–18. Hence $a$ is nondecreasing. We will only need the lower bound $a(\theta)\ge a(\pi/2)>0$ for $\pi/2\le\theta<\pi$.

## 2. Level groups and interleavings

We recall explicitly the inputs for the calculation.

1. $R_\pi F\simeq F[1]$ by AI Lemma 3.10 and p. 15, since exchange commutes with applying the same chart in both factors. The chart is a translation-linear equivalence, and $H^*\operatorname{End}(F_0)\simeq H^*(S^1;\mathbb F_2)$ by AI Proposition 3.1. The same statements apply to translated smooth products from area charts.
2. For a smooth product and a smooth Hamiltonian image of it, the level maps from $h$ to $l<h$ are isomorphisms in every degree if the normalized positive lifts have no matching level in $[l,h)$. This is the gap criterion of [L234 §2](selector.md). In detail, AI (2.1) realizes levels as sections with support in the closed right rays of a sheaf on the line. The positive local cohomology test is the microlocal Hom of the shifted pair by AI Lemma 2.6 and its proof. This vanishes off the lift intersections. In a neighborhood with no intersections this excludes positive covectors, since a function with positive derivative tests the same local right ray. The matching set is closed by compactness modulo the period. Apply DAI Proposition 2.2 to the open left rays and take the fibers of restriction from the whole line. In particular the **upper** endpoint need not be free of matches.
3. For the half turn, reduce both slots to the circle by AI Lemma 2.7. The circle has a single lift modulo $\pi$ at each point of its spatial torus. Hence, writing $Q_*=Q_\pi$, one has
$$
 \dim Q_*(s)=1\quad (0<s\le\pi),\qquad Q_*(s)=0\quad(s>\pi).      \tag{2}
$$
All maps inside $(0,\pi]$ are isomorphisms. Indeed at $s=j\pi$ the group is $H^{2-2j}\operatorname{End}(F_0)$, and matches are possible only at multiples of $\pi$. This also proves (2) with any smooth product in place of $F$. No regularity of the translation coordinate over the rough trace is assumed. We use only the single-valuedness of AI (3.1) modulo the period. For the sign caveat concerning the displayed circle primitive see L234 §5. Signed increments below use the contact equation of DAI (3.22).
4. Interleavings are the two-leg interleavings of AI p. 6. Passing to level groups with the first slot fixed gives maps in both directions with the same respective costs, lowering the level by those costs. Their composites are the lowering maps by the sum. More generally an interleaving of the first slots is used contravariantly and adds its cost to the sum. This follows from translation naturality, as in L234 (7). For smooth compactly supported Hamiltonians $H,H'$ the kernel comparison from $K_H$ to $K_{H'}$ may be taken with forward and reverse costs
$$
  \int_0^1\max(H_t-H'_t)\,dt+\epsilon,\qquad
  \int_0^1\max(H'_t-H_t)\,dt+\epsilon                             \tag{3}
$$
for any $\epsilon>0$. Apply DAI Theorem 5.1 to the relative Hamiltonian $(H'_t-H_t)\circ\varphi_H^t$, then act by $K_H$ as in DAI (3.19), (3.23), (5.8). The signs use their (5.1). In particular a pointwise increase allows arbitrarily small forward cost. The ordinary kernels act on twisted objects by AI §2.2.

## 3. An elementary rank test at the half turn

Put $b=\pi/4$, $h=3\pi/4$ and fix $0<r<\min(\pi/100,a(\pi/2)/10)$. For any level system $Q$ interleaved with $Q_*$ at total cost below $r$ use
$$
       c(Q)=\sup\{s\ge h: Q(s)\longrightarrow Q(b)
                                      \text{ is nonzero}\}.        \tag{4}
$$
Let $\alpha:Q(s)\to Q_*(s-\lambda)$ and $\nu:Q_*(s)\to Q(s-\mu)$ be interleaving legs with $\lambda+\mu<r$. Then
$$
                       \pi-\mu\le c(Q)\le\pi+\lambda .             \tag{5}
$$
Indeed carry the generator at $\pi$ back by $\nu$, then forward by $\alpha$. Its image at $\pi-\mu-\lambda$ is nonzero and survives further lowering to $b-\lambda$. The upper bound follows because if $s>\pi+\lambda$, the forward map is zero and the composite already kills the entire group by level $s-\lambda-\mu>b$.

For each $s\ge h$ an element has nonzero image at $b$ precisely when its forward image under $\alpha$ is nonzero. A zero forward image dies by the composite. A nonzero forward image survives down to $b-\lambda$ by (2). This equivalence also holds with any $b'\in[b-r,b+r]$ in place of $b$. It identifies (4) with the half-turn selector of L274 §2 for $Q(s)=H^1\operatorname{Hom}(F,T_{-s}K R_\pi F)$ when the kernel has cost below $r$. In that definition one pads the forward map to the reference and lowers to $b$, which gives the same nonvanishing test since the bottom reference group has rank one. The levels below $h$ allowed there do not change the supremum by (5).

If two such $Q,Q'$ are themselves interleaved at small total cost below $r$ and the forward cost is $\rho$, then $c(Q')\ge c(Q)-\rho$. To see this take witnesses arbitrarily near $c(Q)$ and transport them forward. If a transported class died by level $b$, transporting back would show that the original class dies by $b$ minus the reverse cost. That contradicts the preceding test at $b'$. The high starting levels remain above $h$ by (5). This proves continuity under small interleavings and monotonicity under (3) within this neighborhood. For a smooth pair the threshold is a matching level by the gap criterion of §2, since an isomorphism across a neighborhood would make (4) unchanged there.

## 4. Identifying the actual Asano–Ike class

Let $J=|X-Z|^2/4$ and choose a nonnegative smooth compact cutoff $\chi\le1$, a function of $|X|^2+|Z|^2$, equal to one on a sufficiently large ball about the origin. Rotation preserves this ball. Use the kernel of $H=-\delta\chi J$ after $R_\pi$. Its action on $R_\pi F$ gives $R_{\pi-\delta}F$ by AI §3.2, Remark 3.9 and kernel composition. Equivalently cut off the entire rotation path by the same invariant large cutoff and use the group law for the resulting autonomous flow. The ball contains the swept spatial supports with room, including those for the smooth approximations below. By (3) the corresponding level module $Q_\theta$ with $\theta=\pi-\delta$ is interleaved with $Q_*$ at cost below $r$ for all sufficiently small $\delta>0$.

We prove
$$
                            a(\theta)=c(Q_\theta).                \tag{6}
$$
Set $s_0=a(\pi/2)/2$ and choose a true lift $x\in Q_\theta(s_0)$ of $u_\theta$. It exists by monotonicity and $s_0<a(\theta)$. Its image under $\alpha$ is nonzero since the reverse composite lowers by less than $s_0$, and $x$ still has nonzero image at zero.

Take any witness $w\in Q_\theta(s)$ in (4), with $s$ close to $c(Q_\theta)$. Its forward image is nonzero and therefore survives in $Q_*(s_0-\lambda)$. In this one-dimensional group it agrees with the forward image of $x$. Applying $\nu$ gives equality in $Q_\theta(s_0-\lambda-\mu)$ after the appropriate lowerings. This is still a positive level. Lower to zero to obtain $u_\theta$ from $w$. Thus $a(\theta)\ge c(Q_\theta)$. In particular $a(\theta)>h$. Conversely any true lift arbitrarily near $a(\theta)$ has nonzero image at $b$ since its image at zero is nonzero. This proves the opposite inequality.

Only the interleaving identities enter this comparison. In particular no identification of a kernel leg with the actual angular continuation morphism is required. The continued class was used to obtain the single lower witness $x$.

## 5. The slope calculation

For completeness here is a proof of the half-turn estimate of L274 §5 using (4). For a product $E$ and a compact smooth Hamiltonian $H$ put
$$
     c_E(H)=c\big(s\mapsto H^1\operatorname{Hom}(E,T_{-s}K_H R_\pi E)\big).
$$
Choose smooth area charts $\phi_n$ tending with inverses to $\phi$ as in AI p. 28, and let $\Phi_n=\phi_n\times\phi_n$, $E_n$ the corresponding products. Then $E_n\to F$ in interleaving distance, allowing translations. This is AI §2.3 and Proposition 5.1, as detailed in [L236 §3](realdiam.md). The two plane actions act separately, with costs adding, so the product chart itself need not have compact support in four dimensions. A common translation cancels from the two slots. For fixed small $H$, comparison in both slots gives $c_{E_n}(H)\to c_F(H)$ by §3. We work with costs well below $r$, first taking $\delta$ small and then $n$ large.

### The upper bound on the loss

Fix $\eta>0$. On all late smooth products, $J<M+\eta$ on every input. Replace $J$ in $H=-\delta\chi J$ by a smooth function of $J$ equal to $J$ up to $M+\eta$, valued in $[0,M+2\eta]$ on $J\ge0$. Interpolate linearly between these Hamiltonians. The trajectories from the rotated smooth product and their contact increments are identical throughout the interpolation, since $J$ is conserved and the large cutoff is one there. Thus the entire smooth matching spectrum is fixed.

For clarity this spectrum is null. Locally parametrize the two spatial Lagrangians by $z_1,z_2$ with real lift primitives $f_1,f_2$ of the symmetric form $\lambda_{\rm sym}$, the sum of $(x\,dy-y\,dx)/2$ in the two planes, as in L234 §5. The function
$$
 f_2-f_1-(\lambda_{\rm sym})_{z_1}(z_2-z_1)
$$
has zero differential at every coincidence. Its value there gives the level up to period shifts. Sard's theorem and countably many charts and shifts suffice, as in [L247 §2](graded.md). A continuous matching threshold therefore stays fixed. By (3), (5) for the capped Hamiltonian, then passage to the limit,
$$
                     \pi-c_F(-\delta\chi J)\le (M+2\eta)\delta.    \tag{7}
$$

### A negative bump forces a loss

Fix $0<\eta<M$. Choose a diameter pair in $\Gamma^2$. On the circle product use a small smooth closed disk about its model preimage. Take a nonnegative smooth base bump of height one, zero off the disk and flat at its boundary, with nonvanishing radial derivative in disk coordinates between the center and boundary. Extend it to a smooth $0\le V\le1$ independent of the radial momenta near the torus and cut off farther away. Take the disk and extension support so small that for every late $n$ the support of $V_n=V\circ\Phi_n^{-1}$ lies where $\chi=1$, $J>M-\eta$. This uses only uniform convergence of the charts on a compact set.

For all sufficiently small $t>0$, uniformly over late $n$, we claim
$$
                          c_{E_n}(-tV_n)=\pi-t.                   \tag{8}
$$
In polar area coordinates on the model the motion of the torus is a shear of the two radial momenta by the differential of the base bump times $-t$, up to the choice of sign for the momentum coordinates. For small $t$ this stays in the region of independence of the momenta. Hence the only spatial matches are stationary, where the bump is zero or one. Conjugation does not change stationarity. The translation increments are the Hamiltonian values at these points by DAI (3.20)–(3.22). Write $K=K_{-tV_n}$. Since $R_\pi E_n\simeq E_n[1]$, the only possible matching levels modulo $\pi$ are $0,-t$. By (3), (5) and spectrality the alternatives are $\pi$ and $\pi-t$.

Here is a short way of excluding $\pi$ in this smooth case. If it were the threshold, the gap on $(\pi-t,\pi)$ gives a witness at $\pi$ itself by the upper-endpoint convention in §2. This is a morphism $w:E_n\to K E_n$ of degree zero after the shifts. Take an interleaving leg $j:K E_n\to T_\epsilon E_n$ from (3) with arbitrarily small $\epsilon>0$ and total cost at most $t+2\epsilon$. Its composite with $w$ is nonzero, since otherwise the reverse comparison would kill the witness before lowering to $b$. The reverse pair $(K E_n,E_n)$ has matching levels $0,t$ modulo $\pi$. Thus the map
$$
 H^0\operatorname{Hom}(K E_n,E_n)\longrightarrow
 H^0\operatorname{Hom}(K E_n,T_\epsilon E_n)
$$
is an isomorphism by the gap on $[-\epsilon,0)$ for small $\epsilon$. Lift $j$ to $j_0$. Then $j_0w$ is nonzero, hence the identity since $H^0\operatorname{End}(E_n)=\mathbb F_2$. The reverse composite is a nonzero idempotent and likewise the identity since $K$ is an equivalence. This is impossible because the shear moves part of the spatial torus off itself, whereas isomorphic objects have the same normalized spatial microsupport. This proves (8). The smallness of $t$ depends on the chosen model bump and the kernel ball, independently of chart derivatives.

Take $t=(M-\eta)\delta$. Since $-\delta\chi J\le-tV_n$, monotonicity and (8) give $c_{E_n}(-\delta\chi J)\le\pi-(M-\eta)\delta$. Let $n\to\infty$ at fixed sufficiently small $\delta$. By (6) and (7) we have
$$
            M-\eta\le \frac{\pi-a(\pi-\delta)}{\delta}
                                    \le M+2\eta
$$
for all sufficiently small positive $\delta$ depending on $\eta$. This proves (1) without a derivative selection theorem for general angles.

## 6. A scalar obstruction to propagating the slope

The endpoint derivative and several formal product constraints still allow a zero derivative at the middle angle. We specify exactly what is being modeled. In this section only, divide angles and levels by $\pi$. Put
$$
 f(x)=5x^4-6x^3+\tfrac32 x^2+\tfrac12 x,\qquad 0\le x\le1.
$$
Then $f(0)=0$, $f(1)=1$, and $f'(x)=(20x+2)(x-1/2)^2$. In particular $f$ is strictly increasing, with $f'(1)=11/2$ and $f'(1/2)=0$. It satisfies
$$
  1-f(x)-f(1-x)=5x(1-x)(2x^2-2x+1)\ge0 .
$$
Also $g(x)=1-f(1-x)$ is subadditive. Indeed, for $x,y\ge0$, $w=x+y\le1$,
$$
 g(x)+g(y)-g(w)=xy(20w^2-10xy-42w+27)\ge0
$$
by $xy\le w^2/4$ and the minimum of $17.5w^2-42w+27$ on $[0,1]$.

Here is an abstract system realizing these scalar data even with associative products. For $t=n+x$, $n\in\mathbb Z$, $0\le x<1$, and degree $d\in\mathbb Z$, set
$$
 L_d(t)=\lfloor(d+n)/2\rfloor+\mathbf1_{\{d+n\text{ odd}\}} f(x).
$$
Use a one-dimensional group over $\mathbb F_2$ at $(d,t,s)$ if $L_d(t)-1<s\le L_d(t)$ and zero otherwise. Lowering levels preserves the generator whenever both groups exist. Multiply generators by adding the three indices, giving the generator if it exists and zero otherwise.

In fact
$$
                    L_{d+e}(t+u)\ge L_d(t)+L_e(u).               \tag{9}
$$
Absorb integer angles into degrees and remove even parts of the degrees. For two even degrees this is immediate. For one odd degree it follows by monotonicity up to angle one and $f\le1$ beyond that crossing. For two odd degrees with fractional angles summing to at most one it follows from the complementary inequality and monotonicity. Above one it is the subadditivity of $g$ applied to the two complementary fractional angles. Thus a product cannot exceed the upper endpoint. A product lost at the open lower endpoint stays lost after further multiplication by (9). This proves associativity and compatibility with lowering.

The identities $L_d(t+1)=L_{d+1}(t)$ and $L_{d+2}(t)=L_d(t)+1$ implement the half-turn and period shifts. At zero angle and level the endomorphism algebra is exterior on a degree-one generator $v$. Degree-zero continuation at level zero for angles in $[0,1]$ acts by multiplication. For $0<t<1$ the continued $v$ has threshold $f(t)$. The product of positive lifts at complementary angles is nonzero since the two levels sum to a number in $(0,1]$. It lowers to the same nonzero degree-two germ at angle one, as in the product test of AI (4.3). Small angular continuations even have reverse legs of cost $(11/2)\Delta t$: at angle $-\Delta t$ the degree-zero endpoint is $f(1-\Delta t)-1\ge-(11/2)\Delta t$, so for small positive $\Delta t$ the required reverse generator exists and the composites are the lowering maps.

This is an example for the stated algebraic constraints only. No sheaf or Jordan curve realizing the system is asserted. It leaves open whether a geometric AI action can have zero derivative at $\pi/2$. In particular one cannot obtain a stronger scalar constraint merely by asserting the vanishing of $H^1\operatorname{Hom}(F_0,T_z R_{-\alpha}F_0)$ for $0<z<\alpha<\pi$. By the shifts this is $H^2\operatorname{Hom}(F_0,T_{-(\pi-z)}R_{\pi-\alpha}F_0)$, which is $H^0\operatorname{End}(F_0)$ on the triangle $\nabla'_1$ of AI Proposition 3.11.
