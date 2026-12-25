# A103 · Paths of shapes from the square

Status: Proof draft

Take four distinct points $A,B,Y,Z$ in order on a positive Jordan traversal of period one. Use the gaps $a,b,c,d$, the sum $u=a+c$, the cyclic shift $J$ and the parallelogram equation $F=A+Y-B-Z=0$ of [A102](halfturn.md). Normalize by a direct similarity to
$$
                   (A,B,Y,Z)=(0,1,1+w,w).
$$
Then $w$ records both the ratio $|AZ|/|AB|$ and the angle from $AB$ to $AZ$. Positive parallelograms have $\Im w>0$. By a **shape arc** we mean a simple arc in the Riemann sphere from $i$ to one of $0,1,-1,\infty$, with open part in this half-plane. For instance the straight segment from $i$ to $1$ asks for the equation $\Re w+\Im w=1$ with both parts positive.

Fix an embedding deformation from the circle to the given traversal. A positive parallelogram has the **preferred lift** when the four points, normalized together and transported from the circle, give the same lift as going from the square through positive parallelograms. Section 1 specifies this test.

**Claim.** Suppose there is no positive cyclic square with the preferred lift. In particular one can assume there is no inscribed square at all. Then one connected component of ordered inscribed parallelograms has both properties below.

* At every $0<u<1$ its slice contains a compact connected subset meeting **every shape arc** at a point of the open arc with the preferred lift. The subset may also contain collinear or negatively oriented parallelograms.
* For each shape arc the component contains a connected family of preferred hits spanning $0<u<1$. For an arc ending at $1$ or $-1$, all three forward gaps from one fixed corner to its companions span $(0,1)$ on that family. For either of these two endpoints, the family can be chosen so that any one specified successive side meets every loop of winding one in the ordered chord cylinder.

The first assertion lets us prescribe the angle or the ratio exactly in a neighborhood of the square value on compact bands. Section 4 gives a continuation between two different ratios while confining the angle to one quadrant. Section 5 allows the shape arc to depend on the clocks.

## 1. Selecting entire four-point lifts

Let $\mathcal Q$ be the space of configurations of four distinct labeled points in the plane normalized by $A=0,B=1$. Use its universal cover based at the normalized square $Y=1+i,Z=i$. The positive cyclic circle configurations in $\mathcal Q$ form a contractible space. Choose the center on the perpendicular bisector of $[0,1]$ and two points in order on the positive arc from $1$ back to $0$. These give a real parameter and an open triangle of arc fractions.

Lift that circle locus starting at the square. Continue the lift along the embedding deformation at each ordered clock quadruple, normalizing at every stage. This gives a continuous **actual lift on the clock domain**. Cyclic relabeling followed by renormalization fixes the square, so it has a lift fixing the chosen basepoint. The actual lift is equivariant under this action, first on the connected circle locus and then by uniqueness of homotopy lifting.

Use the cross ratio
$$
 X=\frac{(Y-A)(Z-B)}{(Y-B)(Z-A)}\in M=\mathbb C\setminus\{0,1\}.
$$
It is real and greater than one on the circle locus. On parallelograms the map becomes
$$
       W=\mathbb C\setminus\{0,1,-1\}\longrightarrow M,\qquad
                         w\longmapsto 1-w^{-2}.
$$
This is a twofold covering. Hence the same universal covering disk $\mathbb D$ covers both surfaces, with the origin over $w=i$ and $X=2$. Here we use uniformization of the thrice punctured sphere. Write $\pi_W$ for the covering of $W$. Lift the cross ratio to the disk on the universal cover of $\mathcal Q$, sending the square basepoint to zero. On the actual lift denote this coordinate by $\zeta$.

There is a **reference lift** on the disk. Lift the map
$$
       \zeta\longmapsto (0,1,1+\pi_W(\zeta),\pi_W(\zeta))
$$
to the cover of $\mathcal Q$ starting at the square. Its lifted cross ratio is the identity map of the disk, by uniqueness of lifts. On positive shapes, the preferred lift is its restriction to the sheet above the upper half-plane containing zero. This is exactly the lift obtained by moving from the square through positive parallelograms. Agreement with it implies agreement on all four three-point projections.

Cyclic relabeling acts by $X\mapsto X/(X-1)$ and on parallelograms by $w\mapsto -1/w$. The induced disk automorphism fixing the origin is a nonidentity involution, hence $\zeta\mapsto-\zeta$ by Schwarz's lemma. Both constructions commute with this action by agreement at the basepoints.

Throughout the deformation, **keep** a parallelogram when its actual lift equals the reference lift at its own $\zeta$. This is a relatively open and closed selection on $F=0$. Indeed the two shape values $w$ and $\pi_W(\zeta)$ agree or are negatives of one another, so agreement of shapes is clopen. Where they agree we compare two lifts of the same quadruple, again a clopen test by covering charts. The selection respects $J$. On the circle all parallelograms are positive rectangles and are kept, since the positive rectangles form a connected family containing the square. On kept configurations at the final curve, $\zeta=0$ would give a square with the preferred lift.

## 2. One component for all the arcs

Apply the index of A102 §2 on the half-turn quotient with the selection just made in place of the opposite-angle test there. Compactness over each closed band of $0<u<1$ holds by A102 §1. The clock phase $P$ still has mod-two index one by deformation to the circle, since the selection is clopen through the deformation and keeps every circle solution. Now use the phase
$$
                                g=\zeta/|\zeta|.
$$
It is defined on the final kept locus, invariant under $J^2$ and negated by $J$. At $u=1/2$ it therefore has index one by A102 §2. Compact homotopy gives the same index on every slice.

For clarity, recall exactly what is retained by the nested construction of A102 §4. In the quotient, set $B_m$ equal to the kept locus on $1/m\le u\le 1-1/m$, for $m\ge3$. For each $n\ge m$ it gives clopen $J$-invariant classes $C_m^n\subset B_m$ of odd slice index for $g$. These are nested in $m$ for fixed $n$ and are joined by chains of steps less than $1/n$. Along one diagonal subsequence of $n$ their limits $C_m$ are connected, nested and invariant. Their full preimages upstairs are connected by the twofold covering argument of A102 §2. Take the component $H$ containing their union in the full parallelogram locus with $0<u<1$. It is kept by clopenness, invariant under $J$ and closed relative to that locus.

At every prescribed $u$ there is a compact connected subset upstairs in $H$ on which $g$ has no real argument. This is the slice conclusion of A102 §4 applied to $g$. In brief, odd index prohibits a lift on at least one connected component of the slice of each $C_m^n$. A lift on the Hausdorff limit of these components would extend locally and contradict the obstruction. Passing upstairs preserves the obstruction on some component, since an argument on a connected double cover descends by taking its maximum over the two preimages.

Each shape arc without its terminal endpoint lifts from the disk origin to a proper simple ray there. Indeed its projection escapes every compact subset of $W$. The ray lies on the preferred upper sheet. Its complement admits an argument of $\zeta$. To see this identify the open disk with the plane and straighten the ray by the planar arc form of Schoenflies after one-point compactification. Thus the same compact connected subset meets every such ray. This proves the first assertion.

## 3. Continuing a specified shape

Fix one ray and choose a homeomorphism of the disk fixing the origin and taking the ray to the positive radius. Take the phase after this homeomorphism with target $1$. It is homotopic on the punctured disk to the original phase or its inverse and hence has the same mod-two index. The homotopy need only respect $J^2$, which fixes the disk coordinate.

On each $C_m^n$ the target has a compact connected set of hits meeting both ends of the band, by the clopen separation and degree argument of A102 §5. At fixed $m$ a Hausdorff limit puts such a crossing in $C_m$. Lift to a compact connected crossing upstairs, as in A102 §2. This gives crossings in $H$ on all these bands. Restrict successively to smaller bands by taking connected subcrossings, then take nested limits as in A102 §5. The limits stay in $H$ since it is relatively closed. The union spans all $u$ and stays on the chosen ray. This argument chooses the ray **after** fixing $H$.

For a terminal point $1$ or $-1$ the full arc is bounded away from zero and infinity, so the two side lengths are uniformly comparable. As $u$ tends to one, $b,d$ shrink. All sides shrink and all clocks cluster, so one of $a,c$ tends to one along a subsequence. As $u$ tends to zero, one of $b,d$ tends to one along another subsequence. The two long gaps share a corner. Every forward gap from it spans $(0,1)$ by connectedness.

Still assuming the arc ends at $1$ or $-1$, to prescribe a particular successive side, apply $J^2$ if needed to make its own gap one of the two long ones. This keeps $w$, the preferred lift and $H$. The resulting projection to the chord cylinder meets every loop winding once. Otherwise the index of the loop about a projected chord, in the cylinder drawn as a round annulus, would be constant on a connected set approaching both boundary circles. The indices near those circles differ by one.

For an arc ending at zero, $|w|$ is bounded above. As $u\to0$ the shrinking $AB,YZ$ force all sides to shrink. Thus one of $b,d$ tends to one on a subsequence and both tend to zero as $u\to1$. The loop conclusion holds for $BY$ or $ZA$. For an arc ending at infinity use the lower bound on $|w|$ as $u\to1$ to obtain the conclusion for $AB$ or $YZ$.

## 4. Ratios and angles on a compact band

On any fixed compact band the kept configurations stay away from the origin in the covering disk. Thus on the preferred upper sheet there is an excluded neighborhood of $i$ in shape coordinates. There are also excluded neighborhoods of $1,-1$ for **all** shapes on the band, by compactness and distinctness.

For $r$ sufficiently close to one, start at $i$, move to $ri$ on the imaginary axis and follow $|w|=r$ towards $r$ or $-r$. Turn just before reaching the real axis, joining to $1$ or $-1$ within the respective excluded neighborhood by a simple connector. These arcs force exactly $|w|=r$ with the angle at $A$ acute or obtuse, respectively. Likewise for $\theta$ sufficiently close to $\pi/2$, go from $i$ to $e^{i\theta}$ on the unit circle and then along the ray of angle $\theta$ towards zero or infinity. These arcs force exactly $\arg w=\theta$, with $|w|<1$ and $|w|>1$, respectively. All these choices work uniformly on the band and use the same slice set of §2 at any given $u$.

In fact, in each of the two **closed** angle intervals $[0,\pi/2]$ and $[\pi/2,\pi]$ there is a compact connected subset on which the ratio passes from below one to above one. Its two indicated end configurations have angles on the boundary of the interval, possibly collinear. Here we take the closure of the relevant sector of the preferred sheet in the disk, so the real edge uses the lift approached from that sheet.

To prove it, intersect the slice continuum of §2 with this closed sector. On the part at the two boundary angles the continuous function $l=\log|w|$ has no zero. If no connected component joins its negative and positive boundary sets, separate those sets by a clopen partition of the intersection. This follows from compactness, since components are intersections of clopen sets. There is a continuous real function $v$ on the intersection agreeing with $l$ on the boundary and never zero. For example take $v=\min(l,-\epsilon)$ on the negative piece and $v=\max(l,\epsilon)$ on the positive piece with $\epsilon>0$ sufficiently small.

Move the modulus from $\exp l$ to $\exp v$ by linear interpolation of logarithms at fixed angle, lifting from the original point in the disk. Off the sector do nothing. This is a continuous homotopy on the slice continuum since it fixes the boundary. It misses the origin throughout, since the right angle is a fixed boundary angle. Its endpoint misses the preferred unit arc in that sector, so its phase admits an argument. This contradicts homotopy lifting back to the original phase.

## 5. Choosing a ratio that varies with the configuration

For the acute unit arc one can replace the condition $|w|=1$ by
$$
               \log|w|=h(c,\theta),\qquad 0<\theta<\pi/2 ,
$$
where $c$ now denotes the configuration in the kept half-turn quotient and $h$ is continuous on its product with $[0,\pi/2]$, vanishing at both boundary angles. The same holds in the obtuse interval. In particular $h$ may use the clocks if unchanged by the half-turn.

On the chosen preferred sector subtract $h$ from the logarithmic modulus, leaving the angle unchanged, as in §4. This motion commutes with the half-turn and fixes the boundary. It gives a homotopy of phases on every compact band. Straightening the unit arc after the motion and testing its direction now selects exactly the displayed condition. As in §3 one obtains a connected family in $H$ spanning all $u$. When $h$ is bounded, comparability and the three-gap conclusion persist. Shifting by $J^2$ still preserves the test.

The argument leaves room for different configurations to realize the right angle and the equal sides. A closed circuit of positive shapes around $i$ can meet every required arc and miss $i$. The [polygon checker](../SHAPEARCS.md) gives exact examples of the separate conditions.
