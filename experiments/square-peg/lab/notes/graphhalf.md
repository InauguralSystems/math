# A graph point missing from every square gives a strict half-area bound

Status: Proof draft

## 1. Statement

Let $\Gamma$ be a null Jordan curve of enclosed area $\pi$. If the Asano–Ike action $a=a(\pi/2,\Gamma)$ of [L234](selector.md) equals $\pi/2$, then **every point in the interior of every continuous graph patch** is a vertex of a positive square. Here graph means in some orthonormal coordinates, with no Lipschitz bound.

Consequently a hypothetical square-free curve with even one graph patch has $a<\pi/2$. Such a curve is automatically null by the translation argument for positive-area traces. In [L252](tworectangles.md) the two actions are then separated by a fixed positive distance at all sufficiently small positive diameters above the largest square of each late polygon. No exceptional diameters need to be omitted there.

The main issue is the choice of area chart. A chart taking the circle to a smooth curve can have enormous lift increments at points arbitrarily close to that curve. We arrange local control at the prescribed graph point before using the support assertion of [L251](twosided.md).

## 2. Flattening one patch

Center positively oriented orthonormal coordinates at the prescribed point $P$, where $\Gamma$ is locally $y=g(x)$ with $g(0)=0$. In a small box meeting only that patch, flatten a shorter subarc by a vertical shear of offset $-g(x)$. Here and below we may shrink the working neighborhood of $P$. Extend this offset continuously with compact support in the horizontal variable. We use only continuity of the offset.

Write $S$ for the global shear. Choose a smooth compact Hamiltonian map $D$ translating a neighborhood of $P$ horizontally so far that $D^{-1}$ takes that neighborhood outside the $x$ support of the shear. The commutator $S D S^{-1}D^{-1}$ equals $S$ on this neighborhood, is area preserving, and has compact support. Approximate the shear by smooth vertical shears of uniformly bounded support in $x$ and uniformly convergent offsets. Their commutators are smooth compact Hamiltonian diffeomorphisms with support in a common compact, converging with their inverses. The symmetric contact increments converge uniformly on compact sets, also for inverses. Indeed the increment of a smooth shear is a primitive of its offset up to sign and the endpoint gauge correction, by L234 §5. Use the paths of shears with offsets multiplied by time for this computation. Constants cancel in the commutator, and the sum of the four increments vanishes on the far exterior, giving the compact normalization.

Denote the resulting flattening map by $A$. The flattened trace $A\Gamma$ is still null and has area $\pi$. This follows for the shear directly by Fubini and for its compositions by preservation of planar measure.

## 3. A chart whose rough part is the identity near the point

Write $\Gamma'=A\Gamma$. There is a smooth closed topological disk $D_0$ missing a neighborhood of $P$ such that $\Gamma'$ meets its boundary transversely at just two points on the straight patch. The part outside is the short straight segment through $P$. To construct it take a small box around this segment in the straight coordinate neighborhood, then connect the box through the exterior of $\Gamma'$ to the outside of a large disk by a narrow tube. Use a simple smooth path starting normally from the exterior side of the box and truncate it at the large circle. Such a path exists by connectedness of the exterior and loop erasure, taking the box small after choosing the initial access segment. Remove the box and tube from the large disk and round the corners away from the two crossings. This gives $D_0$.

Inside $D_0$ the remaining arc separates two pieces of positive area. Replace it by a smooth crosscut coinciding near the endpoints with the straight pieces and separating the same two areas. For example take smooth crosscuts close to the two respective boundary arcs of $D_0$, with sufficiently short common straight ends. Their areas on the specified side bracket the desired value. Join them by a smooth isotopy of proper embedded arcs relative to the ends in a disk and use continuity of area. The isotopy follows from smooth disk extension on the two sides and path connectedness of the diffeomorphisms of the disk fixed near its boundary, or by using disjoint crosscuts between the two boundary collars. The resulting smooth closed curve $C$ has area $\pi$.

There is an area-preserving homeomorphism $\psi$ supported in $D_0$ taking this smooth curve to $\Gamma'$. First match the crosscuts by disk extension on both sides with a common boundary parametrization and identity on the outer boundary. Use the relative Oxtoby–Ulam theorem on each closed side to correct the two measures, fixing its boundary. The measures have equal total masses, no atoms, full support and zero boundary mass, since both crosscuts are null. This is the same planar area-chart argument used by Asano and Ike [p. 28](https://arxiv.org/pdf/2412.21057v5).

We need smooth approximants **identically the identity near $P$**. Here is a way to avoid a relative smoothing assumption. Match $D_0$ with a round disk by a smooth area-preserving diffeomorphism of the plane. Use smooth disk extension with equal areas, then the relative area correction on both sides, as in [L223 §4](localenergy.md) (the primitive of the area difference has zero boundary integral and can be made zero on tangent vectors there). In the round coordinates translate the disk far away along the ray going away from the image of $P$. Cut off on the swept compact set, missing a neighborhood of that image. Pull back to get a compact Hamiltonian map $\chi$ fixing a neighborhood of $P$, with $\chi(D_0)$ disjoint from both $D_0$ and $C$.

Now $\Psi=\psi\chi\psi^{-1}\chi^{-1}$ agrees with $\psi$ on $C$ since the second factor $\chi\psi^{-1}\chi^{-1}$ is supported off $C$. Use any smooth Hamiltonian approximations $\psi_j$ converging to $\psi$ with inverses as in AI p. 28. In the commutators $\Psi_j$ the supports lie in
$$
              \operatorname{supp}\chi\ \cup\
                                  \psi_j(\operatorname{supp}\chi).
$$
This union misses a fixed neighborhood of $P$ for all late $j$, since $\psi$ fixes $P$. The commutators converge uniformly with inverses to $\Psi$. Their real contact increments are constant on a common small disk about $P$, since the maps there are the identity. The constants need not be estimated.

Take a smooth area chart $M$ from the unit circle to $C$. Then
$$
           \phi=A^{-1}\Psi M,\qquad \phi_j=A_j^{-1}\Psi_j M
$$
give a chart to $\Gamma$ and smooth approximating charts. Write $q=\phi^{-1}(P)$. On a neighborhood of $q$ the real increments of $\phi_j$ converge uniformly after subtracting a constant depending on $j$. In particular their oscillation on any sequence of sets shrinking to $q$ tends to zero. This follows from §2, the fixed smooth $M$ and the constant increments just proved.

## 4. Restricting the product

At $E=F$, $G=RF$ the two levels of L251 are both $a$. We may use the chart of §3. Indeed AI Proposition 5.1 identifies the product objects up to common translation. The nonzero degree-one generator of the endomorphisms is unique over $\mathbb F_2$ and the rotation continuation is natural, so the reference and its levels are preserved.

Assume $2a=\pi$. By L251 the support test (2) there must meet the circle $\{q\}\times S^1$. For any point of that intersection use the upper microsupport limit of the conjugated smooth models. As in [L236 §3](realdiam.md), the limiting spatial input and output pairs are on $\Gamma$ and related by the quarter turn, with the first output $P$. If there is no positive square through $P$, all four coordinates must therefore equal $P$ in physical space, hence $q$ in the model.

Let $i_j$ be the two circle inputs and $e_j$ the two model outputs **after conjugating back** along such a subsequence. The latter need not yet lie on the circle. All four coordinates tend to $q$. In the symmetric gauge of [L234 §5](selector.md) the quarter turn itself adds zero. Writing $b_j$ for the chart increment on one plane, the output lift before level translation equals the circle input lift plus
$$
           b_j(i_{j,1})+b_j(i_{j,2})-b_j(e_{j,1})-b_j(e_{j,2}).
$$
The correction tends to zero by §3. The circle input lift tends modulo $\pi$ to the unique circle lift over $(q,q)$. This cannot give a match after translation by $-\pi/2$. The contradiction proves the claim.

In particular at equality all graph points, if any, must participate. The argument gives no assertion about a clock where there is no local graph in any frame.
