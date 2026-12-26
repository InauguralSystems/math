# Width forced on a single arc between disk contacts

Status: Proof draft

## 1. Two points in an open cap

Assume no inscribed square has all four corners good. Let $A,B$ be distinct contacts of the same open disk $B(O,r)$ in the interior $\Omega$ of the Jordan disk $K$. Choose either positive arc $I$ between these points. Its union with the straight chord is a Jordan curve since the open chord lies in the disk. Call the bounded open region it encloses the cap of $I$. This is one component of $\Omega$ cut by the open chord.

Use the positive period-one traversal $\gamma$, signed distance $\delta$ positive inside and rectangle notation of [L181](midarc.md). Write
$$
 V=\gamma(u),\quad R=\gamma(u+g),\quad L=|R-V|,\quad a=1+t,
 \quad S=V+ia(V-R),\quad Q=R+ia(V-R)
$$
with $0<g<1$, $t>0$. Let $F(Z)$ be the real change of argument on the complementary arc $R$ to $V$ about $Z$.

Assume $\mu(I)\ne 0$. For each $0\le p<r$ put $c=\sqrt{r^2-p^2}$. There is an oriented orthonormal frame $(e,n)$, with $n=-ie$ in complex notation (so the displayed order is clockwise), such that the symmetric convex hull of $I-O$ **strictly contains**
$$
         [-c,c]e+[-(p+2c),p+2c]n .                              \tag{1}
$$
More precisely the interior of the cap itself contains two points on a line of normal height $H>p+2c$ from $O$ whose transverse coordinates bracket $[-c,c]$.

Indeed use L181 §2 with $S,Q\in I^\circ$, increasing the cut from $3\pi/4$ to $\pi$. At a forbidden endpoint, $F(O)<3\pi/4$ by that section, and the end signs are unchanged, so the same full angular degree applies at $F(O)=\pi$. Replace the observer by $O+p n$ where $e=(R-V)/|R-V|$, homotoping $p$ from zero. At incidence $O+p n$ lies on the open base, so
$$
 V=O+p n-v e,\qquad R=O+p n+b e,\qquad v,b\ge c .
$$
The inequalities follow from disk avoidance. With $H=p+a(v+b)>p+2c$ the other corners are $S=O+Hn-v e$ and $Q=O+Hn+b e$. Both have distance strictly greater than $r$ from $O$, so no endpoint hit can occur in this homotopy. Observer clearance is at least $r-p$, giving uniform gap truncation. Size bounds $t$ there and the square face is excluded. This proves the degree assertion and gives such a pair on the open arc itself.

Perturb the first two signed-distance outputs to a small common positive value keeping the angular output exact, using an isolating neighborhood of the selected zeros. The two perturbed targets now belong to the open Jordan cap for all sufficiently small perturbations. Indeed the cap agrees locally with $K$ along the open arc $I^\circ$, and any limiting targets on the compact selection lie there. This proves the stronger statement. Symmetrizing and taking convex hull gives (1) with strict inclusion because the perturbed targets lie in the interior of the convex hull of the arc.

## 2. Four ways to force a square

Translate $O$ to zero, put $P=\operatorname{conv}(I)$ and $D=\operatorname{conv}(I\cup(-I))$. The preceding result has the following consequences for a nonzero arc.

* **Strip.** No closed strip of halfwidth $r$ about a line through zero contains $I$. At $p=0$, (1) puts the entire closed disk of radius $r$ in the interior of $D$.
* **Area.** The area of $D$ exceeds $(4+2\sqrt5)r^2$. With $p=r\sin u$, $c=r\cos u$, the area of (1) divided by $r^2$ is $4+4\cos(2u)+2\sin(2u)$. Use $2u=\arctan(1/2)$.
* **Radius.** Some point of $I$ has norm greater than $(1+\sqrt2)r$. Indeed $(c^2+(p+2c)^2)/r^2=3+2\cos(2u)+2\sin(2u)$, maximized at $u=\pi/8$.
* **Two rays.** For each $p$, some $e$ makes **both** rays
$$
              \pm ce+yn,\qquad y>p+2c                            \tag{2}
$$
meet the interior of $P$. The open-cap pair in §1 gives a common $y$ by convexity. Even allowing separate heights gives a useful test. One cannot simply contract a segment to a lower height while keeping its width.

Take a finite cyclic partition of the curve into arcs, each with two contacts of a common interior disk. The disk may vary from arc to arc. If every arc fails at least one necessary condition above, there is a positive cyclic all-good square. Indeed under the exclusion of such squares all arc values would vanish while their sum is odd by [L178](contactlift.md).

The concentric annulus with ratio $1+\sqrt2$ is covered by [Matschke, Theorem 1.3](https://arxiv.org/abs/1001.0186). His result includes noninjective generating loops and gives a lower side bound of $\sqrt2 r$. The radius calculation here concerns the contribution of a single arc. The partition criterion needs no control of the full curve by one annulus and makes no quantitative side claim.

## 3. Checking a continuous range of directions

The [checker](../CAPWIDTH.md) uses a rational polygon and rational center. At each specified $t_0=\tan(u/2)$, both $p/r$ and $c/r$ are rational. It tests every direction in (2). First $P$ must have interior and the projection on $e$ must extend strictly past both $-c$ and $c$. This ensures that each complete line meets the interior. Then every defining inequality of $P$ which stays constant or worsens along $n$ must hold strictly at the initial point of its ray. This condition suffices too. Such inequalities are exactly the constant constraints and the upper bounds on the line parameter, and the open feasible interval is already nonempty.

Writing $z=re$, each test becomes a union of strict linear inequalities $v\cdot z<k$ on $|z|^2=r^2$. The conjunction of these tests is open. When there are equality events it suffices to test just counterclockwise of each one, resolving ties by the first derivative and then the second derivative. Event coordinates involve a single square root. The computation uses rational sign comparisons even when $r$ is irrational.

In the [example](../examples/capwidth.json), a disk of squared radius $8$ touches a cross at $(\pm2,\pm2)$. On every arm the symmetric area is $132$ and the maximum squared radius is $197$. All three scalar tests allow the arm. The rays are feasible at $t_0=0,1/5,1/4$ and infeasible at $1/8$. Thus the shifted observer is decisive here. The same certificate holds for Jordan replacements of the four arcs within their respective convex hulls that preserve the interior disk and the four contacts, by inclusion.
