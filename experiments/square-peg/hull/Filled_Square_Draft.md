# A filled-square version of the observer bit

**New proof draft from this review.** This strengthens L12 if the mod-2 argument below holds. It is separate from the previously recorded circumdisk identity. It has not been independently reviewed.

## Claim

Let $O$ be an interior point of a Jordan curve $\Gamma$. Suppose no directed chord $PQ$ through $O$ with endpoints on $\Gamma$ completes on its left to two vertices strictly inside $\Gamma$. Then there is an inscribed square whose **closed convex hull contains $O$**. Its side is at least $\sqrt2\,\mathrm{dist}(O,\Gamma)$ by L9. The filled square may extend outside the Jordan domain.

The logic uses the distinction between an eligible chord, with its remaining two corners strictly inside, and a completed inscription, with all four on the boundary.

## 1. Two mod-2 degrees

Translate $O$ to zero. Let $f$ be signed distance to $\Gamma$, negative inside. The argument also works with an exterior observer, with $b=\mathbf1_{f(0)<0}$. If any inscribed square has zero on a side, the containment conclusion holds immediately. Henceforth exclude such a square.

Let $P_{\rm hull}$ count modulo two the zeros of the four corner evaluations of $f$ on squares whose open interiors contain zero. Parametrize a square by its center, positive side and orientation modulo a quarter turn. The four evaluations constitute a section of a rank-four bundle because a change of representative cyclically permutes the entries. Mod-2 degree on this domain counts each regular geometric square once.

For $a,u>0$ and a unit vector $e$ define

$$
P=ae,\quad Q=-ue,\quad R=P+J(Q-P),\quad S=Q+J(Q-P).
$$

The cyclic order is $P,Q,S,R$. Write $W_{\rm edge}$ for the mod-2 degree of $(f(P),f(Q),f(R))$ on the open part of these three parameters with $f(S)<0$. A boundary event at $f(S)=0$ would be precisely the excluded square. There is a unique directed side with zero in its relative interior and the remaining two corners to its left. Thus each event counts once. The degrees are defined using sufficiently large compact truncations and sufficiently small positive lower cutoffs.

## 2. Why the degrees add to the inside bit

Deform $f$ by linear interpolation to $1$ if $b=0$, or to $x^2+(y/1.1)^2-1$ if $b=1$. Throughout, the scalar function has strict fixed sign in a common neighborhood of zero and is positive outside a fixed large disk. Its intermediate zero sets need not be Jordan curves.

For a zero of the four evaluations, two opposite corners bound the side from above. Containment of zero and the fixed sign near it bound the side away from zero. The center is bounded too. For a triple zero the two radial parameters are bounded above and away from zero by the conditions on $P,Q$. No zero can meet an artificial cutoff. On the genuine boundary of the four-corner domain, zero lies on exactly one edge, since a corner at zero would contradict the fixed sign. Near this edge the boundary is smooth.

First smooth the scalar homotopy uniformly on the relevant compact set. Keep all endpoint margins, including the exclusion of squares with zero on a side. Arbitrarily small generic perturbations of the **same** scalar homotopy make the four evaluations, the three evaluations and the common boundary evaluations transverse, also on the endpoint slices. To see why the parametric transversality argument applies, at each candidate zero take disjoint smooth bumps in space-time at the distinct corner locations. Their coefficients vary the required evaluations independently, even on the boundary stratum. Finitely many such neighborhoods cover the potential zeros by compactness. Small perturbations cannot create zeros away from them.

Both zero sets over time are then compact one-manifolds with boundary. Their endpoint counts are the degrees at the two end functions. Their other endpoints coincide bijectively by the directed-side parametrization. Each compact one-manifold has even boundary count. Adding the two equations modulo two cancels these common events. Degree stability under the initial small approximation transfers the identity to the original continuous data.

At the positive constant there are no zeros. For the ellipse $1\le a,u\le1.1$ at possible $P,Q$ contacts, forcing $|R|=\sqrt{a^2+(a+u)^2}\ge\sqrt5>1.1$. Thus the triple count vanishes. The ellipse has one transverse square. The inverse linear stretch takes an inscribed parallelogram to a rectangle on the circle, hence the original square is centered. Equal lengths of perpendicular radii then select the angle bisectors. In the four evaluation equations the differences at opposite corners independently fix the two center coordinates, the sums fix scale and the remaining angular equation has a simple zero modulo a quarter turn. This square contains zero. Therefore

$$
P_{\rm hull}\oplus W_{\rm edge}=b.
$$

## 3. What a missed observer buys

For an interior observer, $b=1$. If there is no eligible chord through zero, then whenever $f(P)=f(Q)=0$ and $f(S)<0$ we have $f(R)\ge0$. Perturb the third equation to $f(R)+\varepsilon$ for sufficiently small positive $\varepsilon$. On the compact set $f(P)=f(Q)=f(S)=0$, the absolute value of $f(R)$ has a positive lower bound if that set is nonempty, by the excluded boundary case. Thus this perturbation preserves the degree, yet removes every triple zero in the domain. Consequently $W_{\rm edge}=0$ and $P_{\rm hull}=1$. A nonzero degree forces a square covering zero.

## 4. Example and limits

For the seven-sided model the missed rectangle includes $B=(1,0.96)$. The closed box $[0.31,1.69]\times[0.27,1.65]$ around B misses the boundary tube of radius $0.0005$ in maximum coordinate norm. The roof there and within the horizontal tolerance lies at height at least $9617/5800>1.658$. The floor is at zero and the vertical ends are distant. Hence a Jordan curve in the tube enclosing B gives clearance greater than $0.69$. Combining the chord exclusion with the present draft predicts a square containing B with side greater than $0.69\sqrt2$. On the unperturbed polygon this agrees with the independent solution $[4783/5800,14407/5800]\times[0,1203/725]$.

The finite check in this folder uses 20 previously studied polygons and 25 previously chosen observers per polygon. It is a consistency check on reused data. It tests the parity identity on regular finite inputs and cannot validate transversality or compactness for arbitrary continuous curves. The general missing step remains finding an appropriate observer or another obstruction on every curve.

## Reproduce

Run **python3 test_hull.py** from this folder using Python 3.10 or newer with assertions enabled. Only the standard library is needed. The script reads the polygon vertices and observer coordinates, enumerates the squares by exact diagonal constraints, checks the earlier disk calculation and re-computes the side-based triple bit using all edge triples. It writes **hull_audit.csv**. In the side reader, the code variables D, A, C, B are the mathematical P, Q, R, S respectively. Collinearity and a strictly negative dot product put the observer in the open side. A same-edge pair is impossible because the observer is off the polygon. Singular contacts are reported separately and would fail the 500-case completeness assertion.

The columns filled and disk count squares containing the observer in the filled square and open circumdisk respectively. W_edge is the new three-contact bit. The prediction is inside XOR W_edge. All 500 regular comparisons agreed with the filled-square count modulo two. In 167 cases the two coverage parities differed.
