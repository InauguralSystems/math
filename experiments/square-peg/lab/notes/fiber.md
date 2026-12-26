# A56 · The whole diagonal fixes a four-point lift

Status: Proof draft

At a right triangle on the boundary one can use **all three** vertices as punctures simultaneously. This gives an exact test for a distinguished class of four points. The reference for the test comes from the curve itself. No choice of parametrized deformation enters the computation.

## 1. The reference crossing

Use a positive Jordan traversal and a marked contact $ABD$ of [A55](marked.md). Throughout the proof normalize to
$$
 A=0,\qquad B=-i,\qquad D=1,\qquad C=1-i.
$$
Write $\sigma$ for the open suffix from $B$ to $D$ and consider it in
$$
 F=\mathbb C\setminus\{A,B,D\},\qquad L(\rho)=\rho C,\quad 0<\rho<\infty .
$$
Use the universal cover of $F$ with a basepoint over $C$. Lift the whole diagonal $L$ through this basepoint. We refer to this lift as $L_1$. Its other lifts $L_g$ are indexed by words $g\in\pi_1(F,C)$, with the convention that the lift of a loop with word $g$ starting at the basepoint ends at the point of $L_g$ above $C$.

**Normalization.** Exactly one lift of $\sigma$ has odd crossing count with $L_1$. For this choice $\widetilde\sigma$, the count with every other $L_g$ is even. In fact the signed counts on the whole diagonal are $+1$ at the identity and zero elsewhere, with sign positive for a crossing from the right side of the oriented ray to its left.

To see this take the deformation of A55 §3 from the circle through $A,B,C,D$ fixing $A,B,D$. Lift the open suffix continuously, starting with the semicircle through the basepoint. At the start there is exactly one crossing, at the basepoint, in the positive sense. For each $g$ its signed intersection number with $L_g$ is preserved. Indeed all projected coincidences stay uniformly away from the two time ends because $B,D$ miss the ray, and the closed suffix stays uniformly away from $A$ and infinity. On this compact set the lifted matching condition selects a relatively open and closed part. Use local degree of the difference of the two projected points in suffix time and radial variable there. This definition also covers common segments. Only finitely many indices occur by compactness and covering charts. The same conclusions for all other lifts of $\sigma$ follow by deck translation. This proves uniqueness and makes the normalization intrinsic.

Assume temporarily that $C$ is off $\sigma$. For each $g$ let $k_g$ be the **signed** count for $\widetilde\sigma$ against $L_g$ with $\rho>1$. Then
$$
 k_1\in\{0,1\},\qquad k_g\in\{-1,0,1\},\qquad
 \sum_g k_g=\operatorname{wind}_C(\sigma+[D,B]).                         \tag{1}
$$
Here the last loop includes the two ends of $\sigma$. Indeed $\widetilde\sigma$ is a properly embedded line in a plane. The universal cover is a simply connected noncompact surface, and the ends of the line project toward deleted points. Its one-point compactification is a Jordan curve on the sphere. A finite test segment whose ends avoid this line has signed intersection in $\{-1,0,1\}$, determined by the sides of its ends. For example, straighten the line by Jordan–Schoenflies and compute the signed changes of side. Equivalently one may use the intersection degree at the diagonal in the product of the surfaces, invariant under orientation-preserving coordinate changes. Truncate each ray beyond the bounded suffix. Both the inward and outward counts thus have absolute value at most one. Their sum at $g=1$ is $+1$, proving the first assertion. Projection gives the last equality since the closing chord misses the outward ray.

These integers are locally constant on marked contacts avoiding a suffix hit at $C$. In a small neighborhood, lifts of the relevant compact portion of the suffix vary continuously by lifting nearby paths. This works also for a disconnected contact set by using a finite subdivision into covering charts. The normalization persists by the whole-ray degree. The same compactness argument gives finite support locally, and uniformly on compact bands when $C$ is always excluded.

## 2. Detecting the word and the three projections

For a hit on the diagonal use the index $g$ of its matching lift. Also allow an outward ray from $C$ in any direction in the closed southeast quadrant. Continue its lift from the point over $C$ indexed by $g$. When $C$ misses the suffix, $k_g$ is unchanged by such rotation, since the ends of the suffix miss every ray and the truncation can be chosen uniformly.

To read the word in the plane, pick any whole-diagonal hit on $L_1$. Travel from $C$ to that hit along the diagonal, travel on the suffix to the hit under test in either time direction as required, then return along its probe to $C$. The resulting loop reads $g$, by path lifting. Even without a known reference hit, first group the whole-diagonal hits by triviality of the comparison loop between them. By §1 the unique class of odd count supplies the reference. For a polygon, read the loop by cuts from each of $A,B,D$ directed away from $C$, in directions $X-C$ at the puncture $X$. These disjoint rays give a free basis. Indeed the cut plane contracts to $C$ along radial segments, and crossing one cut appends that meridian with the appropriate sign. Endpoints of the comparisons are off the cuts.

**Projection rule.** A hit passes all four marks of A55 if and only if deleting any one of the three letters, including its inverses, gives the empty reduced word in each of the three tests.

First the reference hit is marked. In the deformation of §1 lift the triple shapes as in A55. On the whole diagonal each triple stays in the slit domain at coincidences. The degree localized to $L_1$ and to all three additional marks is therefore still one. There is a marked reference hit. Moving on the comparison loop now tests equality of lifts for the three triples involving the variable point $X$. Along either probe all three shapes stay in the slit domain by A55 §§2 and 5. For $ABX,AXD,BXD$ their maps on the variable plane are
$$
 -i/X,\qquad X,\qquad (X+i)/(1+i)
$$
respectively. Each extends after filling the unused puncture to a homeomorphism of a twice-punctured plane onto $\mathbb C\setminus\{0,1\}$. Filling one puncture kills exactly its generator and all conjugates, as is also seen by dropping its cut. This proves the rule, including for any other choice of reference hit in the identity class.

Call a positive cyclic square **distinguished** when $ABD$ is marked and the hit $X=C$ on the suffix has word $1$. The normalization in §1 works even at such hits.

## 3. Why this is a cyclic square test

For four times in order $A,B,X,D$ normalize the first and last images to $0,1$. Denote the two intermediate coordinates by $(b,x)$ and set
$$
 Z=\mathbb C\setminus\{0,1\},\qquad
 Y=\{(b,x)\in Z^2:b\ne x\},\qquad Q=(-i,1-i).
$$
The strictly convex configurations in positive order form a contractible open subset $P$ of $Y$. For each $\Im b<0$ the conditions on $x$ are strict linear half-plane inequalities expressing positivity of the remaining three oriented triangles. The point $1+b$ satisfies them. First contract each fiber to that section and then contract the lower half-plane.

Choose a copy of $P$ in the universal cover of $Y$ and denote its point above $Q$ by $\widetilde Q$. Start all four-time configurations of a positive circle in this copy and lift through an embedding deformation to the given curve, as in A55. The cyclic shift acts by renormalization on $Y$, preserves $P$ and has a unique lift preserving its chosen copy. The cyclic identity between the lifted traversal maps holds on the circle, so persists by homotopy lifting. In particular a square lifting to $\widetilde Q$ retains that property under cyclic relabeling.

We verify that this is exactly the intrinsic test of §2. Projection onto $b$ lifts compatibly with the three-time map of A55. The fiber of this lifted projection over the preferred point above $-i$ is the universal cover of $F$, based at $\widetilde Q$. Indeed projection $Y\to Z$ is a bundle by the small supported motions in A55 §3. Pull back over the contractible universal cover of $Z$. The resulting bundle is trivial, so taking its universal cover simply covers its fiber. This also covers $Y$ universally.

If the triangle fails its mark the square cannot lift to $\widetilde Q$. Otherwise use the given deformation, starting with a circular parametrization taking these three times to $A,B,D$ after normalization. A preliminary increasing change of parameters on the circle does not alter the chosen lift, since the configurations stay in $P$. The motion of $b$ is a null loop by the triangle mark. The construction in A55 §3 makes it constant **by a homotopy relative to the two end embeddings**. Indeed the finitely many supported displacements realizing the contraction can be introduced continuously one after another along the contraction parameter. They are zero at both end embeddings. This modification therefore preserves all final lifts. During the modified deformation the suffix lifts within the stated fiber, starting with the semicircle through $\widetilde Q$. By §1 this gives precisely the normalized lift of $\sigma$. Thus a square lifting to $\widetilde Q$ is distinguished and conversely. In particular the test is cyclic and independent of the initial deformation.

## 4. Two families on a single lift

**Claim.** If there is no distinguished square, each value $0,1$ of $k_1$ on marked contacts has odd contact degree at every gap $h$ of [A54](suffix.md) and on every odd-winding loop of chords. Each value occurs on a connected family spanning $0<h<1$. Here $k_1$ still makes sense if a different lift hits $C$, by using only collisions with $L_1$ in the definition. Only on this lift must the splitting point be excluded.

In the mixed degree of A55 §4 use the two residuals
$$
 \alpha_{s,h}(u)+i,\qquad \alpha_{s,h}(v)-\rho C,\qquad 0<u<v<1
$$
and retain a zero precisely if its four-time lift agrees with the lift of $(-i,\rho C)$ continued from $\widetilde Q$ at $\rho=1$. The criterion is clopen on the simultaneous zero set by covering charts, including at $\rho=1$ and at the collinearity $\rho=1/2$. The compactness and boundary exclusions of A55 apply with the distinguished square test. In particular on a sufficiently close tail of the smooth approximations all distinguished squares have parameters confined to arbitrarily short arcs, by continuity of the lift up to the limiting curve.

On each smooth approximation the mod-two square degree on the cyclic quotient restricted to this lift is odd. Indeed the deformation through regular embeddings to the ellipse, going back through the circle, keeps this part isolated on the square locus by §3. It excludes collapse uniformly by local strict progress. The ellipse has just one transverse square orbit and it stays in the chosen copy during the stretch from the circle. Thus in the prism from a tiny gap to a fixed $h<1/2$ on a sufficiently close approximation, the face $\rho=1$ contributes one modulo two. Exactly one labeling per distinguished orbit is present there. The two ranges $0<\rho<1$ and $1<\rho$ separately have mixed degree one at $h$, first on the approximation and then on the original curve. Continuation gives these degrees for every gap.

The product calculation of A55 §5 uses only isolation in a neighborhood of the fiber zeros. Here the two lifts can be compared over a small evenly covered neighborhood of each target, giving precisely that isolation also for perturbations of the first equation. Thus the two counts weight marked contacts by $1-k_1$ and $k_1$ respectively, using §1. This proves both degree claims. The connected families and loop version follow by A54 §4.

For $k_1=1$ the suffix has a passage across the far quadrant as in A55 §5, with **every point** on the indicated lift of the outward probes. Indeed the same compact continuation in the angle works with this lift condition. For $k_1=0$ there is an identity-class hit strictly between $A$ and $C$ on the diagonal.

## 5. A common omitted letter

Now assume no positive cyclic square at all. The entire finite vector $(k_g)_g$ is fixed on each connected family of §4. It can even be fixed before choosing the family, by taking a nonzero degree subclass at one gap and using local constancy, compactness and continuation as in A54.

On **any** connected family of marked contacts spanning all gaps, the words with $k_g\ne0$ omit a common one of the letters $A,D$. More generally they omit every letter whose vertex ever attains a support line of the curve on that family.

Indeed if one count is nonzero there is an outward diagonal hit $\rho C$ with $\rho>1$. Then $C$ lies strictly inside the triangle $B,D,\rho C$, hence inside the suffix hull. In fact **each letter used in a nonzero class forces its vertex strictly inside the suffix hull**. The comparison loop of §2, using only the diagonal, must meet the corresponding cut. Only its suffix part can meet the cut, so there is a suffix point $Y=X+t(X-C)$ for some $t>0$. Then $X$ is strictly between $C$ and $Y$. This gives the asserted interior membership, excluding any vertex on a supporting line. Every nonzero class is constant throughout the family. At least one of $A,D$ attains a supporting line since together they miss at most two points of the curve by A55 §5 and a nondegenerate hull has at least three distinct supporting contacts.

In particular, on these families the outward parity $O$ of A55 equals $k_1$. Every contributing nonidentity word fails the deletion test for the omitted letter. If all three vertices attain support lines, even at separate contacts, the ordinary signed suffix winding equals $k_1$ by (1).

The [exact computation](../FIBER.md) uses the whole-diagonal reference and compares three outward directions. The point of fixing the lift is that the degree forces a specified separation by one proper line. We have no exclusion of the two families for a general Jordan traversal.
