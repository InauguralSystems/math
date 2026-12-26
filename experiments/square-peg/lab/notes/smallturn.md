# A118 · The degree at every small side length

Status: Proof draft

[A117](phasevolume.md) defines a degree by three distance fractions and an exterior angle. Here we remove the angular coordinate from the calculation as well. At **one sufficiently small fixed side length**, use three signed distance equations and a local winding. The first moment of the signed counts recovers the full integer. Differences of neighboring angle counts explain why.

## 1. Fixed length and a local winding

Keep A117's square $X,Y=X+z,H=Y+iz,R=X+iz$, exterior $X,R$, interior $Y,H$, allowing boundary contacts. Recall
$$
 (u,v,h,w)=(-\delta(X),\delta(Y),\delta(H),-\delta(R)),\qquad
 \xi=(u,v,h,w)/(u+v+h+w)
$$
with $\delta$ positive inside. Write $j=e_R(Y,H)$ and $c=e_X(Y,H)$ as in A117. Assume first that there is no inscribed square in any order.

Fix $|z|=\ell$ and use coordinates $(X_1,X_2,\theta)$ where $z=\ell e^{i\theta}$. For sufficiently small $\ell$ take a short path in the closed exterior from $X$ to $R$, with open part strictly exterior. Close it by the straight segment from $R$ to $X$. Let $N$ be its winding about $Y$.

Here short means that the diameters tend uniformly to zero with $\ell$. Such paths exist by a closed exterior chart on the sphere. The endpoints come within $\ell$ of the boundary by the sign tests. Near the chart boundary join their images by paths in a thin collar, going slightly outward, following a short angular arc, then returning. Uniform continuity gives the assertion in the plane. Any two such choices give the same integer for all sufficiently small lengths. Indeed their difference is a loop in a small ball missing some point of the interior, and has constant winding on the connected interior. At a boundary target take the inward limit. The chosen paths and the return avoid $Y$.

Equivalently $N$ is the nearest integer to the real coordinate $T$ of A117 for **any fixed exterior chart angle** $\alpha$, once the length is sufficiently small for that choice. The argument of $\alpha$ changes by $o(1)$ along the short path. The change of argument about $Y$ along that path is $A(R,Y)-A(X,Y)$ plus this error. The straight return adds $\pi/4$. Thus $N=T+o(1)$, uniformly. This also proves local constancy and gives winding $N+j-c$ about $H$.

## 2. The difference formula

Let $C_{m,j,c}(\ell)$ be the degree of $(\xi_1,\xi_2,\xi_3)$ at any interior simplex target, restricted to the readings $(N,j,c)=(m,j,c)$ at length $\ell$. Compactness and the sign tests give isolation and independence of the target. For every sufficiently small $\ell$ and all integer labels simultaneously,
$$
     \boxed{\quad C_{m,j,c}(\ell)=d_{m-1,j,c}-d_{m,j,c}.\quad}       \tag{1}
$$
In particular this exact integer is independent of $\ell$ in that range.

**Proof.** Retain the desired $j,c$ and fix an interior simplex target. In the four variables of A117 restrict to
$$
           |z|\ge\ell,\qquad m-1/2\le T\le m+1/2 .
$$
All target roots in this region lie in a compact subset of the strict sign region. At $|z|=\ell$ the phase avoids both cut values. Take $\ell$ small enough that this avoidance holds for **all** lengths at most $\ell$. Thus the two phase faces retain all their degree.

Orient the one-dimensional inverse image of the simplex target by taking the three distance outputs first and then the curve parameter. This can always be done after a small smooth perturbation of the fraction map and of $T$ near the compact selected set. Make the fraction map transverse also on the size face and the two phase cuts regular on its inverse image. The corner exclusions and isolations persist by compactness, so the oriented counts on the three faces give the original degrees.

The change of the indicator of the open phase interval along these curves, with only the length cutoff imposed, counts the lower phase crossings positively and the upper ones negatively. The resulting sum is $d_{m-1,j,c}-d_{m,j,c}$. It equals the number of final ends inside the interval minus the initial ones. Equivalently this is the negative of the degree with $|z|$ as last output at the size cut and $T$ in the interval. Indeed a positive derivative of $|z|$ gives an initial end. The domain coordinates $(X_1,X_2,|z|,\theta)$ are positive, and deleting row four and column three gives a negative cofactor sign. The two minus signs cancel, giving (1). One can work in a slightly wider phase interval in this argument, so no regularity or isolation of remote parts of the inverse image is required.

All sums are finite. Summing (1) and taking its first moment gives
$$
       \sum_m C_{m,j,c}=0,\qquad
       \sum_m m\,C_{m,j,c}=\sum_n d_{n,j,c}.                        \tag{2}
$$
In fact $d_{n,j,c}=\sum_{m>n}C_{m,j,c}$. In particular
$$
        S\equiv\sum_{m>0} C_{m,0,0},\qquad
        S+D\equiv\sum_{m,j,c} m\,C_{m,j,c}\pmod2.                  \tag{3}
$$
The identification uses A117 §5. No observer occurs in (1)–(3).

## 3. Two geometric consequences

For each nonzero $C_{m,j,c}$ the same length realizes **all** positive four-distance ratios with those labels. It also realizes every point of the closed simplex by compactness. In particular we may put $Y,H$ on the boundary, $X,R$ strictly exterior, and prescribe any positive ratio of the two exterior distances. The short exterior path has respective windings $m$ and $m+j-c$ about the two boundary points.

If $S$ is odd, a fixed positive $m$ works with $j=c=0$ for every sufficiently small length. Both windings must then equal the same positive integer. Even without knowing which parity is odd, the moment in (3) is odd by A81. Hence some fixed **odd** $m$ occurs at every sufficiently small length, and the same pair $j,c$ also has a nonzero count at some even $m$ by the first equality of (2).

For a direct calculation of $C$ take the vertex $w/s=1$, $s=u+v+h+w$. Then $X,Y,H$ are on the boundary and $R$ is strictly outside. Extend across zero as in A117 §4. The count is the degree of
$$
             (-\delta(X),\delta(Y),\delta(H))
                 \quad\text{in }(X_1,X_2,\theta).                  \tag{4}
$$
To compute $N$ here, go from $R$ toward $X$ until first meeting the curve at $L$. Take the shorter **clock** arc from $X$ to $L$ and close by the straight return. Its winding at $Y$ from the inside gives $N$ at sufficiently small lengths. Use zero if $L=X$. Indeed $L$ approaches $X$ uniformly, so the short arc shrinks by the Jordan homeomorphism. Follow it by $L$ to $R$ and then $R$ to $X$. The last two pieces cancel beyond $L$. The arc can be pushed slightly outward in the exterior chart for the winding calculation, or one can calculate first at interior targets near $Y$. The formula for $H$ is identical. At a particular finite length a short clock arc need not yet be local in the plane.

## 4. A finite-scale certificate of a larger square

A different calibration gives an explicit size test on any Jordan curve. Choose an interior point $O$ of depth $b=\operatorname{dist}(O,\Gamma)$ and take $0<\ell<2b$. If a square of side $\ell$ is already inscribed, the desired size conclusion holds. Otherwise compute (4) with the following integer in place of the short-arc winding.

Take a path in the closed interior from $O$ to $Y$ avoiding $X$. Let $N_O$ be its signed crossing number with the segment $X\to R$, with sign given by the determinant of path direction followed by $R-X$. This is independent of the path by homotopy in the punctured disk. In the continuous case take the intersection degree, or equivalently track the argument of $(Z-R)/(Z-X)$ along the path. Neither endpoint is on the segment. In particular $O$ cannot lie between two exterior or boundary points less than $2b$ apart.

Sum (4) weighted by $N_O$ over all readings, calling the result $M_O(\ell)$. Then
$$
  \boxed{\quad M_O(\ell)\ \text{even}\quad\Longrightarrow\quad
      \text{an inscribed square has side at least }\min(\ell,\sqrt2\, b).\quad}    \tag{5}
$$
This statement makes no assumption on shorter squares.

**Proof.** Suppose no square has side at least $\ell$. Use $\alpha(P)=(P-O)/|P-O|$. At all lengths up to $\ell$, phase half-integers are impossible by the $2b$ bound. On (4) the nearest integer to $T$ is exactly $N_O$. Indeed the principal argument of $(Z-R)/(Z-X)$ starts in $(-\pi,\pi)$ and ends at $-\pi/4$. Its lift starting on the principal branch ends at $-\pi/4+2\pi N_O$, by the orientation of the cut $XR$. Substitution in A117 (1) proves the claim.

The proof of (1) now applies on $|z|\ge\ell$ since that region contains no inscribed squares. Both half-integer faces still retain their full degree. Thus $M_O(\ell)$ equals the total A117 degree at phase $1/2$ modulo one, summed over real sheets and angle classes.

Compute this total modulo two at $v/s=1$. Eliminating the half-integer phase as in A117 §5 places $O$ on the open side $XR$. The other equations put $X,R,H$ on the curve and $Y$ inside. With directed side $R\to X$ this is exactly the edge degree of [L13](../../../../lemmas/topology/L13-filled-square-parity.md). Its hypothesis of no square edge through $O$ follows from $\ell<2b$. By the filled-square parity identity there, an even edge degree forces an inscribed square whose convex hull contains $O$. Some vertex lies within one circumradius of $O$ by taking the nearer endpoint on each coordinate axis of the square. Thus the side is at least $\sqrt2\, b$. Together with the case of a square of side at least $\ell$ this proves (5).

The two calibration rules need not agree at a fixed length. For any fixed $O$ they do agree at all sufficiently small lengths by §1. The [exact polygon check](../SMALLTURN.md) reports both when a point is supplied. Proving that the moment must be even at some small length on every hypothetical square-free curve is still open.

## 5. Which squares change the table?

There is a signed check on an interval of lengths that may contain inscribed squares. Fix the calibration $\alpha$. Take $0<a<b'$ with no inscribed square of either endpoint length. Assume throughout the closed sign set in this band that $T$ avoids half-integers, including at inscribed squares. For instance this holds in the radial calibration when $b'<2b$, or for any fixed calibration in all sufficiently small bands. Take $N$ to be the nearest integer to $T$.

With each labelled inscribed square in the open band associate the local index of
$$
             (u,v,h,w)\quad\text{in coordinates }(X_1,X_2,z_1,z_2).
$$
For nonisolated squares take the degree on the whole compact class of fixed $(N,j,c)$. The signed identity is
$$
      C_{m,j,c}(a)-C_{m,j,c}(b')
            =\deg_{(m,j,c),\,a<|z|<b'}((u,v,h,w),0).               \tag{6}
$$
The four geometric labellings are retained. Rotating by one corner reverses the local sign because the four residuals undergo a four-cycle with an even number of sign changes, and the change of domain coordinates preserves orientation.

To verify (6), take a fixed positive simplex vector $\eta$. Replace zero on the right by $\epsilon\eta$ with $\epsilon>0$ sufficiently small. On these roots the signs are strict and the labels agree with their continuations from the zero set, by compact separation. The map from $(\xi_1,\xi_2,\xi_3,s)$ to $s\xi$ has determinant $s^3$. On the inverse image of the simplex target, oriented as in §2, the right side counts positive crossings minus negative crossings of $s=\epsilon$. Truncate below at $s=\epsilon/2$. The change in the indicator $s>\epsilon$ is its signed count at the ending length faces. All their target roots have $s>\epsilon$ by the endpoint hypothesis. The upper length contributes $-C(b')$ and the lower $+C(a)$ by the cofactor sign of §2. The truncation face contributes nothing. As before the calculation uses regular approximation on the compact selected region, with no assumption of isolated original roots.

In the radial calibration a labelled inscribed square gives a simple reading for the check. Let $k_O$ be the winding of the forward boundary arc $RX$ closed by its straight return about $O$, and $k_Y$ the inward winding at $Y$. Then $N=k_O-k_Y$. Indeed in A117 §3 the raw clock gap is replaced by the continuous change of radial argument along the arc in turns. Its nearest integer is $k_O$ because the straight return turns through strictly less than $\pi$ about $O$. This lets a polygon search check (6) independently of the two length slices.
