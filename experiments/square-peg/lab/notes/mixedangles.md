# A selected angle on four independent loops

Status: Proof draft

## 1. The four tests

Let $\Gamma$ be a Jordan curve of null trace and open area $\pi$. Use an area chart $\phi$ taking the unit circle onto $\Gamma$, as in [L228](annular.md). Write
$$
 z(t,u)=\sqrt{1+2u}\,e^{it},\qquad
             A_h=\{\phi(z(t,u)):|u|<h\}.
$$
An essential Jordan curve in $A_h$ separates the two ends. Its assigned area can be any number between the open and closed areas it encloses. Use $s_\Gamma,r_0,C,\Theta$ of [L236](realdiam.md). Shrink $r_0$ if needed so that two points of $\Gamma$ at distance at most $3\sqrt{r_0}$ have model angles separated by less than $\pi/8$. This is possible by uniform continuity of the inverse chart. No new $C$ is needed.

Fix $s_\Gamma<r<r_0$. Use **either** closed interval of one-sided limiting slopes
$$
                 [m_-(r),M_-(r)],\qquad [m_+(r),M_+(r)]
$$
of [L240](persistentangles.md). Fix any $p>0$ in their union. In particular one can take $p=-C'(r)>0$ wherever this derivative exists. We have $p<\Theta=\pi/2$.

**Claim.** For every open neighborhood $U$ of $(r,p)$ in $(0,\infty)\times(0,\Theta)$ there is $h>0$ with the following property. Choose four arbitrary essential Jordan curves $C_i$ in $A_h$, with assigned areas satisfying
$$
                      A_X+A_Z=A_W+A_Y .                           \tag{1}
$$
Then for **every** $|d_1|+|d_2|<h$ there are distinct points on the respective curves satisfying
$$
 \begin{split}
 m&=(X+Z)/2,\quad v=(X-Z)/2,\quad (|v|^2,\beta)\in U,\\
 W&=m+e^{-i\beta}v+d_1,\qquad Y=m-e^{-i\beta}v+d_2 .             \tag{2}
 \end{split}
$$
The points and $\beta$ may depend on the errors. At zero errors this is a genuine rectangle, even when the four loops share a point. There is no bound on the number of turns in either direction. We use the clockwise labeling of L236 throughout.

One may take all four tests to be $\Gamma$ itself. Thus the set of pairs of errors achievable near the specified positive scale and angle contains an open ball in four real dimensions. The allowed radius can decrease with $U$. We do not assert a ball at a fixed exact angle, or an alternating primitive formula for arbitrary loops.

## 2. Full sheaf comparisons

We use AI, Asano and Ike [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5), and D, their [arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4). The technical issue is that [L228 §4](annular.md#4-coupling-to-two-angular-variables) supplies a **summand** in a comparison. There is no uniform rank estimate there on the other summands. We first specify how to carry the comparison through a varying parameter.

Use full twisted sheaves on $\mathbb R^2\times(\mathbb R/\pi\mathbb Z)$ of compact spatial support whose nonzero microsupport has $\tau>0$. Here $\tau$ is the translation covector. For such a sheaf $A$ the full Hom out of $A$ computes the Hom out of its image in the Tamarkin quotient.

Indeed take any $N$ with microsupport in $\tau\le0$. The full sheaf
$$
                    q_*\operatorname{Hom}^{\star}(A,N)
$$
on the translation circle is locally constant. In the formula of AI p. 6 for the internal Hom, the two inputs $q_2^* A,m^!N$ have no common nonzero covector. Their translation entries are $(0,\tau_A)$ and $(\tau_N,\tau_N)$, respectively. After the Hom estimate and projection in the second translation variable one needs $\tau_N=\tau_A$, hence both are zero. Then the whole covector from $A$ vanishes and matching spatial momenta forces the other covector to vanish too. The projections are proper on the relevant support by compactness. By [the first-slot argument for right germs, §2](germ.md#2-vanishing-of-the-middle-term-for-the-smooth-movie), the pullback of this local system to the line has zero global sections. That proof uses only $A$ for the vanishing, with $N$ arbitrary. The line is contractible, so the local system vanishes. Testing by the convolution unit, the skyscraper at translation zero, now gives $\operatorname{Hom}_{\rm full}(A,N)=0$ by adjunction. This is left orthogonality to the null category, proving the assertion by localization. In particular comparisons in the quotient between these representatives lift to full sheaf maps.

Here is also a direct check of the level identifications. For the translation cover $\ell$, convolution of $A$ by $\ell_!\mathbf k_{[l,\infty)}$ maps isomorphically to $T_l A$ in full sheaves by restriction to the endpoint. Its fiber uses $\ell_!\mathbf k_{(l,\infty)}$. On a short arc this last sheaf consists of a local system of sums of shifted copies of the field, with at most one open right ray, having only negative nonzero covectors. In convolution with $A$ the translation covectors must agree. Thus the fiber is locally constant and vanishes by compact spatial support on a connected noncompact spatial base. This computation takes place with twists combined by addition as in AI §2.2. Consequently testing the full Hom movie on a slice by $\mathbf k_{[l,\infty)}$ gives $\operatorname{Hom}(T_l A,G)$ by adjunction, with level maps as in AI (2.1) and [L234 (4)](selector.md). Together with [the right-germ calculation](germ.md) this identifies the degree-zero stalk at $(s,t)$ with the colimit of degree-one levels just above $t$, naturally in both slots. In particular a comparison of cost $\lambda$ acts from $(s,t)$ to $(s,t-\lambda)$.

Take a smooth family of rotations as in [L237 §§2–3](angleinterval.md) acting on the second slot. The same full graph estimates apply to these inputs, even if the first and second are different. Use a cutoff enclosing all trajectories from the reduced supports. A fixed map between inputs acts on the family by functoriality. Restriction to a slice commutes with the calculation by the noncharacteristic argument of L237 §3. Thus on degree-zero stalks the maps also commute with the directed arrows between **different** parameters from [the ordered segment construction](rectglue.md), wherever both families have their ratios in $[0,\Theta]$. One just translates both ends of a segment by the same cost in $t$. This is the only compatibility across parameters we will need.

## 3. Testing just the inherited classes

For $w_n\downarrow0$ use the family of L237 (2) centered at $s$ near $r$. Write $D_n(s,t)$ for degree-zero stalks of the reference movie with both inputs the same smooth $F_n$ tending after translation to $F$, and $c_n(s)$ for its selector as in [L238 §3](splitangle.md). Thus $c_n\to C$ uniformly. Suppose we also have movies with degree-zero stalks $D'_n$ formed using two other inputs as in §2. Assume their nonzero covectors have $\tau>0$ and $P=\sigma/\tau\in[0,\Theta]$. Assume comparisons as in §2
$$
 D_n(s,t)\xrightarrow{f_n} D'_n(s,t-\lambda_n)
       \xrightarrow{g_n}D_n(s,t-\lambda_n-\nu_n),                 \tag{3}
$$
with $\lambda_n,\nu_n\ge0$ tending to zero, whose composite is the vertical level map. **No return identity starting at $D'_n$ is required.**

We claim that every neighborhood of $(r,C(r),p)$ in $(s,t,P)$ contains a normalized covector of every sufficiently late second movie. Otherwise take a subsequence with a fixed gap $[b_-,b_+]$ about $p$ over a fixed box about $(r,t_*)$, $t_*=C(r)$. Apply [L238 §§4–5](splitangle.md#4-separating-the-two-sets-of-angles) to the second movies. This gives the split family and its exact rectangles. Choose $\kappa>0$, the two points
$$
              x_0=(r,t_*-4\kappa),\qquad x_1=(r,t_*-2\kappa)
$$
and $T=[t_*-\kappa,t_*+\kappa]$ as there, allowing a little extra room for (3). Take $\lambda_n+\nu_n<\kappa/8$ and shrink the $s$ interval so that $\Theta|s-r|<\kappa/4$ and $|c_n(s)-t_*|<\kappa/2$ throughout for late $n$. Write $x+\lambda$ for vertical increase by $\lambda$.

In the space $D'_n(x_0)$ use just the finite subset
$$
 V_n=f_n\big(\operatorname{im}\big(
      D_n(x_1+\lambda_n)\to D_n(x_0+\lambda_n)\big)\big).
$$
Its cardinality is uniformly bounded by the **reference** rank argument in L238 §5. In fact all the indicated level lowerings factor through the very same vertical gap $[t_*-7\kappa/2,t_*-5\kappa/2]$ used there. We need no bound on $\dim D'_n(x_0)$.

For $x=(s,t)$ put $L'_n(s,t)=\operatorname{im}(D'_n(x)\to D'_n(x_0))$. We have
$$
 L'_n(s,t'')\cap V_n\ \subsetneq\ L'_n(s,t')\cap V_n
 \quad\text{if}\quad t'<c_n(s)-\lambda_n,\quad
                   t''>c_n(s)+\nu_n,\quad t',t''\in T .         \tag{4}
$$
Take a reference witness above $t'+\lambda_n$ for the defining class of [L234 (11)](selector.md). Send its right germ through $f_n$ at $(s,t'+\lambda_n)$ and lower to $x_0$. This element belongs to $V_n$ since one may lower in the reference first, through $x_1+\lambda_n$, by §2. Suppose it also comes from $(s,t'')$ in the second movie. Lower both images further to $(s,t_*-5\kappa)$. The ordered triangle identities make these the two **vertical** lowerings at $s$. Applying $g_n$ identifies the lowered reference witness by (3) with a class coming from the reference right germ at $t''-\nu_n>c_n(s)$. Pass to the reference level $t_*-5\kappa-\nu_n$, still above the fixed comparison level of L234, and then to the defining class. This contradicts the supremum defining $c_n(s)$ and proves (4).

For each element of $V_n$ take the two threshold functions of [L238 §6](splitangle.md#6-finite-formulas-across-an-angle-gap) in the split family of the **second** movie. Exactness identifies the joint threshold with the minimum. By (4) some joint threshold lies in $[c_n(s)-\lambda_n,c_n(s)+\nu_n]$ at every $s$. Otherwise, by finiteness there would be two levels as in (4) with unchanged membership for every tested element. Hence $C$ is a continuous selection of the uniform limits of a bounded number of functions after subsequence extraction, with one of the two secant ranges per function near $r$, exactly as in L238 §6. On either side sufficiently close to $r$ all values of $-C'$ where defined lie in just one of $[0,b_-]$ or $[b_+,\Theta]$. Neither one-sided interval could contain $p$, a contradiction.

The argument used approximate agreement of the scalar thresholds only after taking a minimum over the two tests for **each individual element**. Projecting the two image spaces before intersecting them need not preserve their intersection.

## 4. Applying the comparison in a thin annulus

First take tests whose **model** loops $\Lambda_i=\phi^{-1}(C_i)$ are analytic regular. Use [L228 §§2–5](annular.md) with collar width $e\to0$. To recall the normalizations put
$$
 b_i=(A_i-\pi)/(2\pi),\qquad
 b=(b_X+b_Z)/2=(b_W+b_Y)/2,\qquad L=\sqrt{1+2b}.
$$
The auxiliary loops have corrected heights $(u-b_i)/L^2$, absolute value at most $4e$, and enclose $\pi$. For each pair take the construction of L228 (4)–(6), with angular error $\alpha<4e$, followed by the paired height corrections $(b_i-b)/L^2$. On separations below $\pi/4$ these are exact, and everywhere the angles are preserved and heights remain $O(e)$. Apply the common product chart induced by $z\mapsto L^{-1}\phi_n(Lz)$, with $\phi_n\to\phi$ uniformly as in L228. Translate the **first Hom slot**, the pair $W,Y$, by $-(d_1,d_2)/L$ in physical normalized coordinates with the compact cutoff of L228. The second slot uses $X,Z$, in that order. This uses clockwise rotation with no exchange.

The resulting inputs admit the representatives of §2. In L228 §4 truncate the auxiliary line sheaf by a closed right cutoff on its constant tail before wrapping. The only extra nonzero covectors are negative vertical ones there. The original ones are on the positive conification by D (6.22). Addition with the circle product representative forces equal translation covectors, so all nonzero covectors after convolution have strictly positive translation component, including before passing to the quotient. All relevant supports are spatially compact. The unprojected smooth graph actions of L237 §3 and proper projection off the angles preserve this condition. The reduction of the support is bounded as in L228 (6). Common translations and degree shifts do not affect these properties.

For each pair the reference before the moving rotation uses just the chart applied to the unmodified projection in L228 (4), with the translation and shift chosen there. It contains the same $F_n$ from the chart applied to $F_0$ as a summand in the quotient. These smooth products converge after common translation as required in §3 by AI Proposition 5.1. Each actual slot interleaves with its corresponding enlarged reference with cost $O(e+|d_1|+|d_2|)$ independently of $\alpha$. This is the estimate of L228 §5 with the translation moved to the other slot. Compose inclusion and projection of $F_n$ with the outgoing and returning interleaving legs, respectively. Their composite starting at $F_n$ is the structure map by naturality. Use these maps contravariantly in the first slot and covariantly in the second, as in L234 (7). The total of the two costs in (3) is the sum of the two slot costs. The maps before applying the varying rotation are independent of $s$. Thus the full lifts of §2 supply exactly (3).

By the spatial and parameter estimates of L237 (3), every nonzero covector of the resulting movie has $P=b_{w_n}(J-s)$, where here $b_{w_n}$ denotes the smooth increasing angle function of L237 (2) and $J$ uses the normalized input. The two spatial pairs in their reduced supports must match after this rotation. Indeed $J$ is invariant and all cutoffs may have a fixed plateau containing these bounded rotation trajectories. This argument uses no regularity of the projected supports. At an interior angle we have $|J-s|\le w_n$. By §3, along **every** sequence with
$$
                 e,\ |d_1|+|d_2|,\ w_n,\ 1/n\longrightarrow0
$$
we can choose such matches with $J\to r$, $P\to p$. Both model angle separations must eventually be below $\pi/4$. Otherwise a subsequence converges to two pairs on $\Gamma$ of common distance $2\sqrt r$, contradicting the choice of $r_0$. This uses only the height bounds, preservation of angles in the correction and convergence of the charts.

To spell out the quantifiers, fix a compact rectangular neighborhood of $(r,p)$ inside $U$. Take it small enough that the four ideal vertices are uniformly separated there. For sufficiently small collar, errors and smoothing widths and sufficiently large chart index there is a match with both separations in the smaller band and $(L^2 J,P)$ in this compact rectangle. Failure would give a sequence just excluded. This is uniform in $\alpha$ and in the tests. Fix the tests and errors and pass to $\alpha\to0$, chart index tending to infinity and widths tending to zero. In the band the restored model height after multiplying by $L$ is
$$
          b+L^2\left((u-b_i)/L^2+(b_i-b)/L^2\right)=u.
$$
The model angle error goes to zero. Compactness and homogeneity of the rotation therefore give (2) on the exact tests. Take the error bound small enough for distinctness.

For arbitrary Jordan tests choose the analytic intermediate contours of [L228 §6](annular.md#6-arbitrary-jordan-tests-and-their-areas) in the model, preserving the four assigned areas. They remain in the open collar and all their limit points lie on the respective loops. Compactness once more proves (2) in the same closed parameter rectangle.
