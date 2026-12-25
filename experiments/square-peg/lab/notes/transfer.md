# A63 · Transferring a contact degree between gaps

Status: Proof draft

This test uses the open Jordan domain $\Omega$ itself. We first consider arbitrary similar triangles. Take a positive Jordan traversal $p$ and three boundary points in chronological order
$$
                   U,\quad V,\quad X,\qquad V-U=\lambda(X-U),      \tag{1}
$$
where $\lambda$ is a fixed nonreal complex number. We use $u<v<x<u+1$ for the times on a real lift. The point $U$ can be the vertex kept off supports in [A61](supportarc.md). The arc $V\to X$ is opposite $U$.

## 1. Interior comparison pairs

Suppose the $U$-values under test stay in a fixed closed parameter interval $J$ of the curve. We also allow the whole circle with periodic choices of comparison points. Write $J$ also for the trace of this set. Suppose there are two continuous choices of actual interior points $L(U),R(U)$ on this interval with
$$
                  R(U)-U=\lambda(L(U)-U).                          \tag{2}
$$
In particular these are auxiliary interior points, with no requirement that they form an inscribed square. For a point $Y$ in the interior let $\Delta_Y(u,t)$ be the real argument increment along $p$ from $u$ to $t$ about $Y$. It is continuous for $u\le t\le u+1$ and has boundary values $0,2\pi$. Then
$$
           k=\frac{\Delta_{R(U)}(u,v)-\Delta_{L(U)}(u,x)}{2\pi}
                                                                        \tag{3}
$$
is a locally constant integer on the configurations. Indeed $V-R=\lambda(X-L)$ and $U-R=\lambda(U-L)$, so the phases match.

Call the three gaps $e_1=UV$, $e_2=VX$, $e_3=XU$. If $e_1\to1$ or $e_3\to1$, the two forward gaps from $U$ tend to the same limit, respectively $1$ and $0$, so $k=0$ sufficiently near either end. If $e_2\to1$ the gaps tend to $0,1$ and $k=-1$ sufficiently near that end. These assertions are uniform because (2) is compactly inside. If any gap tends to zero, (1) and injectivity force all three parameters together on the circle, so the only possible limiting gap vectors are the three corners just discussed.

Two consequences follow.

* A connected family spanning either incident gap spans **both** incident gaps. Indeed it has $k=0$, and as the first incident gap tends to zero the only possible large gap is the other incident one. A connected family spanning that opposite gap is itself impossible, since its ends would force $k=-1$ and $0$.
* On any relatively clopen contact class for which the usual gap degrees are defined and $U$ is confined to $J$, the integral degree at the opposite gap is zero and the two incident degrees sum to zero. Refine by $k$ and apply the oriented three-end sum as in [A60](orders.md). The class $k=-1$ can contribute only at the opposite end, hence not there either. The class $k=0$ can contribute only at the incident ends. This proof also works modulo two and with further clopen tests. No smoothness of the comparison points is needed.

One may take $R$ constant. The required affine identity and interior membership for $L$ are ensured by the condition
$$
                  z+(1-1/\lambda)J\subset\Omega                     \tag{4}
$$
for some $z$, where $\Omega$ is the bounded open Jordan domain. Namely put $L(U)=z+(1-1/\lambda)U$ and $R=\lambda z$. One must still check $R\in\Omega$. For a family spanning $e_3$ this check is automatic. If $R$ is exterior the same argument with the increment about this fixed exterior point gives the values $-1,-1,0$ at $e_1,e_2,e_3$ respectively, so it already forbids a family spanning $e_3$. The two possible choices of constant point lead to distinct tests below.

## 2. The two translation tests

Here are the precise versions without any assumption about the location of the fixed point $R$. The values of $k$ at the three ends when $R$ is exterior show that if $e_3$ spans, (4) forces $R\in\Omega$. Indeed $k=0$ at this end but its other two possible ends have $k=-1$. If $R$ lies on the boundary, slightly translate $z$ so that $R$ is exterior, preserving (4) by compactness. Consequently, whenever $e_3$ spans,
$$
     \lambda\{z:z+(1-1/\lambda)J\subset\Omega\}\subset\Omega.        \tag{5}
$$
If this set is nonempty, (2) holds, so both incident gaps span.

For $e_1$ spanning use instead $L$ constant and $R(U)=w+(1-\lambda)U$, $L=w/\lambda$. The same argument, now with $L$ exterior, gives the end values $1,0,0$. Thus
$$
     \lambda^{-1}\{w:w+(1-\lambda)J\subset\Omega\}\subset\Omega.     \tag{6}
$$
Nonemptiness again transfers the span to both incident gaps. These inclusions are for the stated ends separately. Without first transferring the span one must not interchange (5) and (6).

The analogous conclusions for a nonzero integral end degree follow by the same splitting by $k$. In particular if an opposite degree is nonzero and either incident degree in that class is nonzero, the corresponding set of translations in (5) or (6) must be **empty**. This last assertion also follows without connectedness by applying (2) to the whole class once a translation is found, after first using the nonzero incident degree to rule out an exterior fixed point.

## 3. Size and an inclusion for nonsupport arcs

Assume that the three points are vertices of a square whose entire convex hull lies in $K=\operatorname{conv}\Gamma$. Let $D=\operatorname{diam}\Gamma$ and $r$ be the inradius of $\Omega$. Suppose $U$ is never a supporting point on a spanning continuum for an incident gap. Its projection is in a single component of the open set of nonsupport times. Take $J$ to be that component with its two ends. Put $H=\operatorname{conv}J$, $d=\operatorname{diam}J$, and $\kappa=\sqrt2-1$.

If the incident gap is a **side**, its other endpoint $Y$ and $J$ together cover the trace after taking closures. Indeed the two moving endpoints together miss at most two points as in A55, and the curve has no isolated points. Write the square corner adjacent to $Y$ other than $U$ as $(1+\varepsilon i)Y-\varepsilon i U$ for a fixed $\varepsilon\in\{1,-1\}$. This point belongs to $K$. At a missing $Y$ in $J$ use the formal collapse $U=Y$. Taking closures and then convex hulls gives the Minkowski inclusion
$$
                (1+\varepsilon i)K\subset K+\varepsilon i H.         \tag{7}
$$
In particular $d\ge\kappa D$ by diameter. The perimeter of $H$ is at least $\kappa$ times the perimeter of $K$ by integrating widths. The full directional test (7) can be stronger.

If the incident gap is a **diagonal**, take it to be $XU$ by reversal and reflection if necessary. The point $V$ then gives $|\lambda|=|1-\lambda|=1/\sqrt2$, and $1-1/\lambda=\pm i$. If a translated quarter-turn of $J$ fits inside $\Omega$, (5) transfers the family to the side $UV$, and (7) follows. Otherwise $d\ge\sqrt3 r$ by the planar Jung inequality. A set of diameter $d$ fits in a closed disk of radius $d/\sqrt3$, and any disk of smaller radius than $r$ can be placed strictly inside $\Omega$.

Thus **every such unsupported-vertex family forces**
$$
                      d\ge \min\{\kappa D,\sqrt3 r\}.                \tag{8}
$$
The actual containment of a rotated $J$ in the Jordan interior and (7) are sharper than this scalar bound. None of these statements requires a rate of collapse.

## 4. Applying the transfer

For example, suppose a refined contact class as in [A62](insertions.md) contributes nonzero degree with a vertex $U$ forced off all supports. As there, let the missing corner be in the interior of $K$. A nonzero end degree and the end sum give a nonzero incident degree within one nonsupport component. Consequently its diameter is at least
$$
 \max\left\{\frac{D}{\sqrt{22+8\sqrt3}},
            \ \min\{(\sqrt2-1)D,\sqrt3r\}\right\}.                        \tag{9}
$$
This combines (8) and A61. Thus the conclusions of A61 and A62 hold also when **every** nonsupport component has diameter strictly below (9).

For a sharper case suppose $U$ is acute and the opposite and one incident degree are both nonzero. When $XU$ is the diagonal, $|\lambda|=|1-\lambda|=1/\sqrt2$. If the incident degree at $XU$ is nonzero, (5) has empty translation set and hence $d\ge\sqrt3r$. If the incident degree at $UV$ is nonzero, (6) has empty translation set and $d\ge\sqrt6r$, since the moving set now has diameter $d/\sqrt2$. For a right vertex the multipliers of $U$ in both moving paths have modulus $\sqrt2$, so the same argument gives $d\ge\sqrt{3/2}\,r$ in addition to the side bound.

The [translation checker](../TRANSFER.md) tests both constant-point choices on closed polygonal arcs. The tests are exact for these choices. A failed translation does not rule out continuous comparisons with both points moving. The included example has an arc that fails the fixed-$R$ test yet admits placements of the other type with $L$ inside and outside. These two placements alone exclude two end degrees, hence all three for any class satisfying the hypotheses. This says nothing about a class with nonisolated restrictions or one that loses its degree on passage through a square.
