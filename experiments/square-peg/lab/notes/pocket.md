# A134 · Counting squares from one exterior pocket

Status: Proof draft

Two readings at fixed points of a Jordan curve give the signed number of inscribed squares between them, with a specified exterior angle test. This calculation needs **no global square exclusion**. On the six-vertex example the change is $+1$, coming from three squares with signs $-1,+1,+1$.

For the application to [L104](route.md), suppose there is no square in any order and $D$ is odd. After a possible reflection there is **one fixed open arc** $G$ off the convex hull boundary and a single pair $(h,j)\ne(0,0)$ with the following properties at **every** $V\in\Gamma\setminus\overline G$.

* There is a positive square $V,S,Q,R$ with $S,Q$ on the curve and $R$ strictly outside in the pocket between $G$ and its hull chord. The segment $VR$ meets $G$ strictly between its ends and the extension beyond $R$ meets it again.
* About this same $R$, subarcs of $G$ sweep arbitrarily close to $315^\circ$ in argument. In the quadrant opposite the square there is a subarc crossing the full $90^\circ$ on which **no** point admits an empty open $45^\circ$ cone.
* If $S,Q$ move inside and $R$ stays in that pocket, their three distances from the curve can be prescribed in **any positive proportions**. This includes equal distances.

The square can change with the prescription. A single choice of $G$ and the two integers works for all these conclusions. They give necessary tests for odd $D$. They leave the good side count $S_{104}$ open.

## 1. Geometry and signs

Let $K$ be the closed Jordan disk of a positively traversed curve $\Gamma$, $H$ its convex hull, and $\delta$ signed distance, positive inside. An open component $G$ of $\Gamma\setminus\partial H$ has two endpoints joined by a segment of $\partial H$ whose interior misses $\Gamma$, by the circular order argument of [L108](faces.md). Write $E_G$ for the open pocket bounded by this segment and $G$.

Indeed $G$ is a crosscut of $H$. The rest of the curve is in the other closed chamber since it contains a further extreme point. The pocket connects through the open segment to infinity in the exterior. Within $\operatorname{int}H$ the closed exterior splits into the relatively open and closed sets $E_G\cup G$. To see exhaustion, follow a path in the exterior to its first exit from $H$. The open face segment it meets identifies the pocket. At a point on $G$ a small Jordan chart inside $\operatorname{int}H$ has just one exterior side.

Fix $V$ outside $\overline G$ on the curve. With $w$ a plane variable put
$$
  R=V+w,\qquad S=V-iw,\qquad Q=V+(1-i)w,\qquad
  (s,q,r)=(\delta(S),\delta(Q),-\delta(R)).
$$
On $s,q,r\ge0$ require $R\in E_G\cup G$. Keep a specified pair
$$
    b=(h,j)=\big(e_R(V,S),e_R(S,Q)\big)\ne(0,0).
$$
Here $e_R$ is the argument increment through $K$ less the principal increment, in turns. Both principal increments are $\pi/4$. Changes through $K$ make sense for $R$ on the boundary as well. Use paths avoiding the pole in a closed disk chart as in [L104](route.md).

This selection is compact and relatively open on the closed sign region. Indeed $R$ is bounded and separated from $V$, even uniformly on compact subarcs of allowed $V$. A pole on or outside the hull boundary gives zero defects by a half-plane branch, so the pocket label cannot be lost on the hull. The angle pair is locally constant by the chart construction. These same facts apply at $s=q=r=0$, which is precisely a selected inscribed square.

## 2. Three ways to take the same reading

Suppose there is no selected inscribed square at $V$. On the strict part take the degree $N_G(V,b)$ of
$$
         w\longmapsto (s,q,r)/(s+q+r)                               \tag{1}
$$
over the open triangle of positive triples with sum one. Orient the target by the first two coordinates. This is a proper map and the target is connected. Its degree can be read at any one of the three vertices by the following table of plane degrees at zero.
$$
  \begin{array}{c|c|c}
     \text{positive entry} & \text{ordered outputs} & \text{on the curve besides }V\\ \hline
           s & (q,r) & Q,R\\
           q & (r,s) & R,S\\
           r & (s,q) & S,Q
  \end{array}                                                       \tag{2}
$$
Each pair gives the positive orientation by cyclic permutation. For example near the first vertex continue the two displayed outputs through zero, with $s>0$. Use an isolating neighborhood of the compact selected fiber. All selected solutions for nearby strict targets lie there, and conversely the positive targets there force all signs. Compute at zero by stability and drop the positive denominator by homotopy. This proves (2) even for continuous data.

A nonzero degree attains all positive proportions, including any **continuous** prescription on the compact selection with values in the open triangle. Subtract the prescription in the first two coordinates and interpolate it to a constant. The targets stay uniformly away from the boundary so the zeros stay compact. Closed proportions follow for constant targets by limits.

## 3. An independent square count

Let $V=\gamma(t)$ run over a closed arc $[a,d]$ outside $\overline G$, with no selected square at either end. Then
$$
 \boxed{\quad N_G(\gamma(d),b)-N_G(\gamma(a),b)
       =\deg_{t,w_x,w_y}(s,q,r)\quad}                               \tag{3}
$$
on the selected zeros in the open slab. The degree counts squares with distinguished vertex $V$. It need not count each geometric square just once. Every such square has side length at least the distance between the closed arc and $\overline{E_G}$, which is positive.

To prove (3), follow the positive $s$ axis including the origin. The selected preimage is compact and relatively open in the full preimage, by §1. Isolate it. For regular outputs the degree in the slab is the count of positive ray hits on the oriented boundary. At the upper face the positive coordinates are $(w_x,w_y)$ and the transverse outputs are $(q,r)$. The lower face has the reverse sign. This is (2). For continuous data perturb the three outputs on a neighborhood to make them transverse to zero and the open ray, including transversality on the end faces. The frontier away from these faces stays free of ray hits by compact separation. Stability of the three local degrees proves the same formula without regularity assumptions.

Thus a change of reading detects a square **without using odd winding or a smooth approximation to the curve**. A zero change permits cancellation.

## 4. How odd $D$ forces one pocket

Assume now that there is no inscribed square. Use the signed side counts $X(a,b)$ of [L155](reflection.md). In geometric order $A,B,C,D'$ with $D'$ inside and $A,B,C$ on the boundary, prescribe $A,B$ and count entries of $C$. The pairs $a,b$ are the two successive angle defects at $A,B$, starting at the next corner. By L104, odd $D$ implies an odd entry $X(b,0)$ or $X(0,b)$ with $b\ne0$. Indeed the bad diagonal parity is the sum of the two single failures on the side. Two failures give zero on the support loop.

Denote by $z$ the entry count of $A$ prescribing $B,C$. For specified pairs $b,c$ at these two vertices it equals $-X(b,c)$. On the closed set where the two remaining corners belong to $K$, take the minimum of their signed distances. The two pole pairs persist. Its signed crossing count is zero on this class by the cutoff argument of L104. The two faces give precisely the two counts. If necessary reflect the plane, reverse traversal and read the geometric order $C,B,A,D'$ after reflection. The pairs reverse entries and the new first-side count is minus the old $z$. Thus we can take $X(b,0)$ odd.

Read $z$ with pair $b$ at $B$ alone. The part with nonzero pair at $C$ vanishes by the support loop. Split by the open arc $G$ containing $B$. Only finitely many arcs occur on a compact loop because $B$ cannot be supported. The split degrees persist through compact loop homotopies by the same argument. Take one odd part $n$.

For **any** $V$ outside $\overline G$ on $\Gamma$, use as the three marks of the six-leg loop of L104 the endpoints of $G$ and $V$. The loop is a generator even if $V$ is unsupported. Only one leg can contribute, with $C=V$ fixed and $B$ traversing $G$ positively. In (2) this is the first vertex, with
$$
                 (A,B,C,D')=(Q,R,V,S).
$$
In the physical $R$ plane use the positive boundary clock and an inward collar coordinate, in that order. The second output $r$ is negative in the inward direction. Replace it near zero by minus the inward coordinate by sign-preserving homotopy. Eliminating it leaves minus the entry degree of $q$ along $G$. Hence
$$
                     N_G(V,b)=-n                                   \tag{4}
$$
at every such $V$. The sign follows by the product rule for degree since $w\mapsto R$ is a translation. This proves the simultaneous depth claim. The last vertex of (2) supplies $S,Q$ on $\Gamma$ with $R\in E_G$ for the rest of the proof.

## 5. Two boundary points on the same line

Normalize by a direct similarity to $V=0,S=1,Q=1+i,R=i$. Each arc between $V$ and $S$, closed by the appropriate return segment, winds $h$ or $-h$ times about $R$. The arcs give opposite signs since $R$ is exterior. Thus **every** ray from $R$ outside the closed $45^\circ$ sector through $VS$ meets $\Gamma$ in at least $2|h|$ distinct points. Indeed the returns miss that ray and each lift must pass its direction at least the indicated number of times. Use $j$ in the same way for $SQ$.

On a ray outside the entire closed quadrant through the square, split $\Gamma$ at $V,S,Q$ into its three open arcs. The three absolute windings add to
$$
              |h|+|j|+|h+j|=2\max(|h|,|j|,|h+j|).
$$
The principal increments add on $V,S,Q$, giving the last term. In particular on the ray from $R$ directly away from $V$ there are at least two distinct curve points.

Let $T$ and $U$ be the first hits from $R$ toward and away from $V$, respectively. The hit toward $V$ occurs before $V$ since $V$ is off the closed pocket and the open segment is in $\operatorname{int}H$. On the other ray the first hit is strictly inside $H$ since there is a farther hit. Thus $T,U\in G$ and
$$
             T=iv,\quad U=iu,\qquad 0<v<1<u,\quad (T,U)\subset E_G .
$$
Moving the pole along either segment keeps both defects. Neither principal change meets the negative cut. The pair at both endpoints is still $b$. This gives the proper trapezoid of [L156](clocktrap.md) with an additional point beyond $R$. No chronological order from L156 is asserted here.

## 6. A whole subarc, including the cone test

In the northwest quadrant at $R$, opposite the square, take the rectangle of polar coordinates with radii from $\epsilon$ to $M$. Choose the inner circle in $E_G$ and the outer circle beyond $H$. Select the closed exterior points in this rectangle having the same pocket and the same two defects at the moving pole $Z$. These conditions are locally constant on the closed exterior. Indeed no principal change crosses the cut, and the nonzero pair excludes the hull boundary. The selection is compact, contains the inner edge and misses the outer edge.

Its relative frontier lies on $\Gamma$ in $G$ and separates the two radial ends. Hence it contains a continuum meeting the two angular edges. This is the rectangle crossing lemma. One proof marks the closed grid cells meeting the frontier. There is no edge-adjacent unmarked chain between radial ends, so the dual finite grid crossing gives a chain of marked cells, allowing vertex adjacency, between angular edges. A Hausdorff limit as the mesh shrinks gives the continuum. Being a compact connected subset of the simple arc $G$, it is a closed subarc. This avoids any continuity assumption on first hits.

At $Z=(-a,1+c)$ with $a,c\ge0$ and $a+c>0$ the two positive principal angles have tangents
$$
       \frac{1+c}{a(1+a)+(1+c)^2},\qquad
       \frac{1+a}{(1+a)^2+c(1+c)}.
$$
Both angles are acute and both tangents are strictly below one. A nonzero defect then forces the range of the lifted arguments on $K\setminus\{Z\}$ to exceed $7\pi/4$. An open cone of width $\pi/4$ missing $K$ apart from the apex would confine this connected set of directions to a branch of width $7\pi/4$. This proves the cone claim along the entire subarc.

If $h\ne0$, use any closed angular interval outside the closed sector through $VS$, retaining just $h$. The only forbidden cut would have $Z$ on the segment $VS$. The same rectangle proof gives a subarc spanning this interval, whose width can approach $7\pi/4$. For $j\ne0$ use $SQ$ instead. This last argument does not give the cone test on the longer subarcs.

## 7. The six-vertex check

Use the [exact checker](../POCKET.md) with one time unit per edge. The open gap from 4 to 1 wraps across clock zero. Take $b=(0,-1)$. The three columns from (2) are
$$
       \begin{array}{c|rrr}
         t & s>0 & q>0 & r>0\\ \hline
         14/5 & 0&0&0\\
         29/10 & 1&1&1
       \end{array}
$$
In the strict exterior example at $29/10$ the clipping ratios are $v\simeq0.9462$ and $u\simeq1.0059$. Independently solving all four boundary equations gives exactly three selected squares in the interval. Their $V$ clocks in order are approximately $2.870044$, $2.895205$, $2.897603$. Their respective signs are $-1,+1,+1$. This verifies (3) including cancellation. The example has squares, so it is not a test of the global hypothesis in (4).

The local proof uses the geometry of L108 and ordinary degree. Section 4 uses the parity decomposition and loop transport of L104, with the notation of L155. It does not use the odd sum of L104. The single unresolved comparison on that route is still $S_{104}\equiv D\pmod2$ under square exclusion. A constant reading in (3) alone yields no such comparison.
