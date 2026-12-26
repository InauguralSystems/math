# A99 · Where the charged components meet the diagonal

Status: Proof draft

Let $p$ be a positive Jordan traversal of period one, with trace $\Gamma$ and interior $\Omega$. For each multiplier
$$
                 \lambda\in\{i,-i,1+i,1-i,(1+i)/2,(1-i)/2\}
$$
use the map
$$
       L=p(s)+\lambda(p(t)-p(s))
$$
on the ordered clock torus. Call a component $A$ of the open set $L\in\Omega$ **charged** if its map to $\Omega$ has nonzero degree. Write
$$
            Z(A)=\{z:(z,z)\in\overline A\}.
$$
Here the closure is taken on the torus. The two clocks have to approach $z$ **on the same sequence**. Intersecting their two projected closures gives a weaker test.

**Claim.** If there is no inscribed square in any order, there are two times $u,l$, possibly equal, such that every charged component for all six multipliers satisfies
$$
                     u\in Z(A)\quad\text{or}\quad l\in Z(A).
$$
For each multiplier, in the cyclic order of the charges in [A67](observer.md), they can be assigned to $u,l$ in **two consecutive blocks**, allowing empty blocks. The two times are common to all six lists. No nonzero bad-vertex count is needed. In particular this applies to both parity cases of [A81](route.md).

There is a stronger version using a full component of squares. Prescribe two boundary corners $B=p(s),V=p(t)$ in fixed geometric roles, adjacent or opposite, and require both other corners strictly inside. For a component $H$ of this open set write $q=t-s\bmod 1$ in $(0,1)$. Suppose $H$ spans this range. Define $E_j$ for $j=0,1$ to be the set of limiting $s$ modulo one on $H$ as $q\to j$. Both sets are compact and nonempty. For each observer cycle there is one division into two blocks such that
$$
 \begin{array}{ll}
      E_0\subset Z(A) & \text{for every component in the first block},\\
      E_1\subset Z(A) & \text{for every component in the second block}.
 \end{array}                                                     \tag{1}
$$
This holds even on curves with squares whenever such an $H$ exists. The first claim follows by choosing $u\in E_0$ and $l\in E_1$. Section 1 supplies $H$ under the no-square hypothesis. Sections 2–3 prove (1), and Sections 4–5 give restrictions from the two angular labels.

## 1. Obtaining one fixed component

Take a nonzero count prescribing $BV$, with the third vertex $X$ on $\Gamma$ and the fourth inside. Under the no-square hypothesis we can always take the full side count $x$ of A81, which is odd by the odd winding of [L83](orders.md) or [Hugelmeyer, Lemma 1](https://arxiv.org/pdf/2301.01340#page=3). We can also take any contributing refinement isolated on compact gap bands. Reversing the direction of a prescribed gap only complements the gap and translates the starting clock.

Use the inward collar of [A72 §2](prism.md) on $X$ alone. In a Jordan disk chart let $p_\epsilon$ be the circle of radius $1-\epsilon$ using the boundary clock. At fixed gap $q$ solve in $s,r$
$$
           p_\epsilon(r)=(1-\mu)p(s)+\mu p(s+q),
$$
where $\mu=(X-B)/(V-B)$ is the fixed ratio. On each closed subinterval of $(0,1)$ the selected zeros at width zero are compact and isolated. Noncollapse follows from the prescribed gap, and the fourth vertex cannot reach the curve. On a closed isolating neighborhood keep the fourth vertex inside and take all widths small enough that the frontier stays clear. The nonzero degree persists.

At strictly positive width every zero in this neighborhood belongs to a strict component $H$ in the sense above. Restrict first at $q=1/2$ and a small fixed positive width. Only finitely many components occur by compactness and openness. Choose one with nonzero degree. It retains that degree for all smaller positive widths by homotopy on compact intervals of positive widths. On each larger compact band about $1/2$ use a sufficiently small positive width and vary the gap. The selections at $1/2$ agree by isolation for sufficiently small widths, and the component label is locally constant at every positive-width zero. This proves that the same $H$ spans all gaps. Its closure contains selected actual contacts at every fixed gap by taking widths to zero. This argument needs no component label at width zero.

## 2. Reading the square at either prescribed corner

Fix $\lambda$ and work in the space $M=S^1\times\Omega$ with coordinates $(w,L)$. Compute
$$
               T=p(w)+(L-p(w))/\lambda.
$$
The surface $T\in\Gamma$ is identified with the open set of pairs in the statement. Each of its components is relatively closed in $M$, and its map to $\Omega$ is proper by compactness of the torus. It is locally flat with two sides, since changing from $L$ to $T$ is a homeomorphism onto an open set and $\Gamma$ has a collar. Its two sides have $T$ inside and outside.

We recall the graph argument of A67 and [A78](localize.md). Use vertices for complementary regions and edges for surface components. The graph is connected. A compact path can be adjusted to cross finitely many times by using a finite chain of local charts. A finite walk can conversely be followed by joining crossings in their respective regions. The signed count on an edge, positive at entry of $T$ into $\Omega$, on a loop of clock winding one is the degree of its component. Indeed on the loop of constant $L$ this is the intersection calculation in [A71 §2](balance.md), valid for any of these complex similarities. In particular it uses the orientation of the two boundary clocks in their given order.

Thus all closed walks have edge totals proportional to one vector. There is at most one simple cycle, since distinct simple cycles would give independent totals. If there is a charged edge, some walk has nonzero total, so there is exactly one cycle. Its edges are the charged ones and each degree is $1$ or $-1$, since a simple cycle gives total of magnitude one on each of its edges. The signs alternate. The cyclically reduced walk of any generator traverses this cycle once. These facts include a cycle of two parallel edges. In the real-clock cover $\widetilde M=\mathbb R\times\Omega$ the graph is a tree, since every loop there has zero intersection with each individual lifted component. Denote the translation by one by $\tau$.

Assume the cycle is nonempty. Every loop of pairs in $H$ has zero clock winding. Indeed hold $B$ fixed at each parameter and push $V$ slightly inside by the collar. Recompute the two other corners by the fixed square formulas. On any compact path of pairs a uniform small positive width keeps both corners inside. The three interior offsets at $B$ are now $d,id,(1+i)d$ for a nonzero vector $d$. Any of the six multipliers can be read by choosing an ordered pair of these offsets for $L,T$. This gives a loop missing the surface and with the original first clock. A nonzero winding would contradict charge. Both clocks have the same winding since $0<q<1$.

Consequently we may choose real continuous clocks $s,t=s+q$ on all of $H$. At $B$ use the push just described. In the real cover all sufficiently small pushes belong to one fixed interior region $D_B$. Indeed at a single pair they are joined by varying width, and along any path in $H$ one width works throughout. Similarly use the clock $t$ at $V$ and push $B$, giving a fixed region $D_V$. The choices of offsets at each pivot are determined by $\lambda$, using the geometric square order. Both regions have $T$ inside. No global positive lower bound on the push is needed.

## 3. Two short connecting paths

In the real-clock tree take the two finite simple paths
$$
                 D_B\longrightarrow D_V,\qquad
                 D_V\longrightarrow \tau D_B.                    \tag{2}
$$
Every edge of the first path projects to a component $A$ with $E_0\subset Z(A)$. Fix $z\in E_0$ and take pairs of $H$ with $q\to0$ and $s\to z$ modulo one. All four corners approach $p(z)$. At either pivot choose the pushes of §2 tending to zero. The resulting points of $D_B,D_V$ have clocks differing by $q$, and their $L$ coordinates both tend to $p(z)$ from inside.

Join those two clocks by the real interval between them. Simultaneously join the two $L$ coordinates by a path in $\Omega$ of diameter tending to zero. This is possible by taking straight segments between their preimages in a Jordan disk chart. Each joining path in $\widetilde M$ must meet the surface of every edge of the first tree path, by separation. At these meetings $p(w)$ and $L$ tend uniformly to $p(z)$, so $T$ does as well. The inverse clock on the Jordan curve is continuous. The two clocks of the surface therefore approach $(z,z)$ on the torus, proving the assertion. The real lifts may drift by arbitrarily many periods.

For $E_1$ use $q\to1$ and the clocks $t,s+1$. Their difference is $1-q$, so the same argument works for the second path of (2).

The concatenation projects to a generator walk. Indeed realize the two walks in the real cover and join in the intermediate region, starting at any point of $D_B$ and finishing at its translate. Project and cancel immediate returns, including at the cyclic seam. The charged cycle remains. The surviving subsequences from the two paths are still consecutive cyclic blocks. This proves (1). If the cycle is empty, (1) is vacuous.

## 4. Balancing both endpoint labels

Here is another constraint, independent of the component $H$. Write $W=p(w)$ and use the defects of [A79](charged.md) at a surface point,
$$
 a=\frac{\beta_{WL}-\beta_{WT}-\operatorname{Arg}\lambda}{2\pi},
 \qquad
 c=\frac{\beta_{TL}-\beta_{TW}-\operatorname{Arg}(1-\lambda)}{2\pi}.
$$
Each difference is measured by the real argument lift on the closed Jordan disk punctured at the starting vertex. Both principal angles in the formula are fixed. Read the cycle in order of a positive generator, with positive edges entering the interior.

* A positive edge and the following negative edge have the same $a$.
* A negative edge and the following positive edge have the same $c$.

Indeed $a$ extends over the region with $T$ inside, using the same formula. For exterior $T$ take the argument increment about $T$ on a path from $W$ to $L$ in the closed disk. It is independent of the path, since the disk is contractible. It is continuous up to the surface, by using straight segments in a disk chart. These avoid $T$ also at a surface point since their open parts lie inside and $W\ne T$. This extends $c$ over the exterior region. Both extended labels are integer valued, proving the two rules.

In fact the signed degrees balance separately at every **pair** $(a,c)$. The two rules give zero row and column sums of the finitely supported table of degrees. By A79 the charged entries satisfy
$$
             \mathbf 1_{\Im\lambda<0}+c-a\in\{0,1\}.
$$
Thus the table is supported on two adjacent diagonals. If a nonzero row has least index, its entry in the smaller allowed column is the only possible nonzero entry of that column. This contradicts the column sum since the row needs both entries. Therefore the table vanishes. In particular the odd weighted charge of [A98 §2](potential.md) requires a second charge with the same defects and weight zero.

## 5. The cost of changing a pivot defect

Consider the two interior regions of §2 downstairs. Their labels are the corresponding angular defects at $B,V$ of the original square. Indeed the argument differences extend continuously to the unpushed boundary point. Suppose these two labels differ by $m\ne0$ and the observer list has a charge. At least one of the following holds.

* An uncharged component $A$ separates the two regions and $E_0\cup E_1\subset Z(A)$.
* The charged cycle has at least $4|m|$ edges. For each $j=0,1$ there are at least $2|m|$ distinct charges with $E_j\subset Z(A)$.

If an edge off the cycle separates the two regions, it occurs in both projected walks in (2), giving the first conclusion by §3. Otherwise both vertices are on the cycle since they are distinct and all off-cycle edges are bridges. On either arc of the cycle between them each two steps move between interior labels sharing one exterior label $c$. Their $a$ values differ by at most one by A79. Each arc therefore has at least $2|m|$ edges. Each projected walk in (2) contains an entire such arc, giving the claimed bounds.

In particular take a nonzero incident count with $B$ bad, refining by the two endpoint angle tests of A81 and the lifted differences between the three rays at each prescribed endpoint. Keep a nonzero subclass, possible by compactness on a fixed slice. The other endpoint $V$ must be good by the support loop of A81. The fixed $H$ from §1 retains these angular differences, by local constancy and passage to an actual contact. At $B$ at least one of the multipliers $(1\pm i)/2$ gives nonzero $a$, since the two ratios compare each adjacent corner to the opposite one. At $V$ that label is zero. These diagonal lists have charge by A67 under the no-square hypothesis. Thus with just two charged diagonal components the separating component in the first conclusion is compulsory.

The [polygon checker](../DIAGTIMES.md) tests the common times, cyclic blocks and angular balances. These are necessary tests. They leave open the possibility that all the required components approach the diagonal at just one time, and do not prove the parity equality of A81.
