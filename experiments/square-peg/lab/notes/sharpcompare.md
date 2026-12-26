# Uniform separation at one prescribed diagonal

Status: Proof draft

## 1. Claim

Suppose a Jordan curve $\Gamma$ has no positive square. Normalize its enclosed area to $\pi$. Use the **sharp** step of [L252](tworectangles.md), $h_s(J)=-\Theta\min(J,s)$, where $J$ is the squared half-diagonal and $\Theta=\pi/2$. With the same spatial cutoff let $G_s=K_{h_s}RF$ and
$$
   L(s)=c(F,G_s),\qquad U(s)=\pi-d(G_s,R^2F),\qquad 0<s<r_0 .
$$
These are the limits of the two polygon functions by [L251](twosided.md), including at the sharp kernel by approximation. In particular $L$ is the strictly decreasing action of [L236](realdiam.md). Take $r_0$ as small as in [L255](diskcompare.md).

**At every common differentiability point with $-L'(r)>0$, we have $L(r)<U(r)$.** In particular the strict set is open and dense and carries all the variation of $L$. Indeed $L$ is Lipschitz, so it has positive variation on each interval and its variation measure vanishes on the exceptional set of differentiability.

On every compact subset of the strict set, late normalized polygons have two rectangles of **the same prescribed** $J=r$, uniformly separated in the corrected residues
$$
     -B-r\beta\pmod\pi,\quad
     B=f(W)+f(Y)-f(X)-f(Z)
$$
of L252. This follows from uniform convergence there, the positive gap and the bounds away from the period endpoints. The largest square on the polygons tends to zero. This assertion allows a curve with no graph patch. It still concerns the approximating rectangles. The proof gives no uniform gap as $r\to0$.

We will in fact show a statement about secants at a contact $L(r)=U(r)$. Along any sequence $s_j\to r$, $s_j\ne r$, for which $U(s_j)-L(s_j)=o(|s_j-r|)$, the two secant slopes from $r$ must tend to zero. In particular this applies to any sequence of distinct contact points converging to a contact.

The difficulty with a sharp transition is that different input angles can give the same output pair. We will move the output near just the angle $p=-L'(r)$. At equality the mixed product of L255 prevents the first level from moving past the second. A short comparison in the extra parameter will force a slope different from $p$ between those two levels, which is impossible at a differentiable contact.

## 2. The auxiliary parameter

Suppose $L(r)=U(r)=t_*$ and the two negative secant slopes have a common positive limit $p$ along some $s_j\to r$. Such a subsequence exists if the secant assertion fails, by monotonicity and the Lipschitz bounds. Also $p<\Theta$ by L236 (1) and upper semicontinuity of the maximal angle. At a common differentiability point of contact the derivatives agree since $L\le U$, so this case includes a putative contact with $-L'(r)>0$.

As in L255 take smooth charts $\phi_n$ converging with inverses to an area chart $\phi$, product charts $\Phi_n,\Phi$ and translated products $E_n\to F$. Smooth the steps as in [L237 §2](angleinterval.md), with widths going to zero, writing $G_{n,s}$ for the resulting rotated products. Denote the two levels by $L_n(s),U_n(s)$. They converge uniformly to $L,U$ by L251, the convergence of $E_n$ and the uniform error of the Hamiltonians.

On the original curve take the compact set of rectangles with $J=r,\ \beta=p$ and project to the output pairs $(W,Y)$. At this **fixed angle** the projection is injective. As in L255 §3, the inverse model chart takes the projection inside the interiors of finitely many disjoint smooth closed disks of the torus. Take the model bump $V$ of L255 §2 strictly larger than one on the compact projection in these charts. Put
$$
            V_n=V\circ\Phi_n^{-1},\qquad 0\le V_n\le M
$$
with $M\ge1$. Postcompose $G_{n,s}$ with the flow of $V_n$ for time $b$, obtaining $G_{n,s,b}$. Use a small fixed range about $b=0$ keeping all comparisons in the L251 neighborhoods. At every sufficiently small **positive** $h$, uniformly in $n,s$ near the point, L255 (3) gives
$$
           c_n(s,h):=c(E_n,G_{n,s,h})\le U_n(s).                \tag{1}
$$
Also $c_n(s,0)=L_n(s)$.

Use the smooth family of translated internal Homs $\mathcal V_n(s,t,b)$ of [L238 §3](splitangle.md) for these inputs, with $t$ the real level. Every nonzero covector has form
$$
               \tau(P,1,-A),\qquad
             \tau>0,\quad 0\le P\le\Theta,\quad 0\le A\le M .   \tag{2}
$$
Here $P$ is the actual angle of the smooth transition before postcomposition, and $A$ is the value of $V_n$ at the final output. This is the parameter graph estimate of L237 §3 applied with both parameters. The $s$ covector is unchanged under the extra map independent of $s$. The $b$ covector has the minus sign since a positive constant increments the lifted value, moving a level up. Equivalently use the two parameter entries in the graph formula of D (3.21) as in L237, with $-\partial_s h=P$ and generator $V_n$ in $b$. The same estimates give noncharacteristic restriction to each fixed $(s,b)$.

There is a closed interval $D$ around $p$ in $(0,\Theta)$, with $p$ in its interior, such that for $s$ near $r$, $b$ near zero and late $n$,
$$
                          P\in D\quad\Longrightarrow\quad A\ge1. \tag{3}
$$
Otherwise take $n\to\infty$, $s\to r$, $b\to0$, $P\to p$. The preperturbation match is in the shrinking transition, hence $J\to r$. The additional motions converge uniformly to the identity on the working compact since they are conjugates of the time-$b$ motion of $V$ by the uniformly convergent charts and inverses. Thus after extraction the outputs approach the compact projection above, contradicting the strict bump bound. No derivative bound on the charts is used.

## 3. A comparison on a square

Here is how we will use the bound in (3). We use the microsupport estimates, ordered simplex maps and interval evaluation of the [ordered rectangle proof](rectglue.md), including its characteristic pullback rule. Take two ordered segments with coordinates $0\le x,y\le1$. Suppose a sheaf $W(x,y,b)$ on a neighborhood of the box $[0,1]^2\times[0,h]$ has covectors $(\xi,\eta,\omega)$ satisfying
$$
 \xi,\eta\ge0,\qquad \omega\le0,\qquad
               \xi,\eta>0\ \Longrightarrow\ -\omega\ge m(\xi+\eta)
                                                                    \tag{4}
$$
where $mh>2$. The last bound is required only when **both** first entries are positive.

Let $T_b$ be the fiber of sections on the square mapping to sections on the two lower edges, at parameter $b$. We claim that the directed comparison $T_0\to T_h$ is zero. Thus any two degree-zero elements on the two side corners at zero agreeing at the lowest corner, after comparison to $h$, lift together to the highest corner at $h$. Indeed such a pair lifts to degree zero on the lower edges at zero by Mayer–Vietoris. The obstruction to extending it belongs to $H^1 T_0$, and its image vanishes at $h$. The closed-box and edge identifications with stalks are the ones in the ordered rectangle proof, natural in this extra parameter.

To prove the claim tensor with $\mathbf k_{(0,1]^2}$ in the first two coordinates, extend by zero in those two coordinates only, keeping $b$ on an open neighborhood of $[0,h]$, and push forward by $(x,y,b)\mapsto(u=x+y,b)$, obtaining $J_0(u,b)$ supported in $0\le u\le2$. Its sections in $u$ at each $b$ are $T_b$. Indeed the tensor implements exactly the relative boundary condition, and proper base change applies. The interval conormals used in this tensor are nonpositive at both ends. Thus a covector $(\lambda,\omega)$ after the push satisfies
$$
                    \omega\le0,\qquad \omega+m\lambda\le0 .
$$
For $\lambda>0$ both entries before the tensor have to be at least $\lambda$ in the limit, so (4) applies. This argument works also for the limiting sums in the characteristic tensor estimate. For $\lambda\le0$ use just $\omega\le0$.

Now pull back by $(v,b)\mapsto(v+mb,b)$. The $b$ covectors are nonpositive. Over the closed $b$ interval, the direct image to the $v$ line identifies by restriction with its start slice, by proper base change and interval evaluation on every fiber. The resulting map from start to end on that line is zero since their supports are disjoint by $mh>2$. Taking sections gives the claimed zero map. In detail it is restriction to the end composed with inverse restriction to the start on the whole slab. The shear is a homeomorphism of that slab preserving the endpoint slices up to translation, so the same description holds before shearing. This is the directed comparison on the relative sections. It commutes with the square and lower-edge maps by restriction, since the unsheared sheaves have nonpositive $b$ covectors and the same evaluation argument applies to them.

## 4. Splitting the parameter with an overlap

Use [L248 §3](gradedangles.md) with the extra variable $b$ passive in the integral. Choose
$$
              0<q_-<p<q_+<\Theta,\qquad [q_-,q_+]\subset\operatorname{int}D .
$$
For $l\le q\le H$ with $l<0<\Theta<H$, take the smooth splitting there
$$
 (q,1)=(w_1v_1,w_1)+(w_2v_2,w_2),\qquad w_i\ge0 .
$$
On $[0,\Theta]$ we have $v_1\in I_1=[0,q_-]$, $v_2\in I_2=[q_+,\Theta]$, with both weights positive only inside $D$. With $z_i=(S_i,T_i)$ near $(r,t_*)$ use
$$
 K=\sum_i w_i(q)(v_i(q)S_i+T_i)-sq,\quad
 W_n=R\pi_!\big((s,K,b)^*\mathcal V_n\otimes
               \mathbf k_{(a_0,a_1)\times[l,H]}(s,q)\big)[1],
$$
where $\pi$ forgets $s,q$ and $a_0<r<a_1$ lie in the working interval. Choose the boxes as there. The diagonal $W_n(z,z,b)$ is $\mathcal V_n(z,b)$ as a sheaf. Every nonzero covector is of the form
$$
       \tau(w_1v_1,w_1,w_2v_2,w_2,-A)
$$
at $q=P$ from (2). Indeed the integration and endpoint exclusions of L248 §3 use the $s,q$ entries unchanged here, and the closed halves computing the diagonal restrict naturally with $b$ retained.

Use the two orders in L238 §5. In factor $i$ an increasing displacement $(\Delta S_i,\Delta T_i)$ satisfies $\Delta T_i+v\Delta S_i\ge0$ for all $v\in I_i$. Take two such segments, one in each factor, with
$$
                  |\Delta T_i|+\Theta|\Delta S_i|\le 8\kappa .
$$
On their unit square the first two covector entries are nonnegative and sum to at most $8\kappa\tau$. If both are positive, both weights are positive and hence $A\ge1$. This gives (4) with $m=1/(8\kappa)$ by affine pullback, including limits of the pulled-back entries. Fix $h>0$ small enough for (1)–(3), then take $\kappa$ so small that $16\kappa<h$. The side-to-top lifting of §3 therefore applies uniformly to these squares.

## 5. A finite collection of functions between the two levels

We give the comparison details because a lift from the two sides is only obtained **after** increasing $b$. Write
$$
 z_0=(r,t_*-4\kappa),\quad z_1=(r,t_*-2\kappa),
                 \qquad T=[t_*-\kappa,t_*+\kappa].
$$
Shrink the closed interval $N$ around $r$, keeping $r$ interior, so $\Theta|s-r|<\kappa/2$ there and for late $n$ both $L_n(s),U_n(s)$ are within $\kappa/2$ of $t_*$. For $z=(s,t)\in N\times T$ we have $z_0\preceq z_1\preceq z$ in both orders. Use the two segments from $z_0$ to $z$. They satisfy the size bound in §4.

At $b=0$ put $D_n(z)=H^0 W_n(z,z,0)$ and
$$
                 A_n=\operatorname{im}(D_n(z_1)\to D_n(z_0)).
$$
The spaces $D_n(z)$ are the right germs of the levels as in [L238 (7)](splitangle.md), using the diagonal identification. The sets $A_n$ have uniformly bounded cardinality by L238 §5. The proof there uses the fixed vertical gap, interleaving with one fixed late model, finite rank across a positive gap and the two-element field. For every $v\in A_n$ take the two functions $f^i_{n,v}$ of L238 §6. They are the suprema of $t\in T$ for membership of $v$ in the degree-zero images from $(z,z_0,0)$ and $(z_0,z,0)$ respectively at $(z_0,z_0,0)$, with the lower endpoint for the empty set. Their Lipschitz bound is $\Theta$, and on intervals of interior values their negative secant slopes lie in $I_i$ by the directed maps. This part of L238 needs no joint lifting.

For each $s\in N$ at least one function in this list satisfies
$$
                   L_n(s)\le f^i_{n,v}(s)\le U_n(s).            \tag{5}
$$
Indeed take a witness at $L_n(s)$ and map to a right germ at $(s,t)$ just below that level at $b=0$, then to $D_n(z_0)$. Its image $v$ lies in $A_n$ and is independent of the choice of lower height near the level by composition. It comes from both side corners for every such height. Thus both thresholds for $v$ are at least $L_n(s)$.

Suppose both exceeded $U_n(s)$. Take $t$ strictly between $U_n(s)$ and their minimum, so downward closure gives the two side preimages of $v$. Apply §3. There is an element of the diagonal right germ at $(s,t,h)$ mapping to the forward image of $v$ at $(r,t_*-4\kappa,h)$. It remains to check that this gives the prescribed reference class, since the forward map need not be injective.

Choose $t_{\rm low}=t_*-6\kappa-Mh$ and work back on the diagonal at $(s,t_{\rm low},0)$. This is an allowed lower point from $(r,t_*-4\kappa,h)$ by (2). In fact for a map from a higher point to a lower one the change obeys
$$
            \Delta t+P\Delta s-A\Delta b\le0
                \quad(0\le P\le\Theta,\ 0\le A\le M).
$$
When $b$ decreases by $h$ the extra drop $Mh$ suffices. The working box for these diagonal maps can be chosen in the original family $\mathcal V_n$, taking $h$ small first so $t_{\rm low}$ remains above the reference padding. The compositions agree by the ordered simplex argument of the rectangle proof on this convex cone. In particular the resulting image of $v$ is exactly the ordinary lowering of the original witness at $s,b=0$.

Use also the directed chain
$$
 (s,t,h)\ \longrightarrow\ (s,t-Mh,0)\
          \longrightarrow\ (s,t_{\rm low},0).
$$
By §6 below the first arrow is induced by an actual map
$G_{n,s,h}\to T_{Mh}G_{n,s}$ natural for maps of the initial objects. In particular, represent the new right germ by a class $w$ at some $t'>t$, arbitrarily close. After this map $w$ gives a witness at $t'-Mh$ for the first reference class. Indeed its further lowering to the low germ agrees with the original witness by the two chains, and the low germ maps canonically to the level $t_{\rm low}$.

Take a second witness $z'$ at $d_n=\pi-U_n(s)$ from $G_{n,s}$ to $R^2E_n$. Write $K_h$ for the kernel of the time-$h$ bump. The product $(K_h z')w$ is nonzero. Postcomposing with the same natural map on $K_h R^2E_n$ gives the product of $z'$ with the witness at $t'-Mh$, nonzero by L251 §3. Here $h$ was chosen sufficiently small for the two levels to stay positive after comparison costs. But the original product is at level $t'+d_n>\pi$, with excess less than $\pi/4$. This is impossible by the degree-one vanishing of L255 §2 applied to $K_h$. Thus (5) holds. This direct mixed product uses no identification of a reference class at the end of the extra parameter.

## 6. The comparison back along the bump

We justify the natural map just used. Keep $n,s$ fixed and work with full twisted representatives as in [L241 §2](mixedangles.md). For a smooth second object $D'$ as here, consider on $0\le b\le h$ the family
$$
                         \mathcal B_b=T_{-Mb}K_bD' .
$$
Its parameter covectors are nonnegative, since they are $(M-A)\tau$ by the graph calculation, with $0\le A\le M$ and $\tau\ge0$. Over the closed interval, push to the spatial and translation base. Restriction of this direct image to the last slice, meaning the evaluation map to $\mathcal B_h$, is an equivalence by proper base change and directed interval evaluation at each base point. Thus inverse last evaluation followed by first evaluation gives a map $\mathcal B_h\to\mathcal B_0$. It is natural in $D'$, including for shifts and translations, by functoriality of the graph action and restriction. After translating by $Mh$ this is the map asserted in §5. Both initial objects have the full representatives of L237 §3. The morphism $z'$ is represented by a full sheaf map by L241 §2.

Here are details that identify the induced map on right germs. Reparametrize the interval by a smooth nondecreasing function $\psi$ equal to $0,h$ on the two exterior sides and strictly increasing between them, with all positive-order derivatives zero at the two ends. Use $b=\psi(v)$ for $v\in[0,h]$ and extend to a slightly larger closed interval. The reparametrization on the original interval is a homeomorphism preserving endpoints. The direct image construction on the larger interval restricts to the same comparison, since the added parts are constant. By adjunction the inverse last evaluation defines a map from the constant family with value $\mathcal B_h$ to the reparametrized family, equal to the identity at $v=h$. Work on the interior of the enlarged interval so both required parameters are interior.

Apply the full translated internal Hom movie with fixed first object $E_n$. The map restricts to the maps of the individual movies by the slice calculation of L237 §3. That calculation still applies with the reparametrization since the only change in the parameter covector is multiplication by $\psi'$, and no new pure parameter covector is introduced. Keeping the level coordinate $u$ free, identify the movie as the pullback of the original one along $(u,v)\mapsto(s,u+M\psi(v),\psi(v))$ by translation in the second slot and noncharacteristic base change as in L237 §3. Now restrict to fixed $u$. This last restriction can be characteristic, but the characteristic pullback bound of the ordered rectangle proof preserves the nonnegative $v$ covectors, since the entries before restriction are $\tau(M-A)\psi'(v)\ge0$. Therefore on stalks its directed map from $h$ to zero is the one induced by the comparison of second objects. Indeed the last-slice map from the constant family is the identity and interval evaluation is natural. With $u=t-Mh$ this is the first arrow of the directed chain in §5. The right-germ identification is natural for these full maps by [the right-germ calculation](germ.md) and L241 §2.

## 7. The slope contradiction

List the functions in (5) by kind $i$ and take a subsequence of fixed list sizes and simultaneous uniform convergence as in L238 §6. The list of limits is finite. At every $s\in N$ at least one of its values lies between $L(s)$ and $U(s)$. Along a subsequence of the specified $s_j\to r$ one such function recurs. By continuity its value at $r$ is $t_*$, so near $r$ it is interior to $T$ and its negative secant slopes belong to one fixed $I_i$. Along the sequence the two bounding functions force those slopes from $r$ to tend to $p$, which is in neither interval. This contradiction proves the claim.
