# Angles that survive every approximation

Status: Proof draft

## 1. A condition intrinsic to the limit

Use the null Jordan curve, area normalization, scale interval $(s_\Gamma,r_0)$ and fixed function $C$ of [L238](splitangle.md). For $r$ in this interval call $0<\beta\le\Theta$ **persistent at $r$** here if on every converging sequence of positive smooth regular or simple polygonal traversals of area $\pi$, one can take rectangles on all late terms with
$$
       J_n\to r,\qquad \beta_n\to\beta,\qquad
                       B_n\to-C(r)-r\beta\pmod\pi .              \tag{1}
$$
The vertices can depend on the sequence. Equivalently every neighborhood of this triple is realized for every sufficiently close such approximation. Otherwise choose a sequence of failures in successively smaller traversal neighborhoods. Each persistent angle gives an actual rectangle at $r$ by compactness, and the relation is relatively closed at positive angles by the neighborhood criterion. Write $P(r)$ for these angles with zero adjoined by convention. Thus the graph is relatively closed and $\Theta\notin P(r)$.

On the full-measure differentiability set $\mathcal D$ put $b(x)=-C'(x)$. This is measurable and lies in $[0,\Theta]$. For either one-sided approach to $r$ define
$$
  m_\pm(r)=\liminf_{\substack{x\to r^\pm\\x\in\mathcal D}} b(x),
  \qquad
  M_\pm(r)=\limsup_{\substack{x\to r^\pm\\x\in\mathcal D}} b(x).
$$

**Claim.** Both closed intervals $[m_\pm(r),M_\pm(r)]$ lie in $P(r)$. At a differentiability point the two intervals both contain $b(r)$. In particular an isolated jump between the two sides need not fill in. Oscillation on one side does fill in, even for angles not attained by any derivative.

By L238, $b(x)\in P(x)$ on $\mathcal D$. Closedness gives the two endpoints of each interval. Suppose $q$ strictly between the endpoints failed (1). Pass to a sequence missing a fixed neighborhood of the triple, so $(r,q)$ is absent from the closed set $E$ of L238 for that sequence. On the given side sufficiently close to $r$, $C$ is a continuous selection among finitely many functions of a **single** kind in L238 (2). Thus either all the derivatives there have $b(x)\le b_-<q$, or all have $b(x)\ge b_+>q$. This contradicts the choice of $q$. Finally, by absolute continuity, negative secant slopes are averages of $b$. When $C$ is differentiable at $r$, these averages on either side tend to $b(r)$, proving the other assertion.

## 2. A test at one scale

Suppose $r\in\mathcal D$ and $b(r)>0$. The following alternatives cover all possibilities.

* Every angle in $(0,b(r)]$ persists at $r$.
* Some $q\in(0,b(r))$ is missing. Then on a whole open neighborhood $U$ of $r$, the negative secant slopes of $C$ exceed $q$ by a fixed margin. More precisely,
$$
       C(x)-C(y)\ \ge\ (q+\epsilon)(y-x)
                          \qquad(x<y,\ x,y\in U)                 \tag{2}
$$
for some $\epsilon>0$. Every $x\in U$ has a persistent angle at least $q+\epsilon$.

Indeed in the second case use §1 on both sides. Since the two intervals contain $b(r)$ and neither contains $q$, both lower limits exceed $q$. Shrink the neighborhood and integrate. At points outside $\mathcal D$, take cluster values of $b$ by compactness. Also all the resulting angles stay uniformly below $\Theta$ on any closed subinterval by square exclusion there.

## 3. Consequences on a diameter interval

On every open $I$ with closure inside $(s_\Gamma,r_0)$, either there is a nonempty subinterval with (2) and persistent angles uniformly bounded away from zero at **every** scale, or
$$
                        [0,b(r)]\subset P(r)
                          \qquad(r\in I\cap\mathcal D).          \tag{3}
$$
In the latter case the area of the graph of $P$ above any $[l,u]\subset I$ is at least
$$
                         \int_l^u b(r)\,dr=C(l)-C(u)>0.          \tag{4}
$$
The graph is closed over this compact interval. For $0<d<(C(l)-C(u))/(u-l)$ the set of $r$ with $[0,d]\subset P(r)$ has length at least
$$
                     \frac{C(l)-C(u)-d(u-l)}{\Theta-d}.
$$
This follows by integrating the upper bound $\Theta$ where $b\ge d$ and $d$ elsewhere. All these conclusions hold in particular if the realized diameters have empty interior in $I$, identifying scales and diameters by $r\mapsto2\sqrt r$. Unlike [L237](angleinterval.md), the first alternative here does not require a connected set in the two parameters. Both conclusions now include the phase on **every** approximation.

There is a uniform finite consequence. Fix a compact set of positive-angle pairs in the graph. For any tolerance, on all sufficiently close approximations the rectangle triples form a net to that tolerance for the entire corresponding set in (1), with the last coordinate measured on the circle. To see this take a finite cover at half tolerance and intersect the finitely many traversal neighborhoods supplied by (1). No requirement is placed on the order of the vertices.

## 4. What this leaves open

If no $P(r)$ on an interval contains a nontrivial interval, both one-sided limits of $b$ exist everywhere there, along $\mathcal D$. Defining a representative by the right limits gives a regulated function locally. Indeed on the right of any point all nearby right limits are close to that point's right limit, and likewise for approach from the left. This representative agrees with $b$ at differentiability points. It may still have jumps.

The [twisted pieces example](actiontower.md) has a scalar graph of constant angle at every small scale. It prescribes the phase on one approximation sequence and on the regular contact arcs. We make no identification with the fixed selector on that example. Even a regulated angle curve need not by itself approach $\pi/2$.
