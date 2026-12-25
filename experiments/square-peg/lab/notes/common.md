# A65 · A common winding index for two completed corners

Status: Proof draft

Suppose a positively traversed Jordan curve admits no inscribed square in any order. For a directed chord $AB$, write $D=A+i(B-A)$ and $C=B+i(B-A)$. Say the chord is weak if both targets lie in the closed Jordan region, strict if both are interior. Write $k_D,k_C$ for the winding numbers of the forward arc $AB$ closed by the straight segment $BA$, read from the interior as in [L16](../../../../lemmas/topology/L16-contact-winding.md) at any target on the boundary. These are locally constant on weak chords.

**Claim.** There is a fixed integer $j$ for which weak chords with $k_D=k_C=j$ have all the following properties.

* There is a connected spanning family of single contacts in a class of odd degree for every forward gap, hence on every odd-winding loop of chords. One can fix which target hits the boundary and the chronological order.
* A connected family of strict chords with these equal indices spans the entire open gap range.
* On both spanning families the word of [L27](free-group.md) is empty. One can also impose a single lifted angle condition specified below on the single contacts.

Here a single contact has one target on the boundary and the other strictly inside. The assertion leaves $j$ unspecified. Equal depth in this particular strict family is a separate question. We work modulo two.

## 1. A turn index in the model disk

Use the positively oriented conformal clock and the smooth approximations from [A54](suffix.md). Continuation and pullback to essential loops will remove the clock choice. At each chord use a closed disk chart with source the diameter disk $K$ of $[0,1]$ and with endpoints $0,1$ mapping to $A,B$. Normalize the physical image by a direct similarity so $A=0,B=1$ too. Take the chart conformal inside, using a continuously chosen Möbius change of source fixing the correspondence of three boundary points (take the midpoint of the forward arc in the boundary clock for the third value). The source forward arc $\alpha=AB$ is the lower semicircle and $\beta=BA$ the upper one. These charts vary continuously also along the smooth approximation tail.

There is a continuous deformation of the source inclusion to each normalized chart $G$, fixing $0,1$. For $0<t\le1$ use $G(1/2+t(z-1/2))$ divided and translated to put the two endpoint values at $0,1$. The limit at $t=0$ is the identity by conformality. All chart constructions below use this deformation.

At a weak chord let $d,c$ be the inverse images of $D,C$ in $K$. Pull the real arguments of the directions
$$
 AD, AC, BC, BD, DC
$$
back along the deformation starting from the actual angles $\pi/2,\pi/4,\pi/2,3\pi/4,0$ respectively. For the first four directions use the principal inward angles in the model disk, in $(-\pi/2,\pi/2)$ at $0$ and $(\pi/2,3\pi/2)$ at $1$. Subtract the corresponding pulled-back angles and divide by $2\pi$. This gives four locally constant integers
$$
 \lambda=(r,u,p,v).
$$
Write $\theta$ for the fifth pulled-back angle itself, a continuous real number. The winding indices are
$$
 k_D=v-r,\qquad k_C=p-u.                                      \tag{1}
$$
Indeed for an interior target the forward boundary argument increment about it in the model disk is its inward angle at $1$ minus its inward angle at $0$. This holds at the center and extends by continuity. Transport this increment along the chart deformation. In the final frame the straight return contributes $-\pi/4$ for either target. This proves (1), extending to boundary targets by the interior convention.

When $d$ is on the boundary, define $L_D$ to be the integer with
$$
          (L_D-1/2)\pi<\theta<(L_D+3/2)\pi
$$
that is even on $\alpha$ and odd on $\beta$. Define $L_C$ by the same inequality at $c$ with the opposite parity rule. These integers exist and are unique even when both points are on the boundary. Indeed if $d$ is on the upper semicircle the direction to $c$ cannot be vertically upwards, and on the lower semicircle it cannot be vertically downwards.

For $c$ the obstruction is reversed. In particular the two indices are locally constant on their respective contact sets.

At a square, the two indices can be compared explicitly. For example when $c,d$ both lie on $\beta$ and $c$ occurs first, the vector $c-d$ has positive horizontal component and
$$
 \theta=\phi-2\pi q,\qquad -\pi/2<\phi<\pi/2,
$$
for an integer $q$. The same formula applies when both lie on $\alpha$ and $d$ occurs first. The pairs of indices are
$$
\begin{array}{c|cc}
\text{chronological order}&L_D&L_C\\\hline
 ABCD&-1-2q&-2q\\
 ADCB&-2q&-1-2q.
\end{array}                                                     \tag{2}
$$
If both are on the same semicircle but in the reverse order from these cases, the horizontal component of $c-d$ is negative. The indices are consecutive with the smaller index even. If they are on different semicircles, the parities agree and hence the indices agree. Thus **exactly** the two rows of (2) separate the two tests $L\le -1-2q$ and $L>-1-2q$ at that specified odd cut.

## 2. A degree at one cut

Fix $\lambda$ and an integer $q$. Count single contacts with the four stated defects $\lambda$ and the boundary target's index $L\le -1-2q$. Take the sum modulo two of their two contact degrees at a prescribed gap $h$ of $AB$. Denote this by $m(\lambda,q)$. It is independent of the gap on the square-free curve. All conditions cut out clopen parts of compact contact sets on compact gap bands, using the absence of simultaneous contacts. The degree and homotopy arguments of [A60](orders.md), Sections 1–2, apply unchanged with these conditions. In particular a sufficiently close smooth approximation gives the same count at $h=1/2$.

On that one approximation let $P(\lambda,q)$ and $N(\lambda,q)$ be the mod-two degrees of squares with forward $AB$ gap below $1/2$, in the two respective orders $ABCD,ADCB$ and with defects as in (2). We choose the approximation sufficiently close that all its squares in any order have their four times in an interval shorter than $1/4$. In particular no square lies on the gap face. Then
$$
                  m(\lambda,q)=P(\lambda,q)+N(\lambda,q).          \tag{3}
$$

Here are details of the counting rule. Increase the forward $AB$ gap on the approximation from a sufficiently small positive value to $1/2$. On the initial face both added corners lie strictly inside by smooth regularity and positive orientation, uniformly along the compact curve. On the gap cylinder use the two signed distances of $D,C$, positive inside. The zero contours of the first coordinate in the closed positive side of the second are counted with the specified clopen conditions, and conversely. Each contributes its end degree on the final face plus its selected degree at simultaneous zeros, with total zero modulo two. A simultaneous zero contributes to the sum precisely when just one index is selected. By (2) these are the specified two square classes.

To justify this for singular contacts, the signed distances are smooth near their individual zero sets by a tubular neighborhood. Approximate the two scalar equations transversely to zero individually and jointly, including on the two boundary circles. The open selection neighborhoods can be fixed first. On each compact half-zero set (first zero, other nonnegative, or the reverse) separate the selected compact part from its complement there. All sufficiently small perturbations have their corresponding half-zero sets inside these neighborhoods. At simultaneous zeros both selections are then stable by the same compactness. Counting endpoints of compact one-manifolds gives the rule and excision gives the original degrees. The scalar contact degrees agree with the two-variable ones as in A60 §2. Likewise the two signed-distance equations at simultaneous zeros give the same mod-two degree as the four-time square residuals. In tubular coordinates of both targets the two extra time variables simply match the footpoints, with unit local degree. Thus the square charges in (3) have the stated interpretation.

## 3. Rotation of the five defects

The defects at squares have a description entirely in terms of directed boundary angles. Use a continuous real lift $b_{UV}$ of the direction from $U$ to $V$, taking $V$ in the next positive lap from $U$. It obeys $b_{VU^+}=b_{UV}+\pi$ when $U<V<U^+$, and advancing both times one lap adds $2\pi$. These identities hold on a circle and continue by the embedding deformation. Set $b_{AB}=\gamma$ for the indicated labeling. In either order we have
$$
\begin{aligned}
 b_{AD}&=\gamma+\pi/2+2\pi r, & b_{AC}&=\gamma+\pi/4+2\pi u,\\
 b_{BC}&=\gamma+\pi/2+2\pi p, & b_{BD}&=\gamma+3\pi/4+2\pi v.
\end{aligned}                                                     \tag{4}
$$
For $B$ in the negative order the endpoints $C,D$ on the left are taken in the next lap. In the positive order $b_{CD}=\gamma+\pi+2\pi q$, and in the negative order $b_{DC}=\gamma+2\pi q$. Indeed in the model disk the lifted angles relative to $AB$ in (4) are precisely the inward angles used in §1. In the positive order the forward direction $CD$ starts at $\phi+\pi$ and in the negative order the forward direction $DC$ starts at $\phi$. Transport along the chart deformation. Differences of the resulting boundary angle lifts agree with those of any one global lift since two lifts on the connected strip differ by a single multiple of $2\pi$.

Write $w=(r,u,p,v,q)$. Rotate the geometric names by taking $(B,C,D,A)$ as the new $(A,B,C,D)$, starting each chronological list again at its new $A$. From (4) the transformed tuple is
$$
 R_+(w)=(-p,v-p,q-p,u-p,r-p),\qquad
 R_-(w)=R_+(w)+(0,0,1,1,1).                                      \tag{5}
$$
For example in the negative case the new $A,B$ are $B,C^+$ and the new $C,D$ are $D^+,A^+$. Its three entries based on pairs among the latter lap therefore acquire the three additional turns. These are order-four permutations on defects.

Reduce all degrees modulo two. On a smooth approximation the total labeled square degree at each fixed tuple, without the gap restriction, is zero in either order. The tuple is locally constant on the compact square set throughout the regular homotopy to an ellipse. For the ellipse there is no negative square, and the four positive labels are all on tuple zero by strict convexity. For positive squares the degree **on the cyclic quotient** at tuple zero is one, since that tuple is invariant under $R_+$ and the ellipse has one transverse orbit. It follows that
$$
 P(0)=1,\qquad \sum_{k=0}^3 P(R_+^k w)=\sum_{k=0}^3 N(R_-^k w)=0.    \tag{6}
$$
Indeed on each positive orbit exactly three labels have short $AB$, and on each negative orbit exactly one does. For the sums take a labeling of tuple $w$ without the gap restriction and sum its four rotations that satisfy the short-gap test. This multiplies its degree modulo two by three or one, even when some tuples coincide. These are counts by excision and the covering of the quotient, valid also for nonisolated solutions.

## 4. The support exclusion

A nonzero $P(w)$ or $N(w)$ requires
$$
                  (r,u)=(0,0)\quad\text{or}\quad (p,v)=(0,0).       \tag{7}
$$
To see this, prescribe the forward $AB$ gap. At the triangle contact put $D$ on the boundary, then take a hit $X=C+\rho(1+i)$, $\rho>0$, on the boundary arc $B\to D$ for the positive order or $D\to B$ for the negative order. Retain the four-point angle data (4) and the last condition on $q$ with $X$ in place of $C$. Use the actual arguments of $AX,BX$ and $DX$ continued along the probe from their square values. In the positive case the argument of $XD$ starts at $\pi$. These tests are clopen on the mixed zero set, because all relevant angle phases are prescribed continuously along the ray.

The mixed-degree prism of A54 and A56 now gives $P(w)$ or $N(w)$ from these two complex equations on the original curve at gap $1/2$. Indeed on the smooth approximation vary the $AB$ gap up from a tiny value where no triangles occur. At $\rho=0$ the four-time equations give exactly the relevant short-gap squares. The two time ends of the probe arc miss the ray, and the probe can be uniformly truncated. Pull back at $1/2$ along the close tail and continue over any compact band on the original. The square-free assumption excludes a simultaneous contact at $\rho=0$ on the original curve. The real boundary angles are transported continuously and give the same integer tests on every such prism.

Consequently a nonzero class gives a connected family of these mixed hits spanning the open $AB$ gaps by the compact separation and diagonal limit argument of A54 §4. Some $A$ or $B$ must attain a support line on this family, since together they miss at most two boundary points by the arc argument of A55 §5. At a support occurrence of $A$ the forward directions from $A$ to the other three points all lie in a closed semicircle, so the angle differences relative to $AB$ are principal. In fact the same holds for the whole intervening arc because the curve itself is in that half-plane. Thus $r=u=0$. At $B$ compare the forward directions to $X,D$ with the direction to $A^+$ of lifted angle $\gamma+\pi$. Their differences from it are strictly between $-\pi$ and zero in the model frame and this is the branch enforced by support. Thus $p=v=0$. This proves (7).

## 5. Cancellation on two integer lines

Set
$$
 V_j=(0,0,j,j,j),\qquad U_j=(j,j,0,0,j),\qquad
 S=\{0\}\cup\{V_j,U_j:j\ne0\}.
$$
In particular $V_0=U_0=0$ occurs just once. We claim
$$
                   \sum_{w\in S}m(w)=1\pmod2.                      \tag{8}
$$
Only finitely many terms contribute, by compactness of the smooth square set and local constancy of its integer labels.

For $j\ne0$ the positive orbit of $V_j$ consists successively of
$$
 V_j,\quad (-j,0,0,-j,-j),\quad (0,-j,-j,0,-j),\quad U_j.
$$
The middle two entries violate (7), so $P(V_j)=P(U_j)$. This leaves just $P(0)=1$ in the positive sum.

The negative orbit of $V_j$ consists successively of
$$
 V_j,\quad (-j,0,1,1-j,1-j),\quad (-1,-j,1-j,0,-j),\quad U_{j-1}.
$$
For $j\ne0,1$ the middle two violate (7), giving $N(V_j)=N(U_{j-1})$. For $j=0$ equation (6) gives $N(0)+N(V_1)+N(U_{-1})=0$. These groups exhaust $S$ once. Thus the negative sum vanishes, proving (8) by (3).

For every tuple of $S$, (1) gives $k_D=k_C$. At least one tuple has odd degree in (3), and one of the individual selected target and chronological order classes must have odd degree. The homotopy and continuation arguments of A54 §4 prove the single-contact and loop claims. An increasing change of clock takes an essential loop to an essential loop of the same winding, so these results also apply to arbitrary prescribed gaps in the original clock.

## 6. Strict chords

Fix a tuple $w=(\lambda,q)$ with odd degree. Consider the closed set of weak chords of defects $\lambda$ in the open cylinder. On its single contacts assign bit 1 to $L\le -1-2q$ and 0 to the others. Give all other weak chords bit 0 on their single contacts. This is continuous on the closed single-contact set by local constancy and absence of squares. Extend to a continuous $[0,1]$ function on the cylinder. Let $K$ be the weak chords of defects $\lambda$ where the extension has value $1/2$. This is relatively closed and consists of strict chords.

Every winding-one loop meets $K$. Otherwise in the pullback to that parameter circle, the weak chords of defects $\lambda$ with value above $1/2$ form a compact open-and-closed part of the weak locus. Its boundary contacts are precisely the selected ones. To check the degree with tangencies, isolate this compact part by an open neighborhood with no other weak points in its closure. On it use the scalar function
$$
                       \min(\delta(D),\delta(C)).
$$
Its zeros near these weak points are the selected single contacts. Each has just one vanishing coordinate, so the scalar degree gives their total contact parity by the local argument of A60 §2. Its degree on this neighborhood is zero, since at the boundary it is strictly negative and the function can be deformed to a negative constant there without boundary zeros. The same conclusion holds if the neighborhood is the whole circle. This contradicts the odd degree from (3).

The compact-band separation argument in [the depth argument](../../traversal/Depth_directions.md) now gives a compact connected crossing in $K$ on each band and a connected spanning family by nested Hausdorff limits. Its indices agree by (1). On each of the two resulting spanning families [L22](../../../../lemmas/topology/L22-coupled-winding.md) gives zero winding about both base points for an interior connector closed by the straight return, and L27 makes its full word trivial.

## 7. A geometric restriction on the common index

In fact, if every nonsupport arc fails the two **adjacent** tests of [A61](supportarc.md), the conclusion holds with $j=0$. This includes the case where each such arc has diameter less than $(\sqrt2-1)\operatorname{diam}\Gamma$.

Indeed for a nonzero index the contributing tuple was $V_j$ or $U_{-j}$. At a support occurrence of $A$ the two angle defects $r,u$ vanish even for interior targets. To see this, keep $A,B$ fixed in the chart deformation and follow the source point of each target. At the final stage its direction from $A$ is compared to $AB$ by moving from $B$ to that point on an open interior chord in disk coordinates. At the start the real increment is the principal inward argument in the disk. Throughout the deformation its change agrees with that of the target direction because the starting ray is fixed. At the end the whole path lies in a closed supporting half-plane at $A$, so the increment is the required principal one. This proves the assertion for both targets, including a boundary target. The same proof at $B$ uses the starting ray $BA$ of argument $\pi$ and gives $p=v=0$ there.

Hence $B$ on the first tuple or $A$ on the second never reaches a support. The spanning strict family puts that endpoint on a single nonsupport arc with the other two corners in the hull. Section 3 of A61 gives one of the two adjacent tests, a contradiction.

Without extra geometry the [formal checker](../COMMON.md) gives finite parity data satisfying the support and rotation constraints with any specified common index. These data need not be realizable by curves. The argument forces a strict spanning family and a single-contact spanning family, but it does not exclude them.
