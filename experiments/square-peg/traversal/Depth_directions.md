# Restricting the observer to a prescribed depth ratio

**Status — proof draft.** This is a conditional deduction using Hugelmeyer's odd winding argument. It makes no claim of novelty. The proof below has no experimental premise.

**Main consequence.** If a square-free Jordan curve existed, one connected component of its strict chords would support a connected family spanning all forward gaps **with the two added corners exactly equally deep inside**. The same component would support every prescribed continuous interior depth ratio, with a possibly different family for each prescription. Either kind of single contact would be forced in its relative closure. The exact families below need only be connected. Connectedness alone does not give a parametrized path.

Therefore, to force a square it would suffice to find one missed observer with shrinking connectors assigned **only to equally deep strict chords**. No obstruction for arbitrary Jordan curves is established here.

## Inputs

Keep the [connector notation](Connector_criterion.md) on the open cylinder $A$. Use signed distance $f$ to the curve, positive inside, negative outside. Put

$$
D(t,u)=(f(R),f(S)),\qquad
e(\lambda)=\frac{(\lambda,1-\lambda)}{\|(\lambda,1-\lambda)\|_2},\qquad 0\le\lambda\le1 .
$$

The zeroes of $D$ in $A$ are precisely double contacts, hence nondegenerate squares. On a weak base with $D\ne0$, write $\rho=f(R)/(f(R)+f(S))$. The equation $D/\|D\|=e(\lambda)$ requires both corners in the closed domain and $\rho=\lambda$. In particular $\lambda=0$ means $R$ on the boundary and $S$ strictly inside. A negative ray with the same slope is excluded.

**External input.** [Cole Hugelmeyer, *Inscribed Squares and Relation Avoiding Paths*, §2, Lemma 1 and its proof](https://arxiv.org/pdf/2301.01340#page=3) gives odd winding on a generator of the ordered-pair cylinder under the square-free hypothesis. Our convention changes the signs of both coordinates, a rotation by $\pi$ preserving winding. Any two continuous defining functions with the same signs and zero set interpolate without new zeroes. Every constant-gap circle is a generator. [His proof of Theorem 1](https://arxiv.org/pdf/2301.01340#page=6) uses a nearby regular direction of a smooth approximation to obtain a path of strict bases. We retain the original direction and work with connected sets.

## 1. A test on a compact band

Let $B=S^1\times[a,b]$ with $0<a<b<1$. Suppose $D$ never vanishes on $B$ and winds nontrivially on one constant-gap circle there. Let $\lambda:B\to[0,1]$ be continuous. There is a compact connected subset of $B$ meeting both boundary circles on which $D/\|D\|=e(\lambda)$ exactly.

**Proof.** Regard unit directions as complex numbers. The map $F=(D/\|D\|)\overline{e(\lambda)}$ has the same winding as $D$ on any loop because $e(\lambda)$ has a single real argument in $[0,\pi/2]$. The closed set $K=F^{-1}(1)$ must meet every loop winding once around the cylinder. Otherwise on that loop $F$ would omit 1 and have zero winding, whereas its winding equals the given nonzero integer.

Here is the compact separation step, including the case in which $K$ contains only parts of the end circles. If finite chains in $K$ with arbitrarily small jumps connect those circles, take a Hausdorff-convergent subsequence of their finite point sets. A limit meets both circles and is connected. A separation into disjoint compact pieces would give disjoint neighborhoods at positive distance, and sufficiently fine chains in their union could not reach both. We use compactness of the nonempty compact subsets of a compact metric space in the Hausdorff metric. This also follows by extracting nested subsequences with fixed patterns of occupied balls in successive finite covers of vanishing mesh.

Otherwise, for some positive jump bound the points reachable within $K$ from the lower circle by jumps smaller than the bound form a relatively clopen subset missing the upper circle. Adjoin the lower circle to that subset and the upper circle to its complement in $K$. The resulting disjoint compact blocks have positive separation. The piecewise linear separation argument of [L19](../../../lemmas/topology/L19-exterior-separation.md) gives a loop winding once between them and missing $K$, a contradiction. $\square$

**Local use without a square-free premise.** Certify a nonzero degree on one latitude and rule out the prescribed crossing in the band. Then $D$ must vanish somewhere in the band, giving a square of side at least $\min_B |Q-P|>0$. This last bound follows from compactness and injectivity. If the degree is zero the inference fails. On a circle of radius one the two signed depths both equal $1-\sqrt{3-2\cos(2\pi u)-2\sin(2\pi u)}$ for the usual counterclockwise clock. On $[1/2,3/4]$ they are negative, the degree is zero, and there is neither a square nor an interior crossing in that band.

## 2. The same strict component can be chosen first

Assume now that $D$ is nonzero on $A$ and its winding on a generator is nonzero. Write $E$ for the open set of strict chords, $I_n=[1/n,1-1/n]$ and $B_n=S^1\times I_n$ for $n\ge3$.

Call a component of $E$ sufficient at stage $n$ if for **every** continuous $\lambda:B_n\to I_n$ it contains a compact connected solution of the equation in §1 spanning $B_n$. The solution may depend on $\lambda$.

The set $K_n=\{a\in B_n:D(a)/\|D(a)\|\in e(I_n)\}$ is compact and contained in $E$. Components of $E$ are open since the cylinder is locally path connected. Hence only finitely many components meet $K_n$, partitioning it into disjoint compact pieces $K_{n,j}$.

Suppose none were sufficient. For each piece choose a continuous prescription on the whole band that defeats that component. Patch the prescriptions together so that the combined one agrees with the chosen value on each piece. For example take disjoint open neighborhoods of the pieces, and on each blend its prescription with the constant $1/2$ using a continuous weight equal to one on the piece and zero off its neighborhood. Distance to the piece gives such a weight. The interval $I_n$ is convex. Any exact solution lies in $K_n$, so a connected crossing for the combined prescription is contained in one piece, contradicting the choice there. Section 1 thus gives a nonempty finite set of sufficient components.

These finite sets are nested. Extend a prescription on $B_n$ to $B_{n+1}$ by clamping the gap to $I_n$. A crossing for the extension contains a subcontinuum crossing $B_n$. Indeed, take finite chains of vanishing mesh in the connected compact crossing between its ends. Keep the portion from the last visit at or below the lower level before the first visit at or above the upper level. A Hausdorff limit lies inside the smaller band, touches both levels and is connected by the same chain argument. The endpoint overshoots vanish. This proves nesting. Choose a single component $E_*$ sufficient at every stage.

## 3. Passing to the open cylinder

Fix any continuous $\lambda:A\to[0,1]$. On $B_n$ clip the target values into $I_n$. Choose a corresponding crossing in $E_*$, then successively choose nested subcrossings in $B_{n-1},\ldots,B_3$ by §2. Each subcrossing still uses the same stage-$n$ clipped target.

Pass to a diagonal subsequence with Hausdorff limits $C_k$ in each fixed $B_k$. Each is compact, connected and spans $B_k$. Inclusion survives the limit, so $C_k\subseteq C_{k+1}$. To see connectedness of each limit, a separation by disjoint open sets covering the limit would separate all sufficiently late compact crossings. Since the clipping error is at most $1/n$ and $D$ is nonzero on each fixed band, every point of $C=\bigcup_{k\ge3} C_k$ solves the exact direction equation. This connected family approaches both gap ends and lies in $\overline{E_*}\cap A$, with closure relative to noncollapsed chords. When $0<\lambda<1$ throughout, $C$ is strict and lies in $E_*$ itself since components are relatively closed in $E$.

## 4. Consequences and failure modes

- **Missed observer.** Take $\lambda=1/2$. On the resulting connected strict family [L21](../../../lemmas/topology/L21-connector-coverage.md) forces every continuous shrinking assignment to cover every interior observer. A miss on the full balanced strict locus therefore suffices for square existence. By the [bit criterion](Connector_criterion.md) it is enough to separate the two collars continuously on that locus.
- **Single contacts.** The choices 0 and 1 give two connected families in the relative closure of the same component. The [arc covering argument, §2](L12_returns.md) applies to each. The [L16](../../../lemmas/topology/L16-contact-winding.md) and [L22](../../../lemmas/topology/L22-coupled-winding.md) integers agree across both because this closure is connected and weak. Common indices still do not force a common noncollapsed limit.
- **Why the target must extend.** On strict bases alone one can declare $\lambda=(1+\rho)/2$. This is continuous there and strictly larger than $\rho$ everywhere there. It cannot be used as a target on a compact band with values uniformly inside $(0,1)$ unless it has such an extension. Allowing the value 1 on the boundary also allows a contact solution.
- **Limits of the inference.** At a fixed gap the family need not be a single chord. No continuous parametrization of the exact solution set, shared base for different ratios, or lower side bound at collapse follows. Even all ratio values through a point can come from separate chords. Compare [the arrowhead](Arrowhead_Review.md). The [comb](Comb.md) defeats fixed normalized connectors on all strict bases taken together. Its construction imposes no equal-depth constraint.

**Remaining obstruction.** Find a continuous end-separating bit on a chosen exact ratio locus for every Jordan curve, or rule out one strict component supporting all the prescribed families. The proof has reduced what must be observed. It has not supplied that separation.
