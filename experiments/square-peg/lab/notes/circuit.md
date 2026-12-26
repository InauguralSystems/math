# A64 · A square from a circuit of comparison points

Status: Proof draft

Let $p$ be a positive Jordan traversal of period one with trace $\Gamma$, bounded domain $\Omega$ and unbounded domain $E$. A **circuit** consists of continuous closed paths $U,P,Q$ with $U=p(f)$ for a circle map $f$ of nonzero degree, and $P$ in $\Omega$. The point $U$ can reverse direction or pause. For one fixed sign $\sigma=1$ or $-1$ require one row throughout.
$$
\begin{array}{c|c|c}
 & \text{identity}&\text{location}\\\hline
 \text{inside}&U=P+\sigma i(Q-P)&Q\in\Omega\\
 \text{quarter turn}&Q=U+\sigma i(P-U)&Q\in E\\
 \text{diagonal}&Q=P+\sigma i(P-U)&Q\in E
\end{array}                                                     \tag{1}
$$

**Theorem.** Any such circuit forces a positive cyclic inscribed square on the distinguished lift of [A56](fiber.md).

There is a quantitative bound. Set $\eta>0$ equal to the least distance from either comparison point $P,Q$ to $\Gamma$ over the circuit. Choose $0<\tau<1/3$ so that the image of every arc of parameter length at most $\tau$ has diameter strictly below $\eta$. Then one can require side at least
$$
        \frac{1}{\sqrt2}\min_{\operatorname{dist}_{S^1}(s,t)\ge\tau}
                           |p(s)-p(t)|>0.                           \tag{2}
$$
Also every Jordan traversal at uniform distance strictly less than $\eta/2$ from $p$ inherits the circuit after translating the comparison points. This allows arbitrarily irregular perturbations.

## 1. An integer that isolates a gap

Use the unit model $A=0,B=1,C=1+i,D=i$ of [A60](orders.md), with $A,B,D$ on the boundary in this chronological order. Write $x,y,z$ for the successive gaps. Select triangles with the mark of [A55](marked.md) and the preferred outward count $k_1=1$ on the suffix $BD$ as in A56. We call these selected contacts.

First suppose there is no distinguished square. The selection is open and closed among triangles. By A56 §4 the contact degree for gap $z$ is odd, and so is that for $x$ by reflection and reversal as in [A58 §3](chambers.md). The latter correspondence preserves the preferred outward count even if some other lift hits $C$, since only the identity probe is tested. The degrees can be computed over the integers in the signs of A60. The mod-two conclusion means each integer is nonzero.

Rotate the chronological list $A,B,D$ to place the vertex identified with $U$ first. Call this list $U,V,X$, with corresponding forward times $u<v<t<u+1$. Thus $V-U=\lambda(X-U)$ for a fixed complex $\lambda$. For points $L,R$ away from the curve with $R-U=\lambda(L-U)$ use [A63](transfer.md) to form the integer
$$
         b=\frac{\Delta_R(u,v)-\Delta_L(u,t)}{2\pi},
$$
where $\Delta$ is the continuous change in direction along the indicated boundary arc about its subscript. The phases match by the two affine equations. Write $r,l$ for the inside indicators of $R,L$. At the three ends, according as $UV,VX,XU$ tends to a full lap, the values are respectively
$$
                       r-l,\qquad -l,\qquad 0.                      \tag{3}
$$
Indeed the short arcs have vanishing argument increments in the limit, and the complete ones give $2\pi$ times the corresponding indicator.

Here is the substitution for each row of (1), in physical coordinates. The last column is the unique gap distinguished by (3).
$$
\begin{array}{c|r|c|c|c|c}
 &\sigma&UVX&\lambda&(R,L)&\text{gap}\\\hline
 \text{inside}&+&DAB&(1-i)/2&(P,Q)&x\\
 &-&BDA&1-i&(Q,P)&z\\
 \text{quarter turn}&+&ABD&-i&(P,Q)&x\\
 &-&ABD&-i&(Q,P)&z\\
 \text{diagonal}&+&DAB&(1-i)/2&(P,Q)&z\\
 &-&BDA&1-i&(Q,P)&x
\end{array}                                                        \tag{4}
$$
For example the first row gives $R-U=(1-i)(L-U)/2$, and $b$ is $-1$ at the opposite end $AB$ and zero at the other two. In all rows the isolated end has nonzero degree.

## 2. Pulling back along the circuit

Use the triangle domain in coordinates $u$ and the three gaps of sum one. Replace $u$ by $f(w)$ where $w$ goes once around the circuit. The auxiliary points $P(w),Q(w)$ now vary continuously on this domain. No inverse for $f$ is needed.

On a fixed gap face the signed degree of the selected contacts is multiplied by $\deg f$. Indeed in the coordinates $u$ and one remaining gap, with the remaining time determined by cyclic order, the pullback is the product of $f$ with the identity. Homotope $f$ to a standard covering of its signed degree for this calculation **before** imposing the integer $b$. The selected triangles remain isolated throughout by compactness. A covering multiplies each local degree by its sheet count with orientation. This argument is valid for every nonzero winding, including even ones.

Now truncate all three gaps at $1-\epsilon$ as in A60 §2. On the pulled-back selected set the extra integer $b$ is locally constant. For small $\epsilon$ the three end faces have the values (3). Keep only the value distinguishing the final column of (4). Its end degrees sum to zero by the boundary-degree argument of A60. Two faces are empty and the third has nonzero degree, a contradiction.

## 3. Size and perturbation

Suppose every distinguished square has all pairwise parameter separations strictly below $\tau$. Then each has all four times in a single interval shorter than $\tau$, as in [A59 §3](shells.md). In particular no triangle obtained by deleting a vertex of such a square occurs where all three gaps are at most $1-\tau$. Thus the selection on this truncation is still open and closed. On the gap faces $x=1-\tau$ and $z=1-\tau$ its degree is still odd. Indeed A59 §3 gives this degree for the forward $AD$ span $\tau$, and reflection and reversal give it for $x$. This uses only absence of distinguished squares in the intervening band.

The exact values (3) already hold at $\epsilon=\tau$. On each short arc the vectors from either observer to the curve lie in an open half-plane since that arc has diameter below $\eta$. Its argument increment therefore has absolute value less than $\pi$. For an almost complete arc subtract the omitted short increment from the complete one. In the difference defining $b$ the error from (3) is strictly below one turn, hence zero by integrality. Section 2 now gives the same contradiction on this truncation. Two square times must be separated by at least $\tau$, proving (2).

For a traversal $p'$ with $\|p'-p\|_\infty<\eta/2$, put $U'=p'(f)$ and add $U'-U$ to both comparison points. Equation (1) is unchanged. During straight interpolation the moving observers stay off the moving trace, so the winding numbers deciding their locations are unchanged. Thus $p'$ has the required circuit, with positive clearance.

## 4. Examples and scope

One sufficient test uses any two open convex sets $G,H\subset\Omega$. If
$$
               \Gamma\subset (1-\sigma i)G+\sigma i H
$$
then the inside row holds with $f$ the identity. At each parameter pick a representation by $P\in G,Q\in H$. Locally keep $Q$ fixed and solve for $P$, using openness. Combine a finite cover of these choices by a partition of unity. Convexity keeps the combined points in the two sets, and the affine equations persist. For an open disk of radius $a$ in $\Omega$ take both sets equal to this disk. The sum on the right is the concentric open disk of radius $(1+\sqrt2)a$. See also [A6](directional.md) for a different result about squares surrounding a hole.

The [polygon tool](../CIRCUIT.md) allows disconnected sets of choices over a given boundary point. It constructs an exact circuit for the polygon
$$
       (0,0),\ (8,0),\ (8,6),\ (5,3),\ (0,6).
$$
The inside circuit for $\sigma=-1$ has clearance $9/28$. Thus uniform perturbations strictly below $9/56$ in the same clock are covered without any bound on oscillation. The other sign fails that test. On the triangle $(0,0),(3,0),(0,3)$ all six tests fail. A circuit is sufficient for existence, and the proof gives no reason that every curve should have one.
