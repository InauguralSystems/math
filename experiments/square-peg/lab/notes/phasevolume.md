# A117 · A degree that needs no observer

Status: Proof draft

Four distances to the same curve give three independent fractions. A lifted angle supplies the fourth coordinate. This gives an integer in the space of **all planar squares**, without marking a point of the interior. Under square exclusion its value is independent of the exterior angular coordinate used to compute it.

The construction and evaluation at an allowed gap use no square-existence theorem or odd-winding result. Only §5 uses [A81](route.md) to identify the open comparison.

## 1. An exterior angle and two integers

Write $\Gamma$ for a positively traversed Jordan curve, $\Omega$ for its interior, $K=\overline\Omega$, $E$ for its open exterior. Use geometric counterclockwise order $X,Y,H,R$ and coordinates
$$
         X,\ z\in\mathbb C,\qquad Y=X+z,\quad R=X+iz,\quad H=Y+iz.
$$
Take $z\ne0$ and the closed sign conditions
$$
             X,R\in\overline E,\qquad Y,H\in K .
$$
Every placement lies in a bounded set since $|z|=|Y-H|\le\operatorname{diam}\Gamma$.

Take any continuous map $\alpha:\overline E\to S^1$ of degree one along $\Gamma$. For instance transfer the boundary clock through an exterior Jordan chart and extend radially. For $P\in\overline E$, $Z\in K$, $P\ne Z$ use a continuous real lift
$$
                  A(P,Z)=\arg((Z-P)/\alpha(P)).
$$
To see existence, deform the target through a disk chart to the chart center. Except at the initial instant all targets are strictly inside. At the end both angular maps have degree one on the exterior annulus, so their quotient has a lift. Lift back by the homotopy. The pair domain is connected, so the additive choice cancels in differences.

Let $e_P(B,C)$ be $A(P,C)-A(P,B)$ minus the principal angle from $B-P$ to $C-P$, divided by $2\pi$. None of the direction pairs below is opposite. Define
$$
 \begin{aligned}
       T&=\frac{A(R,Y)-A(X,Y)+\pi/4}{2\pi},\\
       j&=e_R(Y,H),\qquad c=e_X(Y,H).
 \end{aligned}                                                     \tag{1}
$$
Here $j,c$ are locally constant integers independent of $\alpha$. Replacing $Y$ by $H$ in $T$ adds $j-c$ since both angles from $Y$ to $H$ equal $\pi/4$. Since $(Y-R)/(Y-X)=1-i$,
$$
                       e^{2\pi iT}=\alpha(X)/\alpha(R).
$$
In particular the distance of $T$ to the integers tends uniformly to zero at collapse. The lift itself need not stay bounded.

## 2. A signed integer and its volume formula

Let $\delta$ be signed distance to $\Gamma$, positive inside. Put
$$
 (u,v,h,w)=(-\delta(X),\delta(Y),\delta(H),-\delta(R)),\quad
 s=u+v+h+w,\qquad \xi=(u,v,h,w)/s .
$$
Use the open simplex $\Delta$ of positive fractions summing to one, oriented by its first three coordinates. Fix $0<q<1$. The only exclusion for this definition is
$$
 \alpha(X)/\alpha(R)\ne e^{2\pi i q}
              \quad\text{on every inscribed square}.                \tag{2}
$$
For each triple $(n,j,c)$ of integers take the degree on strict placements with the indicated $j,c$,
$$
 d_{n,j,c}(\alpha,q)=
       \deg\big((\xi_1,\xi_2,\xi_3,T),\ (\eta_1,\eta_2,\eta_3,n+q)\big),
           \qquad \eta\in\Delta .                                   \tag{3}
$$
The domain order is $(X_1,X_2,z_1,z_2)$. There is no division by the number of ways to label a square.

Even on the closed sign region, fixing the phase modulo one near $q$ separates the placements from collapse. Condition (2) and compactness then bound $s$ away from zero. This gives properness over compact target subsets, constancy in $\eta$ and local constancy in $q$. Only finitely many triples contribute at a fixed allowed $q$.

If the curve has no inscribed square at all, $q$ can range over $(0,1)$ and $\alpha$ can vary over **all** degree-one choices. The quotient of any two choices has a continuous real argument on the closed exterior. Interpolating this argument gives a homotopy with (1) continuous throughout, including its real sheet. The compactness argument is uniform along the homotopy. Hence each $d_{n,j,c}$ is intrinsic to the curve.

Take $\alpha$ smooth on $E$, a smooth weight $F$ compactly supported in $\Delta$ and a smooth weight $G$ supported in a compact subinterval of allowed $q$ values containing the chosen $q$. Then
$$
 \int_{\text{strict }j,c} F(\xi)G(T-n)
       \det D_{X,z}(\xi_1,\xi_2,\xi_3,T)\,d^2X\,d^2z
            =d_{n,j,c}(\alpha,q)\int_\Delta F\int_0^1 G .           \tag{4}
$$
Only the angular differential of $\alpha$ enters the last Jacobian row,
$$
               2\pi\,dT=d\arg\alpha(X)-d\arg\alpha(R).
$$
A smooth choice is supplied by a conformal exterior chart. On the isolated compact support all coordinates are locally Lipschitz. The signed area formula gives (4). Indeed nondifferentiability and singular derivative points have null image there, and each regular preimage is isolated with degree the sign of the determinant. Smoothness on the trace is unnecessary.

## 3. Reading the phase on a chord

Choose the clock map satisfying $\alpha(p(r))=e^{2\pi ir}$ for a positive period-one traversal $p$. Take $R=p(r)$ and $X=p(r+q)$ on the boundary. For $Z=Y,H$ let $k_Z$ be the winding about $Z$ of the forward arc from $R$ to $X$ closed by the straight return, using its limit from the interior for a boundary target. Then
$$
                T=q-k_Y,\qquad T+j-c=q-k_H .                       \tag{5}
$$
In fact along the arc with $Z$ interior the change of argument of $Z-P$ as $P$ moves is
$$
                 A(X,Z)-A(R,Z)+2\pi q.
$$
The straight return contributes $-\pi/4$ for either completed corner. For $Z$ on the boundary the straight return misses it. Move it slightly into the interior and pass to the limit, using continuity at both endpoints. In particular the inward winding is well defined.

An equivalent local test at either completed corner is
$$
                 k_Z=e_R(Z,X)+e_X(R,Z).                            \tag{6}
$$
To verify it, the lift difference $A(R,X)-A(X,R)$ equals $2\pi q-\pi$. This holds modulo $2\pi$ from the opposite rays. The integer ambiguity is constant on the connected ordered chord cylinder and is its own negative on reversing the pair. Substitution of the two principal angles gives (6).

## 4. Signed counts on two faces

For the clock choice, (2) excludes exactly inscribed squares at the specified forward gap $RX$. Evaluate (3) at the vertex $h/s=1$ by extending across the other three zeros. This gives $R,X,Y$ on the curve and $H$ inside. The result is the entry count of $Y$ as $r$ increases at gap $q$, with the labels
$$
                    (n,j,c)=(-k_Y,e_R(Y,H),e_X(Y,H)).
$$
At $v/s=1$ we get $R,X,H$ on the curve and $Y$ inside. The result is **minus** the entry count of $H$, with the very same label formula. Thus a single permitted gap already gives equality of the two signed tables.

Here are the orientation and isolation details. Near each compact vertex fiber the surviving positive coordinate stays positive, and the other three signed coordinates can be used across zero. Extend the real lift and the integer selectors on an isolating neighborhood, agreeing on the closed sign set. This is possible by continuous extension and separation of the finitely many labels. On pairs with $R,X$ both on the curve require the extended $T$ to equal the forward gap plus $n$. These prescriptions agree on their intersection near the selected fiber by (5). For nearby interior targets all roots have the required strict signs, and all selected roots must approach that fiber by compactness. At zero remove the positive normalization by $s$.

The change of variables from $(X,z)$ to $(R,X)$ has positive determinant one. Use collar coordinates $(r,\nu_R,x,\nu_X)$, each positive clock followed by an inward coordinate in a Jordan chart. At the first vertex, replacing the first three output fractions by $u/s,v/s,w/s$ changes sign once. Eliminating $u,w$ in rows one and three against columns four and two changes sign once more. The remaining degree is that of $(v,T)$ on $(r,x)$. At the second vertex the first three fractions become $u/s,h/s,w/s$ with positive sign, so the remaining degree is minus that of $(h,T)$. These eliminations use only homotopy of signed distance to the inward chart coordinate at its zero. Finally $(r,x)$ changes to starting time and gap with positive sign. The last row eliminates the gap. These degree arguments apply also to nonisolated contacts.

## 5. What remains of the parity question

Suppose no inscribed square exists in any order. Write $d_0=d_{0,0,0}$, and let $d_*$ be the sum over all other triples. Then
$$
                       d_0\equiv S,\qquad d_*\equiv D\pmod2.        \tag{7}
$$
Indeed, in the $Y$ count, put $a=e_R(Y,X)$ and $b=e_X(R,Y)$. Thus $n=-a-b$. Being good at $R$ means $a=j=0$, and being good at $X$ means $b=c=0$, since the three rays at either corner occupy a right angle geometrically.

Move the prescribed gap loop to the support loop of [A81 §1](route.md), keeping the labels. All four integers are locally constant on the compact selected contact set throughout the deformation. The side $RX$ now plays the role $UP$ in A81. At least one endpoint is supported and hence good. Thus $a+b=j=c=0$ forces both endpoints good. The reverse implication is immediate. This proves the first identification, and A81 §2 identifies the remaining side count with $D$.

For comparison choose instead $\alpha(P)=(P-O)/|P-O|$ for an arbitrary interior $O$, and $q=1/2$. Then $T\equiv1/2$ modulo one requires exactly $O\in(X,R)$. Substituting this collinearity in (1) gives
$$
           T=1/2+e_R(O,Y)+e_X(Y,O).
$$
The sign agrees with [A116](fourdepth.md). Write $X=O-it z+\lambda z$ near a hit. The coordinate order $(z_1,z_2,t,\lambda)$ is positive since $\det(-iz,z)=|z|^2$. At $\lambda=0$ the derivative of $2\pi T$ in $\lambda$ is $1/t+1/(1-t)>0$. The last row eliminates $\lambda$ with positive sign. Thus the observer recovers a grouping of (3). The preceding proof of (7) does not use that evaluation.

A81 gives odd total degree under its hypothesis. An independent proof that the principal and remaining volumes in (4), with unit-mass weights, agree modulo two would finish the argument. That equality is open. The [exact test](../PHASEVOLUME.md) checks both vertex tables on polygons, which can have inscribed squares at other gaps.
