# A101 · Pure powers on the two boundary arcs

Status: Proof draft

Let $\Gamma$ be a positively traversed Jordan curve with interior $\Omega$. Take a directed side $AB$ and put
$$
 D=A+i(B-A),\qquad C=B+i(B-A).
$$
It is strict when both targets lie in $\Omega$, weak when both are in the closed disk. Normalize $A=0,B=1$. For strict sides read the forward arc $\alpha$ from $A$ to $B$ and the return arc $\beta$ from $B$ to $A$ in the plane punctured at $C,D$. Use the cuts of [A100](outward.md), with $R$ an upward crossing of the ray to the right of $C$ and $L$ a downward crossing of the ray to the left of $D$. The straight closing segments miss the cuts. Call the reduced words $U,V$.

**Claim.** If there is no inscribed square in any order, a single strict component $H$ spanning the forward gaps has, throughout it,
$$
                       U=(RL)^j,\qquad V=(RL)^{1-j}                 \tag{1}
$$
for some fixed integer $j$. The spanning family can be taken with equal harmonic measures of the forward arc from $D,C$, with the order of [A69](strip.md). A fixed class of single contacts with the two tests below has odd degree on every winding-one loop.

These assertions use neither choice of parity from [A81](route.md). For $j=0$ the ordinary case of A100 holds on this component. For $j=1$ the forward arc reads $RL$ and the return arc is trivial. For all other $j$ both arcs have nonempty alternating lists. One may keep the full lists of $2|j|$ and $2|1-j|$ ordered hits simultaneously on a connected spanning family. In particular the arc with positive exponent always gives a right hit followed by a left hit.

We prove the claim by retaining two pieces of the triple lifts during the rotation argument of [A65](common.md). In a triple we test a particular vertex. Passing at one vertex need not imply passing at another.

## 1. A slit at a chosen vertex

Use the normalized disk deformation of A65 §1 from the diameter disk of $[0,1]$ to the closed Jordan disk. Carry the preimages of $A,B,C,D$ through it. For a boundary point $E$ and two other marks $X,Y$ track the shape
$$
                z=\frac{X-E}{Y-E}\quad\text{in }\mathbb C\setminus\{0,1\}.
$$
The initial shape is off the negative real ray since the source disk is strictly convex. Assume the final shape is off that ray as well. Say the triple **passes at $E$** if this path is homotopic relative endpoints to one missing the negative ray. Interchanging $X,Y$ inverts the shape and leaves the test unchanged.

On weak sides require
$$
          A\text{ passes in }ACD,\qquad B\text{ passes in }BCD.     \tag{2}
$$
The tests are locally constant there, even through boundary contacts. Indeed the entire paths vary continuously and short changes of their ends stay off the slit. On boundary triples the lift starting in the appropriate half-plane is intrinsic by [A55 §1](marked.md). Permuting a triple transports the lift by the corresponding fractional linear map. Thus on a square the test at any vertex is independent of which side was used for the chart. The same observations apply on the approximation tail of A65.

If $E$ is supported, every such test at $E$ with noncollinear final rays passes. For a boundary $X$, move the source of $Y$ along the open segment from the source of $X$ to that of $Y$, stopping at the latter. At the initial chart and final chart the resulting shapes miss the negative ray, since all intermediate points lie strictly inside the corresponding disk and the final disk has a supporting half-plane at $E$. For a sufficiently short initial displacement the entire deformation of shapes stays near $1$ by uniform continuity and separation of $E$ from $X$. It misses $1$ by injectivity. Varying the displacement now proves the test at the original marks. This argument suffices for all boundary triples used below.

## 2. Changing the tested vertex in a boundary triple

Suppose three distinct boundary points form a noncollinear triangle. At each vertex compare the two directions towards the others by the real lifts of [A74 §1](bridge.md). Call the resulting difference principal if it belongs to $(-\pi,\pi)$. We only compare two rays here.

**Transfer.** If the differences are principal at both $E$ and $X$, the slit tests at $E$ and $X$ agree.

Indeed, with the shape of §1, label crossings of $(-\infty,0),(0,1),(1,\infty)$ by $E,X,Y$ respectively. The label is the middle point at collinearity. The reduced itinerary from one open half-plane to another is unique by A55 §1, cancelling adjacent equal letters. Passing at a vertex means that its letter is absent. These statements use transverse representatives with endpoints fixed off the real line. The signed count of the letter $E$ vanishes if its difference is principal. It is the change of branch relative to the principal angle, up to a sign, since the source difference is principal and transport gives the real lifted difference. The same holds for $X$ by permuting the triple.

If $E$ is absent, the reduced itinerary alternates $X,Y$. Every $X$ crossing then has the same sign as every other $X$ crossing, since successive crossings change half-plane. Hence the vanishing signed count forces $X$ absent. Interchange $E,X$ for the converse.

## 3. Additional tests in the side cut

We recall the conventions in A65. On weak chords the defects $(r,u,p,v)$ are the four integer corrections in the lifted angles from $A,B$ towards $D,C$. On a square put $\gamma=\beta_{AB}$, taking starting times on the positive lap from $A$, and targets on the lap from each start. Then
$$
 \begin{aligned}
 \beta_{AD}&=\gamma+\pi/2+2\pi r,&
 \beta_{AC}&=\gamma+\pi/4+2\pi u,\\
 \beta_{BC}&=\gamma+\pi/2+2\pi p,&
 \beta_{BD}&=\gamma+3\pi/4+2\pi v.
 \end{aligned}
$$
For positive or negative cyclic order, respectively $ABCD$ or $ADCB$, use $q$ given by $\beta_{CD}=\gamma+\pi+2\pi q$ or $\beta_{DC}=\gamma+2\pi q$. Write $w=(r,u,p,v,q)$.

In the mod-two cut $m(w)$ of A65 §2, retain (2) in addition to the four defects and the single-contact index inequality $L_{\rm hit}\le-1-2q$. Write $m_*(w)$ for the result. The same prism gives
$$
                         m_*(w)=P_*(w)+N_*(w).                    \tag{3}
$$
Here $P_*,N_*$ are the positive and negative cyclic square degrees of the close smooth approximation with short forward $AB$ gap (below half a lap), tuple $w$ and tests (2). Indeed (2) is clopen over the whole weak locus, including the simultaneous zeros. The two contacts adjacent to a square therefore use the same restriction. The index cut separates them exactly in the cyclic orders specified there. At the half-gap face the approximation and the limiting curve have identical counts by isolation. All counts of the limiting curve use its square-free hypothesis.

For bookkeeping split the two square counts **before** testing (2) by the four boundary triple lifts, one for each deletion. These are discrete on the square set and only finitely many occur there. Record the lifts in chronological order and transport them by relabeling together with $w$. Denote the resulting label by $F$. Write $P(F),N(F)$ for the short-gap counts of the applicable sign. As in A65 §§3–4 we use these two facts.

* The four rotated short-gap counts of one label sum to zero modulo two, with repetitions included. Without the gap condition the degree of each labeled class is zero by smooth deformation to the ellipse. Its four positive labelings there have the same triple data, and there is no negative square. Summing short-gap indicators over the rotations multiplies the unrestricted degree by three for positive order and by one for negative order.
* If a short-gap count of a label is odd, **at least one endpoint** of that reading has both its defects zero and passes at that endpoint in every boundary triple containing it. Call this endpoint available. Availability in the sense of all three slit tests persists under relabeling of the same configuration.

For the second fact, in the mixed test of A65 §4 keep all four triple lifts as well. The fourth point is on the probe $C+\rho(1+i)$ in normalized coordinates. Along the probe from $\rho=0$ the four points remain in strictly convex position, so every triple stays noncollinear. Continue the specified lifts along that path. The same compact prism and spanning-family argument gives a mixed hit with $A$ or $B$ supported. Its defects vanish at that endpoint by A65. All three slit tests there pass by §1. Returning along the probe preserves the tests. This argument concerns the label and does not require a supported endpoint on the approximation itself.

## 4. Rotation and cancellation

We claim
$$
        \sum_{w\in\mathcal S}m_*(w)=1,\qquad
 \mathcal S=\{V_j=(0,0,j,j,j),\ U_j=(j,j,0,0,j):j\in\mathbb Z\},     \tag{4}
$$
where the origin occurs once. The symbols $V_j,U_j$ are the tuples of A65, distinct from the boundary words.

First compare the base $AB$ at $V_j$ to the preceding geometric base $DA$. They share the vertex $A$. If $A$ is available, the two tests based at $A$ in these readings both pass. The remaining tests ask about **the same triple** $BCD$, first at $B$ and then at $D$. The two differences there are
$$
 \beta_{BD}-\beta_{BC}=\pi/4+2\pi(v-p),\qquad
 \beta_{DC}-\beta_{DB}=\pi/4+2\pi(q-v).
$$
The second formula uses $\beta_{DC}=\gamma+2\pi(q+1)$ in positive order and $\beta_{DB}=\gamma-\pi/4+2\pi v$ in negative order. Both differences are principal at $V_j$. Thus (2) gives the same answer in both readings by §2. Likewise from $U_j$ compare $AB$ to $BC$ when $B$ is available. In $ACD$ the differences $\beta_{AD}-\beta_{AC}$ and $\beta_{CA}-\beta_{CD}$ are $\pi/4$ plus $2\pi(r-u)$ and $2\pi(u-q)$ respectively, hence again principal.

For positive order at $V_j$ with $j\ne0$, the four tuples in rotation order are
$$
 V_j,\quad (-j,0,0,-j,-j),\quad(0,-j,-j,0,-j),\quad U_j .
$$
The middle two have zero count by the endpoint restriction of §3. For each label the first and last counts are equal. If odd, $A$ is available, so they still cancel after (2). At tuple zero every angle difference in every boundary triple is principal by the displayed lifts in §3 and reversal of directions. If a label contributes, an available endpoint already passes all its triples. By §2 all vertices of those triples pass. The pair of tests (2) therefore holds exactly when all vertices in **all four triples** pass, since the other endpoint tests the remaining triple. We may use that cyclically invariant condition for the total at zero. Its positive quotient degree is one by deformation to the ellipse, as in A65 §3. Each orbit has three short readings. This leaves one in the positive sum.

For negative order the rotations are
$$
 V_j,\quad(-j,0,1,1-j,1-j),\quad(-1,-j,1-j,0,-j),\quad U_{j-1}.
$$
For $j\ne0,1$ the same two-label cancellation works. The remaining orbit of tuples in (4) is
$$
                   0,\quad V_1,\quad(-1,0,1,0,0),\quad U_{-1}.
$$
The third count is zero. Whenever the second is odd its shared endpoint $B$ with the first is available, by the zero-defect requirement on the second reading. Thus (2) there agrees with (2) on the first by the $U_0$ comparison. Whenever the fourth is odd its shared endpoint $A$ with the first is available, giving the $V_0$ comparison. These comparisons apply even if the first count vanishes. All odd counts of this label therefore receive the same test and their sum is even. This exhausts the negative sum and proves (4).

## 5. From the slit tests to actual crossings

Choose a tuple with odd $m_*$ in (4). One of its target and chronological single-contact classes has odd degree, independently of the prescribed gap or winding-one loop by compact homotopy. The strict continuation of A65 §6 and A69 §§1–2 applies with the weak class restricted by (2). In detail, use the lifted strip angle plus $2\pi q$ from A69. Its sign at a single contact records the cut. If the zero set missed a generator loop, counting entries of the minimum of the two signed distances on the negative part of this weak class would give zero, contrary to odd degree. The zero set is closed in the open cylinder and consists of strict sides. Compact connected crossings of successive gap bands and nested limits in this set give a spanning family with the harmonic-measure equality and order of A69. The strict component containing it retains (2).

Fix a strict chord on it. In the disk deformation track the shape
$$
                         \frac{D-Z}{C-Z}
$$
as $Z$ travels on $\alpha$. This gives a homotopy square. The source horizontal path misses the negative ray since both targets are interior to the source disk. The two endpoint paths can be replaced relative endpoints by paths missing that ray, by (2). Thus the final horizontal path is homotopic relative endpoints to one missing the ray. The fractional linear map displayed above identifies the plane punctured at $D,C$ with the plane punctured at $0,1$, and the open segment $DC$ with the negative ray. Hence $\alpha$ can be homotoped to miss the closed segment. Its straight return already misses it. The same proof works for $\beta$.

The complement of the segment has cyclic fundamental group generated at the bottom by a positive circuit reading $RL$. Hence both words are powers, and their exponents sum to one by the full winding at either interior corner. This gives (1), with $j=v-r=p-u$ by A65. The exponents are constant on the component.

The alternating block degree of A100 §2 for each nonempty list is $+1$. Indeed $(RL)^n$ for negative $n$ reads repeated inverse pairs $L^{-1}R^{-1}$, with an even number of negative signs. Omitting an empty list, the product degree is one. Apply the compact continuation there on the harmonic-measure crossings to retain both lists. Each consecutive pair on opposite rays gives a strictly longer parallel chord. The terminal bound of A100 §6 still prevents unrestricted iteration. The argument gives no bound on $|j|$ and leaves the equality in A81 open.

[Slit and rotation checks](../SLITMARKS.md)
