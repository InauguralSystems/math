# The action derivative selects a genuine angle and its phase

Status: Proof draft

## 1. What is selected

Use the notation of [L236](realdiam.md). Let $\Gamma$ be a null-trace Jordan curve of open area $\pi$, $\Theta=\pi/2$, $s_\Gamma$ the maximum squared half-diagonal of a square or zero, and $C$ the action in L236. Work in
$$
                            s_\Gamma<r<r_0 .
$$
For a square-free curve this is the whole small interval $(0,r_0)$. Fix **any** uniformly converging positive traversals of smooth regular Jordan curves $\Gamma_n$ of area $\pi$ approximating $\Gamma$. The assertion also holds for simple polygonal approximants with this normalization. Use the primitive $f_n$ of $(x\,dy-y\,dx)/2$ modulo $\pi$. For a clockwise rectangle write
$$
 X=m+v,\quad Z=m-v,\quad W=m+e^{-i\beta}v,\quad Y=m-e^{-i\beta}v,\qquad
 J=|v|^2,\qquad B_n=f_n(W)+f_n(Y)-f_n(X)-f_n(Z).
$$

**Claim.** At every point of differentiability with $p=-C'(r)>0$, there is a genuine rectangle on $\Gamma$ of squared half-diagonal $r$ and angle **exactly** $p$. In fact $p<\Theta$ and on every sufficiently late approximant one can choose rectangles such that
$$
      J_n\longrightarrow r,\qquad \beta_n\longrightarrow p,\qquad
      B_n\longrightarrow -C(r)-rp\pmod\pi .                     \tag{1}
$$
There is no assertion of a unique limiting tuple. Nor is $J_n=r$ required. The claim concerns the same function $C$ for every approximation. Its strict drop from L236 gives a positive measure of such differentiability points on every open subinterval.

A second assertion controls switching. Include the zero-angle edge, and let $E$ be the union of that edge with limits $(r,\beta)$ of approximating rectangles along subsequences satisfying $B_n\to-C(r)-r\beta$ modulo $\pi$ and $J_n\to r$, $\beta_n\to\beta$. This set is relatively closed by diagonal extraction. If $(r_*,p_*)\notin E$, with $0<p_*<\Theta$, there are $b_-<p_*<b_+$ and a neighborhood of $r_*$ on which $C$ is a continuous choice among finitely many functions of two kinds. Their negative secant slopes all lie in
$$
                     [0,b_-]\quad\text{or}\quad [b_+,\Theta],   \tag{2}
$$
respectively, with a single kind per function. Opposite kinds can meet at most once per pair. On either side of $r_*$ sufficiently close to it only one kind is needed on that side. In particular arbitrarily frequent switches across an absent angle at that phase are impossible.

For (1), if any neighborhood of the desired triple were missed infinitely often, apply the second assertion to just that subsequence. A differentiable selection of finitely many continuous functions must have its derivative in one of their closed secant ranges. Indeed along a sequence approaching the point one formula recurs and agrees at the point by continuity. The endpoint $p=\Theta$ is excluded by L236 (1) and upper semicontinuity of the maximum angle. Compactness gives the claimed rectangle. The estimate $-C'(r)\le B_\Gamma(r)$ alone in L236 would allow an angle in a gap.

## 2. Why use two independent tests

The plan is to shift the part of the family with small angles independently of the part with large angles, locally near a missing angle and a specified action. On the diagonal of the two tests we recover the original family. Only one test at a time can account for a nonzero covector. This gives an exact sequence for a rectangle in the space of tests. An element seen at a fixed lower level lifts through both tests together whenever it lifts through each one separately. The possible elements at that lower level belong to a **finite set**. This last step uses the two-element coefficient field.

Write AI for Asano and Ike [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5), D for their [arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4) and KS for Kashiwara and Schapira, *Sheaves on Manifolds*. We use [L234](selector.md), [L235](attain.md) and the smooth families of [L237 §§2–3](angleinterval.md). There is no passage of individual microlocal stalks to a rough limit.

## 3. A uniform gap on the smooth families

First suppose the $\Gamma_n$ are smooth. Take arbitrary widths $w_n\downarrow0$. Use the moving transition of L237 (2), centered at $s$ on a fixed small open interval about $r_*$, with smooth density of width $w_n$. Write $\mathcal V_n$ for the ordinary family on $(s,t)$ of L237 §2 for $\Gamma_n$, where $t$ is the real translation variable. In that construction one may use any smooth approximants, since the smooth area charts need only act on the individual objects. The convergence of their translated objects $F_n$ to $F$ follows from AI Proposition 5.1. Write
$$
  c_n(s)=c(F_n,K_{H_{n,s}}),\qquad
  Q_{n,s}(t)=H^1 R\Gamma_{[t,\infty)}(\mathbb R;\mathcal V_n|_s).
$$
On a smaller closed interval $c_n\to C$ uniformly by L234 and $|h_{n,s}-h_s^{\rm sharp}|\le\Theta w_n$, where $h_s^{\rm sharp}(J)=-\Theta\min(J,s)$. Common translations cancel in the two Hom slots. On each $Q_{n,s}$ the maps to the reference of L234 are compatible with lowering the level above $12p_{\rm ref}$, where $p_{\rm ref}<a/100$ is the kernel ball radius there.

By L237 (3), all nonzero covectors of $\mathcal V_n$ have $\tau>0$ and $P=\sigma/\tau\in[0,\Theta]$. For $0<P<\Theta$ there must be a rectangle on $\Gamma_n$ with
$$
 |J-s|\le w_n,\qquad \beta=P,\qquad
     t\equiv -B_n-sP+e\pmod\pi,\qquad |e|\le \Theta w_n .        \tag{3}
$$
Here we have kept the translation coordinate in the same proper direct image estimate. In the internal Hom the input translation and the output translation differ by $t$ on the circle. Thus $t$ is the second lift minus the first as in L234 (13). The error bound is L236 (3). This use of the sign follows the contact convention and source caveat in L234 §5.

Put $t_*=C(r_*)$. If $(r_*,p_*)\notin E$, we may choose $0<b_-<p_*<b_+<\Theta$ and an open box about $(r_*,t_*)$ such that for every sufficiently large $n$
$$
              P\notin[b_-,b_+]\quad\text{over this box}.          \tag{4}
$$
Otherwise shrink the angular interval and box to the proposed point and use (3) along a subsequence. This argument is why the scale in (1) must be allowed to move.

## 4. Separating the two sets of angles

Here is the construction on the parameter plane, independently of any smoothness bounds on the approximants. Take a smooth compactly supported function $\chi(P)$ equal to zero near $[0,b_-]$ and one near $[b_+,\Theta]$. Use the two Hamiltonians
$$
                          -P\chi(P),\qquad -\chi(P)
$$
with a common spatial cutoff equal to one on a neighborhood of the closed working box in $s$. Apply their unprojected GKS actions successively to $\mathcal V_n$, for small independent positive or negative times $z_1,z_2$. Use the resulting family including both times. Introduce coordinates
$$
           (s,t)=(s_1,t_1),\qquad z_1=s_2-s_1,\qquad z_2=t_2-t_1 ,
$$
and call the sheaf $\mathcal W_n$ in these coordinates the split family. Its restriction to the diagonal $(s_1,t_1)=(s_2,t_2)$ is the original $\mathcal V_n$, by the initial kernel identities.

On a fixed product of smaller boxes about $(r_*,t_*)$, all reverse trajectories from nonzero covectors stay in the cutoff plateau and in the box of (4). Indeed the velocities in $s,t$ of the normalized graph are $H'$ and $H-PH'$ by D (3.22). They are bounded in terms of the fixed cutoffs. The momentum $P$ is constant in the spatial plateau. Shrink the boxes once, independently of $n$. The full graph estimate, properness and exclusion of new $\tau=0$ covectors are the same as in L237 §3. For the second action, the first time is a passive parameter with its covector transported unchanged. Each time covector divided by $\tau$ is minus the corresponding Hamiltonian, by D (3.21). The four entries in the new coordinates, normalized by the old $\tau$, are
$$
        ((1-\chi(P))P,\ 1-\chi(P),\ \chi(P)P,\ \chi(P)).         \tag{5}
$$
Thus every nonzero covector is in just one factor. In the first its ratio is in $I_1=[0,b_-]$, in the second in $I_2=[b_+,\Theta]$. The gap holds throughout a neighborhood of the diagonal point.

## 5. One common image space

Here are the two sheaf facts used below, with separate proofs to specify the endpoints and maps.

* [Stalk maps and exact rectangles](rectglue.md). For two points $x=(s,t),x'=(s',t')$ write
$$
              x\preceq_i x'\quad\text{if}\quad
                  t+v s\le t'+v s'\quad(v\in I_i).
$$
Write $x\preceq x'$ if both inequalities of orders hold. In the product order of the two factors the stalks of $\mathcal W_n$ have compatible maps from higher points to lower points. For $l_i\preceq_i h_i$ the diagram gives an exact triangle
$$
  (\mathcal W_n)_{h_1,h_2}\longrightarrow
  (\mathcal W_n)_{h_1,l_2}\oplus(\mathcal W_n)_{l_1,h_2}
       \longrightarrow(\mathcal W_n)_{l_1,l_2}\xrightarrow{+1}.
                                                                    \tag{6}
$$
Indeed on the product of the two ordered segments the relative sheaf for the two lower edges has microsupport missing $d(x+y)$ in unit square coordinates. This uses purity in (5). Merely knowing nonnegativity in both coordinates would not suffice.

* [Right germs of the smooth family](germ.md). Put $D_n(x)=H^0((\mathcal W_n)_{x,x})$. Then
$$
                  D_n(s,t)=\mathop{\rm colim}_{\epsilon\downarrow0}
                                        Q_{n,s}(t+\epsilon).      \tag{7}
$$
On each vertical line the directed maps are the level maps of these right germs. This uses the diagonal identity for actual sheaves in §4. To see the degree, take the local cohomology triangle defining the levels. The whole-line sections vanish and the open left rays ending just above $t$ give the stalk in the colimit. Thus the right germ of the level complex is the stalk shifted by $[-1]$.

Choose $\kappa>0$ small with $t_*-6\kappa>12p_{\rm ref}$ and with the vertical range $[t_*-6\kappa,t_*+2\kappa]$ inside the working box. Fix
$$
       x_0=(r_*,t_*-4\kappa),\quad x_1=(r_*,t_*-2\kappa),\quad
       T=[t_*-\kappa,t_*+\kappa].
$$
Work on a small closed neighborhood $N$ of $r_*$ with $\Theta|s-r_*|<\kappa/2$ and $|c_n(s)-t_*|<\kappa/2$ throughout, for all sufficiently large $n$. This is possible by uniform convergence. For $x=(s,t)\in N\times T$,
$$
        (s,t_*-5\kappa)\preceq x_0\preceq x_1\preceq x .
$$
Therefore the image
$$
               L_n(s,t)=\operatorname{im}(D_n(x)\to D_n(x_0))
$$
lies in the one space $U_n=\operatorname{im}(D_n(x_1)\to D_n(x_0))$.

**Uniform finiteness.** The dimensions of $U_n$ are uniformly bounded. The map factors by (7) through the level map from $t_*-5\kappa/2$ to $t_*-7\kappa/2$ at $r_*$. Compare $Q_{n,r_*}$ with one fixed late module $Q_{m,r_*}$. The sum of forward and return costs can be made less than $\kappa/4$ for all large $m,n$ by L234 (7), convergence of the translated inputs, and the uniform Hamiltonian Cauchy estimate in §3 with D Theorem 5.11. The map thus factors through the fixed level gap from $t_*-11\kappa/4$ to $t_*-13\kappa/4$ of the fixed module. This has finite rank by the transverse approximation argument of L235 §1. Fixing $m$ gives the bound. Since the field is $\mathbb F_2$, even the **number of elements** of $U_n$ is bounded independently of $n$.

**A visible change.** For every $s\in N$ and $t'<c_n(s)<t''$ in $T$,
$$
                       L_n(s,t'')\subsetneq L_n(s,t').           \tag{8}
$$
Use a witness above $t'$ from L234 (11). Its right germ at $t'$ maps to $D_n(x_0)$. If that image came also from $D_n(s,t'')$, lower both to $D_n(s,t_*-5\kappa)$. By composition along chains the images agree there by the ordinary level maps. Passing from this right germ to the level $t_*-5\kappa$ and then to the L234 reference gives a witness from strictly above $t''$, impossible. This argument never needs the maps in varying $s$ to preserve a reference class.

## 6. Finite formulas across an angle gap

For $x=(s,t)$ as above let $L_n^1(s,t),L_n^2(s,t)$ be the images at $D_n(x_0)$ from the degree-zero stalks at $(x,x_0)$ and $(x_0,x)$. Exactness of (6) at the middle term gives
$$
                    L_n(s,t)= L_n^1(s,t)\cap L_n^2(s,t).         \tag{9}
$$
In detail, choose preimages of one common element on the two sides. Their difference at the lowest corner vanishes, so the pair comes from the highest corner. This also explains the use of a fixed image level before taking any suprema.

For each $v\in U_n$ let $f^i_{n,v}(s)$ be the supremum of $t\in T$ for which $v\in L_n^i(s,t)$, with the bottom of $T$ for the empty set. Membership is downward closed. The threshold for joint membership is the minimum of the two thresholds by (9), regardless of what happens at the endpoints. By finiteness and (8), $c_n(s)$ must equal some joint threshold. Otherwise the finite set of memberships would be unchanged between a level just below and one just above it. Hence $c_n$ is a selection among the $f^i_{n,v}$.

Each $f^i_{n,v}$ is $\Theta$-Lipschitz. On any open interval where its values stay in the interior of $T$ its negative secant slopes belong to $I_i$. Indeed for $s<s'$ a witness at $(s,t)$ gives one at $(s',t-\max I_i\,(s'-s))$ whenever the latter stays in $T$. Transport the other way by adding $\min I_i\,(s'-s)$ to the level at $s'$. If this would exceed the top, the top itself is attained by lowering. Below the bottom use the automatic lower bound. Taking suprema gives the Lipschitz bounds with clipping. Where both levels are interior the two inequalities are
$$
 \min I_i\,(s'-s)\le f^i_{n,v}(s)-f^i_{n,v}(s')
                           \le \max I_i\,(s'-s).
$$

Pass to a subsequence with a fixed number of functions, listing the two kinds separately, and then to simultaneous uniform limits by Arzelà–Ascoli. At every $s$ the limiting $C(s)$ is one of the resulting values since the list is finite and $c_n\to C$ uniformly. Discard functions differing from $C$ at $r_*$ after shrinking $N$ so they remain different. Every remaining function is interior there after one more shrinking, and inherits the secant inequalities. This proves (2). The difference of opposite kinds is strictly monotone. After removing any crossings off $r_*$ by further shrinking, continuity permits only one kind on each open side. No step assumes a single branch realizes the action continuously through a crossing.

## 7. Polygonal inputs and scope

For polygonal approximations use smoothings at fixed $n$ from [L209 §5](squarephase.md), including area renormalization and uniform convergence of the primitives on the fixed polygon clock. If a closed box about the triple in §3 misses all polygonal realizations for late $n$, smooth each polygon sufficiently closely that a smaller closed box still misses all smooth realizations. Indeed a failure at fixed $n$ gives a limit of the four clocks, and the angle and positive squared half-diagonal stay in the original box. The phase passes to the limit. Choosing the smoothing errors also below $1/n$ gives the same uniform gap argument for this smooth sequence. Thus the second assertion, and hence (1), hold for polygons.

The conclusion is compatible with a jump between two separated angles at an exceptional scale. It also allows $C'=0$ on a set of positive measure. The precise phase in (1) is obtained on the approximants. On the limiting curve there is an actual rectangle at positive $p$, without asserting existence of an intrinsic primitive on the entire trace.
