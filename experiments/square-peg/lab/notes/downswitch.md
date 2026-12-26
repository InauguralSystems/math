# The opposite switch and an obstruction in degree two

Status: Proof draft

Use the survival map of [L280](sideswitch.md), the [ordered rectangle](rectglue.md)
and [right-germ](germ.md) supplements of [L238](splitangle.md), and
the positive-gap rank argument of [L281](switchrank.md). The comparison to the survival target along certain sloping segments is proved in §4.

## 1. Negative offsets

Assume square exclusion. Normalize to area $\pi$ and retain $x,y,J$ and the clockwise rotation notation of L280. For $s<0$, $k\ge1$ let $\beta=\beta_{s,k}(J)$ solve $x-ky=s$, clipped to $\pi$ when $2\sqrt J\le -s/k$. Use the actual nonpositive Hamiltonian after the half turn
$$
        \widehat h(s,k,J)=\int_0^J(\beta_{s,k}(u)-\pi)\,du,
       \qquad \widehat H_{s,k}=\chi\widehat h(s,k,J).
$$
The cutoff is as in L280. Define the raw and corrected readings
$$
 \widehat D(s,k)=D_F(\widehat H_{s,k}),\qquad
 D_-(s,k)=\widehat D(s,k)+c(s,k),\qquad c(s,k)=s^2/(2k).
$$
In particular the map to the half turn is always used with a **nonpositive** Hamiltonian. The scalar $c$ need never be inserted into the kernel.

Put $y_0=-s/k$ and use the formal $Y$ of L273, equal to $y$ on the solving region and to $y_0$ on the clipped region. [L273 (3)](sidemoments.md), or integration of the angle derivatives from the break, gives
$$
 -\widehat h_s=Y-y_0,\qquad -\widehat h_k=(Y^2-y_0^2)/2,\qquad
       \widehat h-J\widehat h_J=-sY/2-c .                         \tag{1}
$$
These are zero on the upper rotation plateau, where the total motion just exchanges the two inputs. Thus the corrected level has covector ratios $Y,Y^2/2$ and the corrected phase formula of L280. All comparisons in §§3–6 below use the raw level with (1).

There are constants $1<k_2<k_3$, $s_0,b>0$ such that for every $-s_0<s<0$ there is a switch at some $1<K<k_3$ with $d=\widehat D(s,K)\in[b,\pi-b]$. There are readings
$$
        y_0\le L<\frac{-s}{K-1}<H,\quad x=s+Ky,\quad
        B\longrightarrow-D_-(s,K)-sy/2\pmod\pi,                 \tag{2}
$$
with the lower reading now on the **left** of the coefficient switch and the higher on the **right**. The limiting sides and phases have the meaning in L280. Under [L276](sidetraverse.md) regularity hypotheses a low reading at the floor can be excluded whenever the limiting noncollapsed side $-s/K$ is outside the exceptional distance set there. Section 2 shows that both rectangles have positive sides at almost every sufficiently small negative offset even though $K$ depends on the offset.

At every such switch write
$$
  Q^2(t)=H^2\operatorname{Hom}
       (F,T_{-t}K_{\widehat H_{s,K}}R_\pi F),\qquad
  N_a(t)=\ker\big(Q^2(a)\longrightarrow Q^2(t)\big)\quad(t<a).
$$
The kernel at the switch is defined by uniform approximation. For every $a>d$ sufficiently close to $d$,
$$
       \dim\left(N_a(d)\bigg/\bigcup_{d<t<a}N_a(t)\right)\ge1 .  \tag{3}
$$
Thus an element at a fixed higher level is visible at every intermediate level strictly above $d$, but is killed at $d$. This is the opposite endpoint convention to the degree-one multiplicity at an upward switch.

## 2. The fixed drop and the downward switch

At $s=0$, the Hamiltonian is
$$
                  \widehat H_{0,k}=(2\arctan(1/k)-\pi)\chi J.
$$
For every fixed finite $k\ge1$ its survival level is positive. Indeed use the positive lifting and nonzero-composition argument of L280 §3 at the angle $2\arctan(1/k)$, using AI Lemmas 4.5, 4.7, 4.8. On the other hand $\widehat D(0,k)\to0$ as $k\to\infty$. The limiting Hamiltonian $-\pi\chi J$ brings the half turn back to the identity on the working products. At this identity the degree-one groups vanish on $(0,\pi]$ by the self-pair calculation of [L255 §2](diskcompare.md). To avoid any cutoff identification on a rough product, apply this first to the smooth approximations, then use the uniform comparison of L280 §2. The Hamiltonian convergence is uniform. Also $\widehat D(0,1)<\pi$ by monotonicity in $k$ and the strict loss near the half turn in L280 §3.

Consequently choose $1<k_2<k_3<\infty$ where the raw selector has a fixed positive drop at $s=0$. On $1\le k\le k_3$ both selectors stay uniformly inside $(0,\pi)$ for sufficiently small $|s|$, and both retain a fixed positive drop between $k_2,k_3$. This follows by continuity and compactness from L280 §2 and (1).

Use the local finite formulas of L280 §4. On compact boxes with $s<0$, smooth by averaging over small offsets, retaining nonpositivity, and keep the raw or the corrected coordinate as indicated. The same proof works since the moving break stays away from zero, and (1) has continuous first parameter derivatives. A raw level in the interior working range cannot have a match on the exchange plateau on a smooth approximation. There the two pairs coincide as unordered pairs and the raw increment is zero. A limiting plateau reading can therefore occur only at the break, where $x=0$, $y=y_0$. Above the break the approximating rectangles are genuine and their phases converge as in (2). For the corrected coordinate simply translate the level by $c$ after taking the internal Hom, or use $\widehat D$ and add the smooth function $c$ to the limiting formulas.

At differentiability on each fixed $s$ line the negative $k$ derivative of $D_-$ is $y^2/2$ for a limiting reading. For $k>1$ the forbidden square value is $r(k)=-s/(k-1)$. Near $k=1$ every reading is below $r(k)$ by the common diameter bound. If every differentiability point on $[k_2,k_3]$ had a low reading, the corrected drop would be at most
$$
                   (k_3-k_2)\frac{s^2}{2(k_2-1)^2},
$$
which is impossible for sufficiently small $|s|$. Thus some reading there is high. As in L280 §5, the gap from the forbidden square splits the two kinds locally, so near any point there are finitely many changes of kind on the vertical interval. This gives a **low-to-high** switch with open intervals of the indicated respective kinds on the left and right. L280 §§5–6 gives (2) by the two one-sided secants, and its differential identities apply to corrected levels as well.

In particular, for the raw level at the switch let
$$
                 q=\big(r(K)^2-y_0(s,K)^2\big)/2>0 .
$$
Take $\gamma>0$ sufficiently small. For all small $h>0$ the raw one-sided inequalities are
$$
 \widehat D(s,K-h)\le d+(q-4\gamma)h,\qquad
 \widehat D(s,K+h)\le d-(q+4\gamma)h .                           \tag{4}
$$
In the split of a small fixed box about $(K,d)$ on every late smooth approximation the raw coefficient covectors divided by the translation covector lie in intervals $I_-,I_+$ with
$$
             \max I_-\le q-4\gamma,\qquad
             \min I_+\ge q+4\gamma .                            \tag{5}
$$
Decrease $\gamma$ if needed. These follow from the square gap and continuity, since subtracting the floor in (1) shifts the two groups by the same number at each $k$.

### Pulling back the distance exclusion

For the actual switches the proof of L280 §6 with left and right exchanged gives countably many locally Lipschitz graphs $K=K(s)$ covering them. Off a single null set of offsets each such graph at a switch has readings as in (2) with
$$
                 K'(s)=-2/(H+L).
$$
Indeed the corrected negative-gradient ranges are again the convex hulls of $(y,y^2/2)$ on the separated groups. The equality of two formulas is strictly decreasing in the two variables for the high minus low difference. Differentiating the common trace along the graph as in L280 gives the displayed slope regardless of which kind is on the left. Therefore at these points
$$
 \frac{d}{ds}\left(\frac{-s}{K(s)}\right)
    =\frac{-K(s)+2|s|/(H+L)}{K(s)^2}<0 ,
$$
since $H>L\ge |s|/K(s)$. The one-dimensional area formula on each graph now shows that the offsets whose limiting floor distance $|s|/K(s)$ lies in the null set of L276 are null on the switch set. Indeed one may take the entire preimage of the exceptional set at points with nonzero derivative, using a Borel null superset if necessary. Under L276 the floor reading is consequently impossible at almost every offset by the same short-side argument, with the labels exchanged.

## 3. Stalks and tests

Fix $s$ and abbreviate the smooth Hamiltonians by $H_n(k)$. All are nonpositive commuting radial laws with a common cutoff, with
$$
             |\partial_k H_n(k)|\le M
$$
as functions on the **entire** physical space. This is a uniform bound by (1) and averaging. Increase $M$ so the two intervals of (5) lie in $[-M,M]$.

Write $V_n(x)$ for the **complex** of stalks of the original smooth movie at $x=(k,t)$, and $W_n(x_-,x_+)$ for the split stalk complex ordered by $I_-$ and $I_+$ as in L280 §4. Thus $W_n(x,x)=V_n(x)$ compatibly with the diagonal order maps. We write $x\preceq_i x'$ if $t+vk$ does not decrease for any $v\in I_i$, and $\preceq$ for both orders. Higher points map to lower points. By the right-germ calculation
$$
   H^j V_n(k,t)=\operatorname{colim}_{\epsilon\downarrow0}
      H^{j+1}\operatorname{Hom}
       (E_n,T_{-t-\epsilon}K_{H_n(k)}R_\pi E_n).
$$
On $H^0 V_n(k,t)$ take the test to $\mathbb F_2$ by continuation to the half turn and the positive-level isomorphisms of L280 §2. This is a nonzero linear map strictly below $\widehat D_n(s,k)$ and the zero map strictly above it. We work in a fixed box wholly inside $0<t<\pi$. On a vertical the tests commute with lowering.

## 4. Why a sufficiently steep descent preserves the test

We will only need the following compatibility of the **unsplit** movie. Suppose $x=(k_x,t_x)$, $o=(k_o,t_o)$ are in the box and
$$
                       t_x-t_o>M|k_x-k_o| .                       \tag{6}
$$
Then the directed map $H^0 V_n(x)\to H^0 V_n(o)$ commutes with the tests to the half turn. This statement is stronger than the mere order-cone condition on possible spatial matches. The bound in (6) uses the whole Hamiltonian.

Here is a direct proof. Interpolate $(k,t)$ linearly along the segment from $x$ to $o$ with parameter $u$. In the second slot use the family
$$
             \mathcal B_u=T_{-t(u)}K_{H_n(k(u))} R_\pi E_n,
       \qquad \mathcal C_u=T_{-t(u)} R_\pi E_n.
$$
There is a map of these families $\mathcal B\to\mathcal C$ whose restrictions are the shifted continuations defining the tests. Indeed take the kernel family with Hamiltonians $(1-v)H_n(k(u))$ for $0\le v\le1$, with $u$ passive. Its covectors in $v$ are nonpositive by the graph formula of L237 §3 since $-H_n(k(u))\ge0$. Over the closed $v$ interval the direct image to the other variables therefore evaluates isomorphically on the initial slice, by directed interval evaluation on every fiber and proper base change. The inverse followed by final evaluation gives the map of families. Restriction to fixed $u$ is the same construction by base change. One may do this with kernels before acting on the input, or with the full acted-on families, since the actions commute with the interval projections and restrictions on the working supports as in L237 §3 and L256 §6.

Apply the full translated internal Hom movie with first object $E_n$ fixed, keeping the level variable free. The map restricts to the maps of the individual movies. This is the noncharacteristic slice calculation of L237 §3, with the same parameter graph estimates after the smooth translation. The first movie is the original movie pulled back by $(u,z)\mapsto(k(u),z+t(u))$. Its nonzero covectors in $u$ on restriction to $z=0$ are nonpositive by (6), since before the final restriction the $u$ entry is
$$
                    \tau\big(t'(u)-\partial_k H_n\,k'(u)\big)
$$
where $t'(u)$ here denotes the derivative of $t(u)$. This is strictly negative for $\tau>0$. The second movie has the same sign with the Hamiltonian term zero. One can enlarge the $u$ interval slightly at the start for these calculations, keeping the inequalities and the box. The affine restriction bound of the ordered rectangle supplement preserves the sign even at a characteristic restriction.

By naturality of interval evaluation, the directed maps on these two restricted movies commute with the endpoint comparison maps. The first directed map is exactly the segment comparison $V_n(x)\to V_n(o)$, the second is vertical lowering on the half-turn movie. The right-germ identification is natural by L256 §6 and the right-germ supplement of L238. Passing to degree zero proves the compatibility. In particular a point strictly above its own selector has image **in the kernel of the test at $o$**. We have imposed no survival test at all on the mixed split stalks.

## 5. A nonzero connecting class

Take a small fixed $\eta>0$ and the anchor $o=(K,d-\eta)$ in the box. Fix an upper height $a>d$ sufficiently close to $d$. For each $0<e\ll\min(\eta,a-d)$ choose $h>0$ so small that
$$
        \ell=d-\gamma h>d-e,\qquad
        u=d+C h<d+e,\qquad C>M+q+1 .
$$
Our two test points are
$$
         x_-=(K-h,d+qh),\qquad x_+=(K+h,d-qh).
$$
Both satisfy (6) relative to $o$ by making $h$ small. For every sufficiently large $n$ at this fixed $h$, both are strictly above their own selectors by (4), while $(K,\ell)$ is strictly below its selector. Hence a witness $w$ in $H^0 V_n(K,\ell)$ has nonzero test at $o$ after lowering, whereas the images of both $H^0 V_n(x_\pm)$ at $o$ have zero test by §4.

Abbreviate $\ell,u,a$ as points on the central vertical as needed. The ordered square gives the exact triangle
$$
 V_n(u)\longrightarrow W_n(u,\ell)\oplus W_n(\ell,u)
         \longrightarrow V_n(\ell)\xrightarrow{+1}.             \tag{7}
$$
The two side images in $H^0 V_n(\ell)$ become invisible to the test at $o$. To check this, the changes in $t+vk$ from $(K,d)$ to $x_-$ and $x_+$ are respectively $(q-v)h$ and $(v-q)h$. By (5),
$$
        (o,o)\preceq(x_-,x_-)\preceq(u,\ell),\qquad
        (o,o)\preceq(x_+,x_+)\preceq(\ell,u)
$$
in the product order. The large $C$ controls the increasing factor and the decreasing factor drops by at least $4\gamma h$. From the first side to $(o,o)$ one can therefore go either through $(\ell,\ell)$ or through $(x_-,x_-)$. The maps agree by the ordered simplex argument. The latter route has zero test by §4. The other side uses $x_+$ in the same way. This verifies invisibility of the **sum**, since the test at $o$ is linear.

Consequently the connecting image of $w$ in $H^1 V_n(u)$ in (7) is nonzero. Use also the square with upper height $a$ and the **same lower height $\ell$**. Its connecting image $z\in H^1 V_n(a)$ maps to the nonzero image just obtained at $u$. Indeed restrict the larger square of sections and its two lower edges to the smaller square and its lower edges. Their restriction triangles give exactly (7) at the two sizes, and evaluation at the highest vertex identifies the first vertical arrow with the ordinary diagonal lowering. The lower vertex map is the identity. This proves the required naturality without comparing any mixed stalk to a reference object.

The class $z$ dies at $\ell$, since its map to either mixed side of the larger square is zero by exactness and lowering to $\ell$ factors through that side. It follows that $z$ survives to $d+e$ and dies at $d-e$. Writing $R_n(a,t)$ for the rank of $H^1 V_n(a)\to H^1 V_n(t)$, this proves for every sufficiently small fixed $e>0$ and every sufficiently late $n$
$$
                   R_n(a,d+e)-R_n(a,d-e)\ge1 .                  \tag{8}
$$
Neither $w$ nor $z$ has to be chosen uniformly in $e$. The positive-gap ranks are finite by L235 and the right-germ lowering argument.

## 6. The exact endpoint on the original curve

Write $R(a,t)$ for the rank of $Q^2(a)\to Q^2(t)$. First choose $a$ such that $R(a',t)$ is constant for $a'$ in a neighborhood of $a$ and all $t$ near $d$. This can be done on any small open interval of candidate heights above $d$. Choose a fixed intermediate $t_*>d$ below that interval, with room to spare. The images in $Q^2(t_*)$ from this interval are nested and lie in one finite-rank image by L235 §1. On some open subinterval the images are identical, which suffices at every target $t\le t_*$.

At this $a$, the interleaving comparisons on the central vertical with arbitrarily small positive padding, now in degree two, give for each sufficiently small fixed $e$ and large $n$
$$
         R_n(a,d+e)\le R(a-e,d+2e),\qquad
         R_n(a,d-e)\ge R(a+e,d-2e).
$$
For the first inequality factor the smooth right-germ map through the rough level map, and for the second factor the rough level map through the smooth right-germ map. Indeed the input interleavings of L234 and the uniform Hamiltonian convergence give costs tending to zero in both directions. Germs and levels interleave at arbitrarily small positive costs by lowering from a level to a germ just below it and from a germ to a strictly lower level. Take all combined costs smaller than $e/2$ in either direction and use downward padding for the remaining differences. By the choice of $a$ and (8) we obtain
$$
                      R(a,d+2e)-R(a,d-2e)\ge1 .                  \tag{9}
$$

The kernels $N_a(t)$ for $t$ close to $d$ all contain the kernel at the fixed intermediate level $t_*$. Their quotients by this common kernel lie in a finite-dimensional space, so the one-sided limits stabilize. From above the limit is the union in (3). From below it is $N_a(d)$. Indeed if an image at $d$ lowers to zero at all slightly smaller heights, it is zero by injectivity in the Milnor comparison of [L235 §2](attain.md). The inverse system of the preceding degree has stabilizing images at each fixed earlier level by finite rank across a gap. This gives the injectivity as well as the surjectivity used for the opposite endpoint in L281. Now (9) is precisely the positive lower bound on the dimension in (3). Finally a class with these properties at $a$ lowers to a class with the same properties at every $a'\in(d,a)$, proving (3) as stated.

This uses a single survival test on true diagonal stalks only. It forces a degree-two endpoint for the negative-offset law. It does not assert vanishing of that endpoint, identify it with a degree-one endpoint at another law, or exclude the resulting switch.
