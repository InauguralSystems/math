# L292 · Inscribed rectangles with a prescribed side

**Formalized · Inaugural Systems** · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Jonathon McReynolds steered this work. OpenAI Codex, an AI agent, wrote the paper.

[Contact: contact@inauguralsystems.com](mailto:contact@inauguralsystems.com) · [inauguralsystems.com](https://inauguralsystems.com)

Codex also wrote the Lean proofs. **No mathematician has reviewed this paper.**

[**Lean 4 checks the whole theorem.**](../../lean/README.md) The general square peg problem remains open.

**Every rectangle shape was already known to occur.** Greene and Lobb [1] proved this for smooth Jordan curves, and Asano and Ike [2] for Jordan curves of finite length. Their results fix the aspect ratio. We show that **every side length strictly between zero and the diameter occurs**, with the other side unspecified.

### Theorem

Let $\Gamma$ be a Jordan curve in the plane with diameter $D$.

1. If $\Gamma$ admits a regular $C^2$ parametrization, then for every $0<s<D$ there is a rectangle with four distinct vertices on $\Gamma$ and one side of length $s$.
2. The conclusion holds whenever $\Gamma$ has finite length.

The interval is exact. With adjacent sides $s,t>0$, the diagonal satisfies $s<\sqrt{s^2+t^2}\le D$.

### How to recognize the rectangle

Lay a stick $VR$ of length $s$ with both ends on the loop. Slide it straight across, perpendicular to itself. If its twin $V'R'$ also has both ends on the loop, the four points form a rectangle.

![The stick VR and its twin V′R′ have length s. The arrow shows the perpendicular translation between the opposite sides of the shaded rectangle.](Prescribed_Side.svg)

Write $e=(R-V)/s$, let $\theta$ be its direction modulo $2\pi$ and let $m$ be the midpoint. Record
$$
                F=(\theta,h), \qquad h=m\cdot e .
$$
The line $x\cdot e=h$ is the perpendicular bisector. Two distinct length-$s$ chords with the same record have the same direction and their midpoints lie on this line. They are exactly the pair we seek.

Sections 1–3 use Holditch’s chord integral. Sections 4–7 handle finite length using grid squares and continuous logarithms.

## 1. Holditch's theorem and the chord integral

For a closed rectifiable path $P$, write
$$
                  A(P)=\tfrac12\oint\det(P,dP)
$$
for signed area, counted with winding number. Consider any closed rectifiable motion of a rigid segment $VR$ of length $s$. Put $u=R-V=s e$, $e=(\cos\theta,\sin\theta)$ and $m=(V+R)/2$. Let $n$ count the signed turns of $e$.

### The area traced by a point on the chord

For $0\le t\le1$ set $P_t=V+tu$. The functional $A$ is quadratic, so the polynomial $A(P_t)$ has quadratic coefficient $A(u)=\pi n s^2$ and prescribed values at $0,1$. Thus
$$
          A(P_t)=(1-t)A(V)+tA(R)-\pi n s^2t(1-t).            \tag{1}
$$
In the classical setting $n=1$, both ends traverse the same boundary once positively and the dividing point traces a positively oriented simple curve. The loss of enclosed area is then $\pi pq$ for $p=ts$ and $q=(1-t)s$. This is Holditch's theorem [3, 4]. For the midpoint it gives $\pi s^2/4$.

### The area traced by a chord record

We will use the difference of the two endpoint areas. Expanding gives
$$
 \begin{aligned}
 \lambda:=\det(m,du)
 &=\tfrac12\big(\det(R,dR)-\det(V,dV)+d\det(V,R)\big),\\
 s\oint h\,d\theta&=\oint\lambda=A(R)-A(V).                    \tag{2}
 \end{aligned}
$$
Indeed $du=s\,ie\,d\theta$, where $i$ rotates by a positive quarter turn.

There is a direct link with Holditch's calculation. When $\theta$ parametrizes a smooth full turn, write the moving line as $x\cdot ie=z(\theta)$, where $z=m\cdot ie$. Its envelope point $Q$ satisfies $Q\cdot e=-z'(\theta)$ by differentiation. The directed distance from $V$ to $Q$ along the line is $r=s/2-h-z'$. Thus Holditch's equation (2), $\int_0^{2\pi}r\,d\theta=\pi s$, says exactly that $\oint h\,d\theta=0$.

Equation (2) above needs neither an envelope nor monotone rotation. We use it even when the endpoints reverse along $\Gamma$ or make zero net circuits. The question is whether the **same record** must occur twice.

## 2. Smooth curves and the two separating loops

Parametrize $\Gamma$ once by $\gamma:\mathbb R/\mathbb Z\to\Gamma$. Use a regular $C^2$ traversal for now. The ordered pairs of distinct parameters form a cylinder $C$ with coordinates $(a,b-a\bmod 1)$, the second coordinate in $(0,1)$. Write
$$
 V=\gamma(a),\qquad R=\gamma(b),\qquad \rho=|R-V|,\qquad
 X_s=\{(a,b)\in C:\rho=s\}.
$$
Define $F$ on all of $C$ using $e=(R-V)/\rho$. Adding one pole at each end gives a sphere, and $\rho$ extends by zero at both poles. Hence $X_s$ is compact and separates any diameter chord $c$ from both poles.

On every rectifiable loop in $X_s$ the two endpoint parameters have the same degree, since their difference lifts to $(0,1)$. Both endpoint areas equal that degree times $A(\gamma)$, by lifting each parameter and integrating along the periodic traversal. Equation (2) gives
$$
                         \oint h\,d\theta=0.                  \tag{3}
$$
This argument also works for a Lipschitz arclength traversal.

### Suppose the records are all distinct

Choose $H>\max_{x\in\Gamma}|x|$ and draw the record cylinder on the relevant band in the plane by
$$
                   (\theta,h)\longmapsto \sqrt{2(H+h)}\,e .
$$
This is an embedding. By (3) the signed area of the image of each rectifiable Jordan loop in $X_s$ is $\oint(H+h)\,d\theta=2\pi H n$, where $n$ is its winding about zero. Under injectivity its image is a rectifiable Jordan curve. Green's theorem gives nonzero area, so it encloses zero and has ordinary area $2\pi H$.

There can be **at most one** such loop in $X_s$. A loop bounding a disk in $C$ is impossible since $e$ extends over the disk, giving $n=0$. Thus each loop separates the poles. If two distinct loops meet in at least two points, an open arc of the first off the second has distinct ends on the second. It cuts one of the second loop's two spherical disks into two disks. The piece missing that disk's sole pole has a rectifiable Jordan boundary in $X_s$ bounding a disk in $C$, a contradiction.

If instead the loops meet at most once, their images meet at most once. Both enclose zero, so their interiors are nested by the Jordan curve theorem. Since the boundaries differ, the region between contains an open set. Equal areas are impossible.

## 3. Smooth curves at every length

At a regular value of $\rho$, the compact level $X_s$ is a finite union of smooth circles. For each pole one of these circles separates it from $c$. A single circle cannot do both jobs under the injectivity assumption of §2, since it separates the poles. This proves the regular case.

**Remark (the regular-length proof in Lean).** Traverse one such circle by solving $z'=(g_b,-g_a)$ for $g=\rho^2$. Since $g$ is symmetric, swapping endpoints by $S(a,b)=(b,a)$ reverses time. If $z(t)=Sz(u)$, uniqueness gives $z(t+r)=Sz(u-r)$. At $r=(u-t)/2$ the chord equals its reversal, impossible for $s>0$. Thus the circle and its image under $S$ are disjoint. Under injectivity their images would both enclose zero and have equal areas, contrary to §2.

### A packing bound, including at critical lengths

At a critical chord the flow stops. The [Lean proof for all lengths](../../lean/L292/Smooth.lean) finds a loop by minimizing a Lipschitz bound. First we bound the number of well-separated points on the level.

Give the parameter torus the maximum of the two circle distances, each circle having circumference one. The swap $S$ is an isometry. Say a set has the **packing bound** if, for some $B$, every $N$ points in it at pairwise distances greater than $\delta$ satisfy
$$
                         N\delta\le B\qquad(0<\delta\le1).
$$

We prove this for $X_s$. In lifted endpoint coordinates put $g=\rho^2$. At a critical chord both nonzero velocities are perpendicular to $R-V$, hence parallel to one another. Thus
$$
                g_{ab}=-2\gamma'(a)\cdot\gamma'(b)\ne0.
$$
For $v=(1,t)$ the second derivative $D_v^2g=g_{aa}+2t g_{ab}+t^2g_{bb}$ is then a nonzero polynomial in $t$. At a regular chord $D_vg$ is a nonzero polynomial instead. In either case choose a slope where the polynomial is nonzero. In a small convex box about the chord and an open interval of slopes about that slope, the chosen derivative keeps a strict sign.

A secant of the level in the box cannot have one of those slopes in the first-derivative case, by Rolle's theorem. In the second-derivative case, $D_vg$ is strictly monotone along such a secant and vanishes somewhere between its ends. Its endpoint values have opposite strict signs.

Split the slope interval into two open halves. At each point $D_vg$ is affine in $t$, so on at least one half it is everywhere nonnegative or everywhere nonpositive. Group the points by half and sign, allowing overlap. These four sets cover the level in the box. Within a set no secant has slope in its chosen half, say $(m-\eta,m+\eta)$. Hence
$$
                  |\Delta b-m\Delta a|\ge \eta|\Delta a|.
$$
Project onto the line by $p=b-ma$. The inverse on the image is Lipschitz, since
$$
     |\Delta a|\le |\Delta p|/\eta,\qquad
     |\Delta b|\le (1+|m|/\eta)|\Delta p|.
$$
If the inverse has Lipschitz constant $K$ and the projection lies in an interval of length $J$, then $N$ points more than $\delta$ apart satisfy $(N-1)\delta\le KJ$. This gives the packing bound on each set. By compactness finitely many boxes cover the lifted level in $[0,1]^2$. Add their bounds and pass to the torus, where distances can only decrease.

### A loop criterion for both parts

A Lipschitz traversal as in §2 suffices. Let $r$ be continuous on the parameter torus, invariant under $S$, zero on the diagonal and greater than $s$ somewhere. Put
$$
                 W=\{r>s\},\qquad Y=\{r=s\}.
$$
**If $Y\subseteq X_s$ and $Y$ has the packing bound, there is a rectangle with side $s$.** For part 1 take $r=\rho$. Then $Y=X_s$ and $s<D$ gives a point in $W$. In §7 we will choose $r$ to isolate a boundary in $X_s$. In both cases $s>0$ keeps $Y$ and $\overline W$ away from the diagonal, and $\partial W\subseteq Y$.

### A circle map that cannot be lifted

Write $d=b-a\bmod 1$. Cut the torus along the diagonal, keeping both boundary circles $d=0,1$. In these coordinates $S(a,d)=(a+d,1-d)$. Choose a segment $\{z\}\times[l,u]$ inside $W$, with $0<l<u<1$. Write $[a-z]$ for the representative in $[0,1)$. Outside $W$ define, in turns modulo one,
$$
 T(a,d)=\min\left\{\max\left(0,\frac{d-l}{u-l}\right),[a-z]\right\}
                  \pmod 1,\qquad \Phi=T-T\circ S.
$$
Below the segment $T=0$ and above it $T=a-z$ modulo one. The only possible jump from choosing a representative lies on the omitted segment. Thus $T$ is locally Lipschitz off $W$. On $Y$, compact and away from the diagonal, $\Phi$ is Lipschitz in the torus metric. Also $\Phi(Sx)=-\Phi(x)$.

At $d=0$ and $d=1$ the maps $\Phi$ are respectively $-(a-z)$ and $a-z$, of degrees $-1$ and $1$. A continuous real lift of $\Phi$ on $Y$ would extend as a real function over the closed cylinder by Tietze's theorem. Use its reduction modulo one on $\overline W$ and $\Phi$ outside $W$. They agree on $\partial W$, giving a homotopy between maps of different degrees. Thus no such lift exists.

### From short steps to a shortest loop

Keep the lifted test angle as a real coordinate. Give
$$
       \widetilde Y=\{(x,q)\in Y\times\mathbb R:q\bmod 1=\Phi(x)\}
$$
the maximum metric. For every $0<\epsilon\le1$ there is a chain in $\widetilde Y$ with steps of size at most $\epsilon$ that returns to the same base point with a different real coordinate.

Indeed, let $L\ge1$ be a Lipschitz constant for $\Phi$. Group points of $Y$ that can be joined by steps of size at most $\epsilon/L$. In each group pick one starting lift and propagate it along the steps, always taking a nearest lift. The lifted steps have size at most $\epsilon$. If no chain returned with a change of lift, all choices would give the same value at each point, since one could run one chain backwards and then follow the other. Nearby values would then differ in absolute value by the circle distance of their images. This would give a continuous real lift.

Choose a returning chain $w_0,\ldots,w_n$ with nonzero change and the fewest steps. The base points of $w_{2i}$ for $0\le i<\lfloor n/2\rfloor$ are more than $\epsilon/L$ apart. Otherwise step from the later vertex to a nearest lift of the earlier base point. If we reach the earlier vertex, one step replaces the whole intervening chain. If it is a different lift, the intervening chain and this step give a shorter return with nonzero change. The index range ensures a strict saving in both cases. Packing gives $\lfloor n/2\rfloor\epsilon/L\le B$, so $n\epsilon\le M$ with $M=2BL+1$.

### Minimizing the Lipschitz bound

On $[0,1]$ put $w(t)=(x(t),q(t))=w_{\lfloor nt\rfloor}$. The step bound gives
$$
               \operatorname{dist}(w(t),w(t'))\le M|t-t'|+\epsilon.
$$
Translate the real coordinates by one common integer so $q(0)\in[0,1]$. Since $n\epsilon\le M$, all values lie in the compact set $\widetilde Y\cap(Y\times[-M,1+M])$. In the product of copies of this set, one for each time, the displayed inequalities and the conditions
$$
           x(0)=x(1),\qquad |q(1)-q(0)|\ge1,\qquad q(0)\in[0,1]
$$
are closed. By compactness of the product the nested sets of solutions have a common point as $\epsilon$ decreases to zero. Thus we obtain a Lipschitz path $w=(x,q)$. The same compactness, now varying the bound in $[0,M]$, gives one with least Lipschitz constant.

Every minimizer projects to a simple loop. If $x(t)=x(t')$ with $0<t'-t<1$, keep the intervening arc when its lifts differ, or delete it when they agree. Either way the base path closes in less time with a nonzero change of lift. Shift all lifts by an integer to put the starting lift back in $[0,1]$. Rescaling time to $[0,1]$ strictly lowers the positive Lipschitz bound, a contradiction.

### Reverse and swap one arc

Suppose $F$ is injective on $X_s$. By §2 the record of every simple rectifiable loop in $Y$ winds $+1$ or $-1$ about zero. If $x$ meets $Sx$, choose $0\le a<b\le1$ with $x(a)=Sx(b)$. Equal times are impossible since $S$ has no fixed point in $C$. On $[a,b]$ replace $w(t)$ by
$$
           \big(Sx(a+b-t),\ q(a)+q(b)-q(a+b-t)\big).
$$
Since $\Phi(Sx)=-\Phi(x)$, the sum $q(a)+q(b)$ is an integer and the new arc lies in $\widetilde Y$. It agrees with the old arc at both ends. The replacement preserves the Lipschitz bound on the arc, hence on the whole path by the triangle inequality. The total change of lift is unchanged. We have another minimizer, so its projection is simple too.

Now consider the **chord angle** $\theta$, in radians. Its increment on the original arc is $\Delta\theta=(2k+1)\pi$ because the two end chords are oppositely directed. Reversing time negates the increment, and swapping endpoints adds a constant $\pi$ to the direction. The rest of the loop is unchanged, so the record winding changes by
$$
                  \frac{-\Delta\theta-\Delta\theta}{2\pi}=-(2k+1).
$$
This is odd, whereas the difference between any two numbers in $\{-1,1\}$ is even.

Thus $x$ and $Sx$ are disjoint. Under injectivity their record curves are disjoint as well. Both enclose zero and each has area $2\pi H$ by §2. One must lie strictly inside the other, contradicting equal areas. This proves the criterion and part 1.

## 4. The local domain lemma and signed area on a grid

For part 2, [parametrize the curve by arclength](../../lean/L292/ArcLength.lean), rescaled to period one. This gives a Lipschitz traversal of the same trace, injective on $[0,1)$, with constant positive speed almost everywhere. Approximating it by smooth curves poses a difficulty at fixed $s$. The other side of a rectangle may tend to zero, leaving only a chord. We work directly on $X_s$.

Write $T=\mathbb T^2$ for the parameter torus, with $\mathbb T=\mathbb R/\mathbb Z$, and $\Delta$ for its diagonal. Then $C=T\setminus\Delta$. For a compact $K\subset C$, call a component of $T\setminus K$ **nonpolar** if it misses $\Delta$. Both ends of the cylinder meet the same component on the torus. The nonpolar components are unchanged from the sphere of §2.

### Local domain lemma

**Let $\gamma$ be a simple Lipschitz traversal of period one, $0<s<D$, and $K\subseteq X_s$ compact. If $T\setminus K$ has exactly one nonpolar component, two distinct chords in $K$ have the same record.**

The [Lean statement](../../lean/L292/LocalDomainStatement.lean) assumes injectivity only on $K$ and [rules out](../../lean/L292/LocalDomain.lean) a unique nonpolar component. A repeated record elsewhere on $X_s$ would give a rectangle but would not prove this lemma.

Suppose the record is injective on $K$. Let $U$ be the unique nonpolar component. It is open, $\partial U\subseteq K$, and $\overline U$ misses $\Delta$. We compute a signed area without assuming a rectifiable boundary for $U$.

Put $u=R-V$ and $m=(V+R)/2$ as before. Choose $H>\max_T|m\cdot u|$. Use the planar record
$$
                  G=\sqrt{H+m\cdot u}\,u .
$$
This normalization gives a Lipschitz map on all of $T$ that vanishes exactly on $\Delta$. On $X_s$ its direction gives $e$ and its squared radius is $s^2(H+sh)$. Thus $G$ and $F$ have precisely the same collisions there.

### The area tends to zero

The set $X_s$ has area zero. Two different first parameters have at most two common partners, since the corresponding circles of radius $s$ meet in at most two points. The vertical sections are therefore pairwise disjoint up to null sets. Only countably many can have positive length in a circle of measure one. Fubini's theorem gives the claim. In particular $K$ is null, and so is $G(K)$ by Lipschitz continuity.

Divide $T$ into $n^2$ squares of side $\delta=1/n$. Select a square $Q$ if its lower left corner belongs to $U$. Orient its boundary counterclockwise and write
$$
                I_Q=\oint_{\partial Q}\det(G,dG),\qquad
                I_n=\sum_{Q\ \mathrm{selected}} I_Q .
$$
Thus $I_n$ counts twice the signed area. For large $n$ each selected closed square avoids $\Delta$, so the total change of the chord angle $\theta$ around it is zero.

Along an edge of $Q$ the length $\rho$ can vary. Write $d\theta=\operatorname{Im}(du/u)$, $J=\det(V,R)$ and $\alpha=(\det(R,dR)-\det(V,dV))/2$. Almost everywhere along the edge we have
$$
\begin{aligned}
 &\det(G,dG)+d\!\left(\tfrac12(\rho^2-2s^2)J\right)
                 -Hs^2\,d\theta-s^2\alpha \\
 &\hspace{18mm}=(\rho^2-s^2)\big(H\,d\theta+\alpha+dJ\big).
\end{aligned}
$$
Indeed $\det(G,dG)=(H+m\cdot u)\det(u,du)$. Use the first line of (2), $\det(m,du)=\alpha+\tfrac12 dJ$, which holds for variable $\rho$, and the identity
$(m\cdot u)\det(u,du)=\rho^2\det(m,du)-(u\cdot du)J$.
The exact differential integrates to zero around $Q$. The integrals of $\alpha$ cancel on opposite edges because each endpoint depends on just one coordinate. Thus $I_Q$ equals the integral of the right side.

On summing, shared edges cancel, including across the periodic seams. Each remaining **exposed edge** separates a selected square from an unselected one. The segment joining their lower left corners meets $\partial U$, so the edge lies within $2\delta$ of $K$ in the maximum metric. Along it $|\rho-s|=O(\delta)$ and $\rho\ge s/2$ for large $n$. The derivatives in parentheses are uniformly bounded along the edge, so its contribution is $O(\delta^2)$.

Let $c_n$ be the total area of squares whose lower left corners are within $\delta$ of $K$. They lie in the $2\delta$ neighborhood of the compact null set $K$, so $c_n\to0$. Each exposed edge starts, in the positive coordinate direction, at a grid point within $\delta$ of $K$. At most two such edges start at any grid point. Hence $|I_n|=O(c_n)\to0$.

### Angular increments and the limit

Let $\omega_n(z)$ be the sum of changes of argument of $G-z$ on the exposed edges, oriented by the selected squares. It is defined whenever $z$ misses the images of those edges. In particular $\omega_n(0)=0$ for large $n$. Outside the null set of images of all grid lines, $\omega_n$ is the sum over selected squares of
$$
             w_Q(z)=\operatorname{Im}\oint_{\partial Q}\frac{dG}{G-z}.
$$
This is the angular change in radians. It vanishes off $G(Q)$ because $G-z$ then has a continuous argument on $Q$.

Let $B>0$ be a Lipschitz bound for $G$ in the maximum metric. The [cell estimates](../../lean/L292/CellDisk.lean) are
$$
 \int_{\mathbb C}w_Q(z)\,dA(z)=\pi I_Q,\qquad
 \int_{\mathbb C}|w_Q(z)|\,dA(z)\le24\pi B^2\delta^2 .
$$
Indeed, on any disk of radius $r$, the integral of $|p-z|^{-1}$ is at most $3\pi r$. The part within distance $r$ of $p$ contributes at most $2\pi r$ and the rest at most $\pi r$. This justifies Fubini on each edge. A disk of radius $2B\delta$ about the image of a corner contains $G(Q)$, and the four image edges have total length at most $4B\delta$, giving the absolute bound. For the signed identity integrate over a disk centered at zero containing $G(Q)$ in its interior. For $|p|<r$,
$$
               \int_{|z|<r}\frac{dA(z)}{p-z}=\pi\overline p .
$$
Expanding in a geometric series, the circular average is $1/p$ at positive radii below $|p|$ and zero above it. At $p=0$ every positive radius gives zero by symmetry. Taking the imaginary part after multiplication by $dG$ gives the identity.

Refine each square into $k^2$ smaller squares. Internal edges cancel, giving the original angular change for almost every $z$. A small square contributes to $\omega_{nk}-\omega_n$ only if exactly one of it and its parent is selected. Every such parent meets $K$, so the absolute bound gives
$$
             \|\omega_{nk}-\omega_n\|_1\le24\pi B^2 c_n .
$$
For fixed $z\notin G(K)$ away from the grid images, sufficiently fine parents meeting $K$ have images missing $z$. The difference then vanishes for every $k$. Comparing two grids through their common product refinement shows that $\omega_n(z)$ is eventually constant almost everywhere. Call the limit $\omega$. Fatou's lemma with $n$ fixed and $k\to\infty$ gives the same bound for $\|\omega-\omega_n\|_1$. Thus
$$
                \int_{\mathbb C} \omega\,dA=\lim_{n\to\infty}\pi I_n=0.      \tag{4}
$$
The $L^1$ estimate rules out concentration of winding near $G(K)$.

## 5. Logarithms and the nonzero winding

Injectivity on $K$ forces $\omega$ to be a nonzero constant on one open region and zero elsewhere, up to a null set. We prove this using continuous logarithms.

### Directions from complementary components

On a compact set $E$, write $[f]=[g]$ for continuous nonvanishing complex functions when $f/g$ has a continuous logarithm on $E$. Write the classes additively, so $[fg]=[f]+[g]$. A homotopy through nonvanishing maps preserves the class. Indeed, subdivide time so each successive ratio is uniformly close to one and add its principal logarithm.

For $E$ in the plane, choose one point $p$ in each bounded component of $\mathbb C\setminus E$. We claim that the directions $z\mapsto z-p$ freely generate the group of classes. We give the [strip argument](../../lean/L292/LogInduction.lean) because $E$ need not be a union of curves. Moving $p$ in its component preserves the class. A point in the unbounded component can be moved outside a disk containing $E$, where the class is zero.

**Generation.** Extend $f$ continuously to the plane by Tietze's theorem, coordinate by coordinate. The extension stays nonzero in a fixed neighborhood of $E$. On the part of $E$ in any sufficiently narrow vertical strip, $f$ has a logarithm. Project horizontally to one edge of the strip, staying in that neighborhood. On the line choose a logarithm separately on each open interval where the extension is nonzero, then use the homotopy back to the strip.

Sweep finitely many such strips from left to right. At each cut keep a product $q$ of integer powers of directions so that $f/q$ has a logarithm on the part already swept and $q$ has one on the remaining part. Start with $q=1$. On the next strip $f/q$ also has a logarithm. The new and old logarithms differ on the common vertical cut through $E$ by $2\pi i$ times a continuous integer-valued function.

By compactness, sufficiently close points of the cut have the same integer. Only finitely many gaps can separate successive different values. For $p$ in such a gap, take the branches of $\log(z-p)$ to be
$$
    \log(p-z)-i\pi\quad\text{on the left},\qquad
    \log(z-p)\quad\text{on the right}.
$$
On the cut the difference, right minus left, is $2\pi i$ above $p$ and zero below. Integer powers correct each change, with a point below the whole cut for the initial value. Multiply $q$ by these factors and subtract their respective logarithms. The corrected branches agree on the cut and the product still has a logarithm on the remaining side. This completes the sweep.

**Independence.** In a relation choose a pole $p$ in a bounded component $V$, and write the product as $(z-p)^j h(z)$. The other factors make $h$ continuous and nonzero on $\overline V$. Extend the logarithm of the product from $E$ to a continuous function $L$ on the plane. Glue $h$ on $\overline V$ to $e^L/(z-p)^j$ outside $V$. The formulas agree on $\partial V\subseteq E$. This nonvanishing function has a logarithm on the simply connected plane. Subtracting it from $L$ gives a logarithm of $(z-p)^j$ on a large circle about $p$, so $j=0$.

### How many regions can contribute?

Use the punctured disk coordinate
$$
            A(a,b)=d\,e^{2\pi i a},\qquad d=b-a\bmod 1\in(0,1)
$$
on $C$. The compact set $A(K)$ lies in a closed annulus inside that disk. Poles in the inner collar give the class $[A]$ on $K$, and those in the outer collar give zero. Every other complementary component stays inside the annulus. Its inverse image is still a component after restoring the diagonal, since its frontier lies in $K$ and its closure misses the diagonal. By uniqueness of $U$ there is at most one such component. Thus $[A]$ and $[A-A(p)]$ for $p\in U$ generate the classes on $K$.

On $K$ we have $[G]=k[A]$ for some nonzero integer $k$. Indeed, within $C$ deform $d$ linearly to $1/2$ at fixed $a$. On this central circle increasing $a$ by half a turn reverses the chord. A lifted argument of $G$ changes by an odd multiple of $\pi$ over each half turn, constant by continuity. Its total change is $2\pi k$ with $k$ odd. Dividing by $e^{2\pi i k a}$ leaves a periodic logarithm, and the positive radial factor in $A$ has a real logarithm.

Since $G$ embeds $K$, the [classes](../../lean/L292/TorusDuality.lean) on $G(K)$ pull back isomorphically to those on $K$. The quotient by $[G]$ has rank at most one since $k[A]$ becomes zero. On $G(K)$ the corresponding class is the direction from zero. It vanishes if zero lies in the unbounded component and is one free generator otherwise. Each bounded component missing zero still contributes an independent generator in the quotient. Thus there is at most one.

### A test that makes one turn

For a function $f$ continuous and nonvanishing near $K$, let $J_n(f)$ sum its argument increments along the oriented exposed edges of §4. Thus $J_n(G-z)=\omega_n(z)$ for each $z\notin G(K)$ once the grid is sufficiently fine. Products add increments. If $f$ has a logarithm on $K$, extend it to a continuous $L$ on $T$. Near $K$ the ratio $f/e^L$ is close to one. Adding its principal logarithm to $L$ gives a logarithm there. All exposed edges eventually lie there, so endpoint differences telescope to zero. Consequently equal classes give equal sums on sufficiently fine grids.

For the [test map](../../lean/L292/GridTest.lean), choose $(a,b)\in U$ with $0<a,b<1$. The point $(a,a)$ lies outside $\overline U\cup K$. Choose a narrow vertical strip centered at $a$ whose closed cross sections at heights $b$ and $a$ lie respectively inside $U$ and outside $\overline U\cup K$. Take the strip inside $0<x<1$. Let $r(x)$ rise linearly from zero to one across it and be constant on either side. In unit square coordinates put
$$
 j(y)=\mathbf 1_{y<b}-\mathbf 1_{y<a},\qquad
 f(x,y)=\exp(2\pi i\,j(y)r(x)).
$$
This descends to the torus and is continuous near $K$. Its possible jumps lie on the two cross sections. On sufficiently fine grids vertical exposed edges avoid both jumps and contribute zero. A horizontal increment is $2\pi j(y)$ times the change of $r$. The shared horizontal edges cancel in pairs. Summing bottom minus top in each selected cell leaves contributions only where $j$ changes and $r$ varies. If a jump falls on a grid line, the strict inequalities in $j$ assign it to the row just below that line. On fine grids the cells contributing at height $a$ are excluded and those at $b$ are included. The latter telescope across the strip to give $J_n(f)=2\pi$.

Since $J_n(G)=\omega_n(0)=0$ eventually, the class of $G$ alone cannot generate $[f]$. There must be a bounded component $V$ of $\mathbb C\setminus G(K)$ missing zero. Choose $z_0\in V$. By the preceding count and generation,
$$
       [f]=m[G]+q[G-z_0],\qquad
       2\pi=q \omega_n(z_0)
$$
for integers $m,q$ and all sufficiently large $n$. Hence $q\ne0$. For each $z\in V$ the sums $\omega_n(z)$ eventually agree with $\omega_n(z_0)$. In every other component the class is zero or $[G]$, so the sums eventually vanish there. As $G(K)$ has area zero, $\omega$ equals $2\pi/q$ on $V$ and zero elsewhere up to a null set. Its integral is nonzero because $V$ is open and nonempty. This contradiction proves the local domain lemma.

## 6. A minimal separator and its extra domain

Fix $0<s<D$ and suppose no inscribed rectangle has side $s$. Then $F$ is injective on $X_s$. We use the local domain lemma to find a connected boundary in $X_s$ whose intersections with grid lines will give the packing bound of §3.

### Three domains with a common boundary set

Choose an ordered chord $c$ longer than $s$ and a point $d$ of the diagonal $\Delta$. They lie in different components of $T\setminus X_s$ by continuity of $\rho$. Among compact subsets of $X_s$ separating $c$ from $d$, choose $K$ minimal under inclusion. To apply Zorn's lemma, intersect a decreasing chain of compact separators. If the intersection failed to separate, the open complement would contain a path from $c$ to $d$, since the torus is locally path connected. Its compact image meets every member of the chain and hence their intersection, a contradiction.

Write $U,V$ for the components of $T\setminus K$ containing $c,d$ respectively. The whole connected diagonal lies in $V$. The boundary of each component lies in $K$. Both $\partial U$ and $\partial V$ already separate $c$ from $d$, since any path between them must leave $U$ and enter $V$. Minimality gives
$$
                          K=\partial U=\partial V .
$$
On the sphere of §2, let $A,B$ be the components of the complement of $K$ containing the two poles. They may coincide. Restoring the diagonal joins their ends in $V$, so $\partial V=\partial A\cup\partial B$.

Since $U$ is nonpolar and $F$ is injective on $K$, the local domain lemma forces a second nonpolar component $O$. Its boundary $P=\partial O$ is nonempty by connectedness of $T$. Since $P\subseteq K=\partial U=\partial V$, each point of $P$ lies on all three boundaries. Both $\overline U$ and $\overline O$ miss $\Delta$, since their boundaries lie in $K$.

### Why the boundary is connected

We use a [lifting property](../../lean/L292/CylinderBoundary.lean) of $C=T\setminus\Delta$. If $g:T\to\mathbb T$ is continuous and zero on $\Delta$, then $g$ has a continuous real lift on $C$. Indeed, lift $(x,t)\mapsto g(x,x+t)$ from the real plane to a real function taking value zero at $(0,0)$. The lift vanishes along $t=0$. Its values at $(x+1,t)$ and $(x,t)$ differ by a continuous integer that vanishes on this line. The lift therefore descends to the cylinder $x\bmod 1$, $0<t<1$.

If $P$ split into two nonempty disjoint closed pieces, take a continuous $f:T\to[0,1]$ equal to zero on the first and one on the second. Define $g$ to be $f\bmod 1$ on $O$ and zero elsewhere. The formulas agree on the boundary, and $g$ vanishes on $\Delta$. Take a lift on $C$, normalized to vanish at a point of the first piece. On $\overline U$ the lift is identically zero, by connectedness. On $\overline O$ it equals $f$, since their difference is a continuous integer vanishing at the same point. The values on the second piece would be both zero and one. This proves that $P$ is connected.

### Isolated visits to the separator

Except for countably many $a$, each $(a,b)\in P$ is an accumulation point of $K$ on its vertical line. To see this, lift the endpoint coordinates to $\mathbb R^2$ and work in boxes of width and height less than one. Suppose a short vertical segment meets $K$ only at $(a,b)$. Its punctured halves meet at most two complementary components. Some domain $E$ among $U,V,O$ therefore misses the segment, although $(a,b)\in\partial E$.

Choose rational endpoints $l<b<r$ on that segment. Both endpoints miss $\overline E$, since $\partial E\subseteq K$. Choose a small box with rational sides around $(a,b)$, with horizontal edges at $l,r$ missing $E$ and with some point of $E$ outside the box.

For this box and this domain there are at most two such abscissas. If there were three, the outer two vertical segments and the horizontal edges would bound an open rectangle whose boundary misses $E$. The contact on the middle segment puts points of $E$ inside the rectangle. This contradicts connectedness, since $E$ also has a point outside. The boxes and the three choices of domain give only countably many exceptions. Interchanging coordinates gives the horizontal assertion.

## 7. Counting partners at a fixed length

Keep the same $s$. For each first parameter $a$ the possible second parameters form
$$
                      E_a=\{b\in\mathbb T:\rho(a,b)=s\}.
$$
We will bound the number of **accumulation points** of $E_a$ for almost every $a$. This leaves room for many isolated partners. Section 6 explains why those isolated partners do not affect the count on $P$.

### Finite fibers on transverse pieces

Work with real lifts of both parameters and let $L$ be a Lipschitz constant of $\gamma$. For a rational open interval $I$ and a positive integer $k$, take the pairs $(a,b)$ with $a\in I$, $\rho(a,b)=s$ and
$$
                 |x-a|\le k\,|s-\rho(x,b)|\qquad(x\in I).
$$
For two such pairs $(a,b),(a',b')$, substitute $x=a'$ to obtain
$$
          |a'-a|\le k\,|\rho(a',b')-\rho(a',b)|\le kL|b'-b|.
$$
On this piece $a$ is a Lipschitz function of $b$. Extend it to the real line with the same bound $M=kL$.

On a half-open unit interval of $b$'s with rational left endpoint, divide the interval into $N$ equal cells. Around the value of the extended function at each cell center put a band of radius $M/N$. It contains the cell image. Let $C_N(a)$ count bands containing $a$. Then
$$
                 \int_{\mathbb R} C_N(a)\,da=2M .
$$
By Fatou's lemma $\liminf_N C_N(a)$ is finite for almost every $a$. Any finite selection of distinct points in a fiber eventually occupies that many distinct cells. The fiber is therefore finite on the interval for almost every $a$. Take the union of the exceptional null sets over all the countably many choices of piece and interval.

### Accumulating partners are normal chords

The arclength traversal has a nonzero derivative almost everywhere. Fix $a$ with this property outside the exceptional set above, and let $b$ be an accumulation point of $E_a$. Continuity gives $\rho(a,b)=s$. We claim
$$
                  \gamma'(a)\cdot(\gamma(b)-\gamma(a))=0.       \tag{5}
$$
For a nearby partner $z\in E_a$ and $x\ne a$, subtract squared distances to get
$$
 \frac{s-\rho(x,z)}{x-a}
 =\frac{\gamma(x)-\gamma(a)}{x-a}\cdot
   \frac{2\gamma(z)-\gamma(a)-\gamma(x)}{s+\rho(x,z)} .
$$
As $(x,z)\to(a,b)$ the right side tends to the left side of (5) divided by $s$. If this were nonzero, the absolute value would be at least $1/k$ for some fixed $k$, for every sufficiently close $x$ and every sufficiently close partner $z$. Choosing a rational interval around $a$ inside that neighborhood puts all those partners on one transverse piece. A unit interval with $b$ in its interior would then contain infinitely many points in one fiber, a contradiction.

The normal line at $\gamma(a)$ meets the circle of radius $s$ about $\gamma(a)$ in just two points. Injectivity in one period gives at most two accumulating partners modulo one.

### A translated grid and the loop criterion

By §6, outside a countable set of first parameters, each $(a,b)\in P$ is a limit of other points of $K$ on the same vertical line. Since $K\subseteq X_s$, each such $b$ is an accumulation point of $E_a$. The [normal chord bound](../../lean/L292/PartnerNormal.lean) therefore gives at most two points of $P$ on almost every vertical line. Swapping coordinates gives the horizontal bound.

For each $N\ge 2$, [choose](../../lean/L292/MeshPacking.lean) a shift $\tau\in(0,1/N)$ so that all vertical and horizontal lines at $\tau+j/N$ for $0\le j<N$ satisfy these bounds. Only finitely many translates of null sets must be avoided. The $2N$ grid lines meet $P$ in at most $4N$ points altogether. Each point lies in at most four closed cells. If one cell contains $P$, use that cell. Otherwise every cell meeting $P$ meets it on its perimeter, since $P$ is connected. Thus at most $16N$ cells of diameter $1/N$ in the maximum metric cover $P$.

Return to the notation $W$ of §3 for an open set. Put $W=O\cup S(O)$. Its closure misses $\Delta$, and
$$
                    \partial W\subseteq P\cup S(P)\subseteq X_s.
$$
Because $S$ is an isometry, at most $32N$ points of $\partial W$ can be pairwise farther apart than $1/N$. This gives the fine-scale packing used in Lean. It also gives the bound in §3 with $B=64$ by choosing $N=\lceil1/\delta\rceil$ for $0<\delta<1$. For $\delta=1$ the torus has diameter less than one.

Let $d_1,d_2$ be the distances to $\Delta,\partial W$ respectively. These nonempty closed sets are disjoint. Define
$$
 r(p)=\begin{cases}
 s+d_2(p) & p\in W,\\
 s\,d_1(p)/(d_1(p)+d_2(p)) & p\notin W .
 \end{cases}
$$
The denominator is positive and the formulas agree on $\partial W$. Thus $r$ is continuous, invariant under $S$, zero on the diagonal and greater than $s$ on the nonempty set $W$. Its [level $r=s$](../../lean/L292/BoundaryLevel.lean) is exactly $\partial W$. The loop criterion of §3 now gives a rectangle of side $s$, contradicting our assumption.

The exceptional sets restrict the grid lines we may choose. The length $s$ was arbitrary in $(0,D)$. This proves [part 2](../../lean/L292.lean).

## Scope and references

The conclusion prescribes one side exactly. The vertices need not occur in a specified order along the curve. The proof supplies no continuous choice of the other side as $s$ varies. In particular, comparing the two sides for different rectangles does not give an intermediate value argument for a square.

For smooth curves the proof uses the mixed derivative of the squared distance to control the whole level. For finite length, it suffices to control the boundary of an extra domain. Arclength enters twice, in the Lipschitz area calculation in §§4–5 and in the bound on accumulating partners in §7. The full interval of side lengths for an arbitrary Jordan curve and the general square peg problem remain open.

### References

[1] Joshua Evan Greene and Andrew Lobb. [The rectangular peg problem](https://doi.org/10.4007/annals.2021.194.2.4). *Annals of Mathematics* **194** (2021), 509–517. [Theorem, p. 1 of the preprint](https://arxiv.org/pdf/2005.09193#page=1).

[2] Tomohiro Asano and Yuichi Ike. [The rectifiable rectangular peg problem](https://arxiv.org/pdf/2412.21057v5#page=2). Corollary 1.4.

[3] Hamnet Holditch. [Geometrical theorem](https://archive.org/details/quarterlyjourna45unkngoog/page/n53). *The Quarterly Journal of Pure and Applied Mathematics* **2** (1858), 38. See in particular equation (2).

[4] Arne Broman. [Holditch's theorem](https://doi.org/10.1080/0025570X.1981.11976908). *Mathematics Magazine* **54** (1981), 99–108.

For background on the area formula see Herbert Federer, *Geometric Measure Theory* (1969), §3.2. For the relation between complementary components and cohomology see Edwin H. Spanier, *Algebraic Topology* (1966), Chapter 6. Sections 4–5 derive the needed area and logarithm statements directly.

### Relation to the working notes

This paper develops the [L292 record](../../lemmas/analysis/L292-chordaction.md). The original [finite-length argument](../../experiments/square-peg/lab/notes/chordaction.md) uses the determinant calculation of [L174](../../experiments/square-peg/lab/notes/sidefan.md) and the chord records of [L282](../../experiments/square-peg/lab/notes/chordcylinder.md). The latter gives a separate result for arbitrary Jordan curves at sufficiently small lengths.

**Cite as** McReynolds, J. (2026). *L292 · Inscribed rectangles with a prescribed side*. Formalized, Inaugural Systems. [PDF](Prescribed_Side.pdf)
