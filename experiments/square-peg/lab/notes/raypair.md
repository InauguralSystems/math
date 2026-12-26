# A139 · Two independent extensions from a support point

Status: Proof draft

The good side count and the bad diagonal count of [L104](route.md) can be read using the **same exterior pockets** at supported pivots. The labels of the exterior pole distinguish them. For every nonzero local reading, a single connected family of four boundary points realizes all ratios of two independent outward extensions. This uses actual contacts, preserving the cyclic order and both winding labels.

Let $K$ be the closed disk of a positive Jordan traversal $\Gamma$, $H$ its convex hull. A gap $G$ is an open component of $\Gamma\setminus\partial H$. Write $E_G$ for the open pocket between $G$ and its chord on the hull. With $V$ supported and outside the closed gap use
$$
 R=V+w,\quad S_a=V-iaw,\quad Q_d=V+d(1-i)w,\qquad a,d\ge1 .       \tag{1}
$$
Use $S=S_1,Q=Q_1$. Thus $V,S,Q,R$ is a positive geometric square. A subscript on $S$ denotes a point, with $S_{104}$ reserved for the count.

**Consequence under square exclusion.** After a possible reflection and reversal of traversal there are a fixed $V,G$ and a compact connected family with
$$
             R\in G,\qquad S_a,Q_d\in\Gamma,\qquad a+d>2 .
$$
All four points are distinct, with a fixed cyclic order. The family meets both $a=1$ and $d=1$. Hence $(a-1)/(a+d-2)$ takes **every value** in $[0,1]$, even agreeing somewhere with any continuous prescription on that family into $[0,1]$. Each such ratio is a ratio of fractional increases in the distances from $V$.

For odd $S_{104}$ the pole label in §1 can be taken zero. For odd $D_{104}$ it can be taken nonzero. Section 3 is an independent local version with just a fixed pivot and gap, applicable to curves that have squares elsewhere.

## 1. The pivot and the pole

Require that the forward hull turn from the outgoing tangent at $V$ to the oriented chord of $G$ be strictly less than $\pi$. This uses the positive hull order of [L160 §1](slabglue.md). In the $w$ plane put
$$
    (s,q,r)=(\delta(S),\delta(Q),-\delta(R)),
$$
with signed distance $\delta$ positive inside. Select $s,q,r\ge0$ with $R\in\overline{E_G}$. At $R$ define
$$
       b=(e_R(V,S),e_R(S,Q))
$$
where $e$ is the real argument increment along $K$ minus the principal increment, in turns. At a boundary pole work on the punctured disk. Both principal increments are $\pi/4$. As in [L157 §1](pocket.md) these labels are locally constant, including at boundary contacts.

**No escape along the hull chord, even for $b=0$.** Set $V=0$ with its outgoing tangent horizontal rightwards, so $H$ lies above. At $R$ on the closed hull chord let $\theta<\pi$ be the turn to that chord and $\phi=\arg R$. Then $0\le\phi\le\theta$ by the supporting lines and forward hull order. This also covers a single straight hull face. If $S_a,Q_d\in K$ for any $a,d\ge1$, the support at $V$ gives $\cos\phi\le0$. For $Q_d$ to be above the oriented support at $R$ we also need
$$
               (1-d)\sin(\theta-\phi)-d\cos(\theta-\phi)\ge0 .
$$
Hence $\theta-\phi\ge\pi/2$, impossible. There is no collapse since $V$ is outside the closed pocket.

For now exclude only a square at this pivot with $R\in G$. On the strict selection of label $b$ write $N_G(V,b)$ for the degree of $(s,q,r)/(s+q+r)$ over the open positive triangle of sum one, oriented by the first two coordinates. The selection is compact before passing to strict signs. The denominator never vanishes and the boundary of the sign region maps to the boundary of the triangle. Thus the degree is defined. By L157 §2 the same number has three readings.

* Count entries of $S$ with $Q$ strictly inside as $R$ runs positively along $G$.
* Take **minus** the entries of $Q$ with $S$ strictly inside on the same arc.
* In the $w$ plane take the degree of $(s,q)$ with $R\in E_G$, so both $S,Q$ hit the curve and the remaining corner is strictly outside.

Indeed the first two use ordered outputs $(r,s)$ and $(q,r)$ respectively. In a positive boundary clock followed by an inward collar coordinate, $r$ is homotopic to minus that second coordinate. The signs follow by eliminating it. The argument for all labels including zero uses the hull exclusion just proved.

## 2. Signed sums over supported pivots

Now suppose $\Gamma$ has no square. Choose any finite cyclic list of at least three supported marks such that the open hull interval between outer marks of any consecutive triple $A,O,D$ carries turn strictly less than $\pi$. Such lists always exist. No atom of the turning measure reaches $\pi$, since $H$ contains a disk. Thus sufficiently short closed intervals in the original clock all have mass below $\pi$ by compactness. Use the net and the endpoints of long gaps as in L160 §2. The interior of a full gap contributes no mass.

For each triple take the following terms, summed over the entire list.

* For each gap in the arc $[O,D]$ take $N_G(A,b)$.
* For each gap in $[A,O]$ take $N_G^*(D,b)$, computed on the reflected curve with reversed traversal and reflected gap and pivot. Use the pair in those coordinates.

Let $L_0$ be the sum for $b=0$ and $L_1$ that for all other pairs. Let $x$ be signed entry on the first side of L104 with fourth corner strictly inside, and $x_{00}$ its part good at both prescribed ends. Then
$$
          L_0=x_{00},\qquad L_1=x-x_{00},\qquad
          (L_0,L_1)\equiv(S_{104},D_{104})\pmod 2 .               \tag{2}
$$
These are finite sums after discarding empty contact readings.

Indeed, move $(P,U)$ from $(A,O)$ to $(A,D)$ to $(O,D)$ in actual curve clocks, prescribing the side $U,P$ in the order of L104. The loop is a generator. Whenever the moving point is supported, the two supporting lines in §1 rule out even simultaneous weak membership of the other corners in $K$. Use the tangent facing into the interval at an outer endpoint. Thus the closed sign set on each leg is compactly contained in a union of open gaps. Only finitely many gaps and labels occur there.

On the first leg the geometric order is $R,V,S,Q$ with $V=A$. The pivot is good automatically. The good pair of prescribed ends therefore means $b=0$. This gives the first sum. On the second leg replace entries of the tested corner by minus entries of the other, on each of the two classes. This follows by the zero total entry of the minimum of their distances, since the leg ends lie outside the closed sign set and the two corners cannot hit together. For general continuous data cut the minimum off to a negative constant outside a neighborhood of the selected compact class as in L104. Reflection interchanges the two corners and reversing the clock adds a second minus sign. This proves the signed equations. The bad diagonal comparison uses only L104 (2)–(3), which give $D_{104}=x-x_{00}$ modulo two. Oddness of $x$ supplies the unconditional alternative under square exclusion.

## 3. Turning a local reading into a connected family

Take just the local assumptions of §1. Suppose $N_G(V,b)\ne0$. For $0\le u\le1$ use
$$
       a=1+u t,\qquad d=1+(1-u)t,\qquad t\ge0.
$$
In the rectangle of the positive $R$ clock on the closed gap followed by $0\le t\le M$ take the two outputs
$$
                       (\delta(S_a),\delta(Q_d)).
$$
The selected degree at zero is **$-N_G(V,b)$ for every $u$**. To see this, on the closed nonnegative region continue $b$ using $S_a,Q_d$. At $R$ the positive angles from $V-R$ to $S_a-R,Q_d-R$ are respectively $\arctan a$ and the argument of $1-d+id$, in $[\pi/4,\pi/2)$ and $[\pi/2,3\pi/4)$. They are strictly ordered. Hence the labels are defined and locally constant there. They are also defined on the zeros since $V,R,S_a,Q_d$ are distinct by the three distinct directions from $V$.

The two clock ends are excluded by §1. Take $M$ so large that at least one target is beyond $H$ on the top, using the positive distance of $V$ from $\overline G$. At $t=0$ there is no simultaneous hit by the local hypothesis. Thus the degree equals the signed crossings of the open positive vertical ray in the boundary outputs, on the chosen label. Only the bottom edge contributes. Its orientation runs forward along $G$ and a positive entry of $S$ crosses this ray clockwise. This gives the stated sign. For continuous outputs isolate the compact labeled preimage of the closed ray. Regularize the two outputs in a neighborhood, including on the bottom edge. Compact separation preserves the degree at zero and the scalar entry degree. The regular inverse arcs give the identity before removing the perturbation.

The compact selected zero set over $[0,1]$ in $u$ contains a connected component meeting both parameter faces. Otherwise compactness and equality of components and quasi-components give a clopen partition separating the two faces. The degree on the part containing the first face would have to stay constant yet vanish at the other. This proves the claim. Its image under (1) preserves the order of the four boundary points by connectedness and distinctness. Compactness also separates $t$ from zero. The continuous prescription follows by subtracting it from $u$ and using the two endpoint signs.

### The equal extension and the exterior

There is a separate way to get the middle ratio with control of the missing corner. By the last reading of §1 take $W\in E_G$ with $S'=V-i(W-V)$ and $Q'=V+(1-i)(W-V)$ on $\Gamma$. Follow the segment from $W$ toward $V$ until its first hit $R$ on the curve. Its open part lies inside $H$, so $R\in G$ and is reached strictly before $V$. In (1) take $a=d=|W-V|/|R-V|>1$. The same pair persists along this segment to $R$, since the two principal increments never meet a cut. This gives a proper trapezoid of the form in [L156](clocktrap.md) with an exterior missing corner $W$ in this very pocket. We do not assert that this particular root lies on the spanning component.

## 4. Exact example

In the [twelve-vertex example](../RAYPAIR.md) use $V=(0,0)$ and the gap from $(2,0)$ to $(13,0)$. The only nonzero reading is $N_G(V,0)=1$. The checker separates seven connected components of the extended equations. One meets both faces. Its order is $V,S_a,Q_d,R$ and it includes the following two states, with clock zero at $V$ and one unit per edge.
$$
\begin{array}{c|cc|cc}
 t_R & a & d & t_{S_a} & t_{Q_d}\\\hline
 287/73 & 1 & 1679/1620 & 101/73 & 2713/810\\
 162/41 & 2132/1081 & 1 & 95/47 & 139/41
\end{array}
$$
This is a local calculation. The polygon itself has squares. For comparison, any generating annulus has outer radius at least 17 by horizontal width. An inner radius of 7 would require the center to lie in $[-9,11]\times[7,13]$. Every such point is within distance strictly less than 7 of the segment from $(-6,11)$ to $(12,14)$, using the same abscissa or the left end. Thus the ratio exceeds $17/7>1+\sqrt2$, outside [Matschke, Theorem 1.3](https://arxiv.org/pdf/1001.0186#page=2).

The calculation identifies a common local degree for the two parities. It gives no independent equality between their sums.
