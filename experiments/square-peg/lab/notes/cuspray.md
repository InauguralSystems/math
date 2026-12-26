# A fixed vertex at a tip between two graphs

Status: Proof draft

## 1. The local question

Assume a positive Jordan curve has no all-good inscribed square. In direct coordinates let a neighborhood of a boundary point consist of two continuous graphs
$$
      f(0)=b(0)=0,\qquad f(x)<b(x)\qquad(0<x\le c).
$$
The graphs are read away from the origin. Consider the case where the strip between them is locally interior. Thus the traversal comes in on the upper graph $b$ and leaves on the lower graph $f$. In the other case a small disk tangent at zero from the negative horizontal axis is interior, already excluding this point from [L183](capchain.md). These are the only local choices by Jordan separation. One can shrink the chart and the graph intervals throughout.

Fix a short positive arc $I$ between interior disk contacts containing zero strictly inside this chart. We compute the integer $\mu(I)$ of [L179](arcflux.md) at **every sufficiently small upper abscissa** $q>0$. The formula uses only continuous functions on an interval. No slope bounds enter. In particular if the integer is nonzero, there is a connected set from the origin to a positive scale in the $(q,x)$ plane on which, apart from the origin,
$$
 \begin{gathered}
 h=b(q)-f(x),\quad d=x-q,\quad 0<h<\min(q,x),\\
            b(q)-b(q-h)<d<f(x)-f(x-h).                         \end{gathered}\tag{1}
$$
In particular the same horizontal shift toward the tip **increases** the vertical difference between the two points. The shift length is the original difference itself.

## 2. Moving the cut from gap to abscissa

Use L179 with signed distance $\delta$ positive inside and with rectangles
$$
 \begin{aligned}
 V&=\gamma(p),\quad R=\gamma(p+g),\quad a=1+t,\quad t>0,\\
 S&=V-ia(R-V),\qquad Q=R-ia(R-V).
 \end{aligned}
$$
Select all-good hits with $S\in I^\circ$. Take $g_0$ so small that L179 applies through that gap and the entire forward span of every selected hit stays in the chart. This is possible by the positive clock order $V,S,Q,R$. A strictly monotone projection of these points contradicts $V+Q=S+R$. Thus the span strictly straddles the tip. In particular $V$ is on the open upper bank and $R$ on the open lower bank.

Append the last output $g_0/2-g$ to $(\delta(S),\delta(Q))$ in variables $(p,t,g)$. Its degree on the selection for $0<g<g_0$ is $\mu(I)$, including the minus sign of L179. Replace that output by $q-V_x$. Indeed the selected $V_x$ tend uniformly to zero as $g$ tends to zero. At $g_0$ they are bounded away from zero by compactness. Thus for every sufficiently small fixed $q>0$ the signs match at both ends after truncating tiny gaps. On the remaining compact gap band L179 excludes escape across the endpoint cuts, square face or a large $t$ face, and goodness is open and closed on the hits.

Eliminating $q-V_x$ at the upper point $V=(q,b(q))$ uses an increasing local coordinate in column one against row three. For $R=(x,f(x))$ the change from $(t,g)$ to $(x,a)$ reverses orientation since $x$ increases with $g$. Thus the selected degree in $(x,a)$ is **$-\mu(I)$**. These are monotone coordinate changes, including on graphs without derivatives.

## 3. A pair of continuous tests keeping the order

At the fixed vertex put
$$
 \begin{aligned}
     s&=q-ah,\quad U=b(q)-ad,\qquad z=x-ah,\quad W=f(x)-ad,\\
     m&=\min(s,z),\\
     u&=\min\{s,\ U-f(m),\ b(s)-U\},\\
     v&=\min\{z,\ W-f(z),\ b(m)-W\}.                            \end{aligned}\tag{2}
$$
Thus $S=(s,U),Q=(z,W)$ and $U-W=h$. Extend the graphs constantly past the ends. Work on $0<x<c$, $1<a<A$, $h>0$, with $A$ sufficiently large for fixed $q$. To have a single closed box for the degree one can use $\max(h,0)$ in the two horizontal shifts only. Where $h\le0$, $d>0$ gives $W<f(x)$ and $d<0$ gives $U>b(q)$, while $d=0$ forces $h>0$. Thus the added part misses the closed positive quadrant.

On $u,v\ge0$ we now have $h>0$, $0\le s<q$, $0\le z<x$. If $d\ge0$ then $m=s$ and $S$ lies in the closed strip. Hence
$$
              x\le q+b(q)-\min_{0\le y\le q} f(y).
$$
If $d<0$ already $x<q$, and $m=z$ puts $Q$ in the closed strip. Thus $x\to0$ uniformly with $q$, excluding the right face. The left face is impossible by $z\ge0$. Both ordinates tend to zero since one point is in the strip and they differ by $h$. Also $|S-V|=a|R-V|$ and $V$ has positive distance from the compact lower graph at fixed $q$. This excludes the top face for large $A$.

At a simultaneous zero the use of $m$ does exactly the following.

* If $d>0$, then $b(m)-W\ge h>0$ and $z>s\ge0$. Thus $Q$ is on the open lower bank, and $S$ may be on either bank or at the tip. If both are lower, $s<z$.
* If $d<0$, then $U-f(m)\ge h>0$ and $s>z\ge0$. Thus $S$ is on the open upper bank and $Q$ may be on either bank or at the tip. If both are upper, $s>z$.
* For $d=0$ the points lie at one positive abscissa, upper then lower.

In each case the order is $V,S,Q,R$. Conversely at a selected hit of §2 we have $h>0$. Indeed either $V,S$ are on the closed upper bank or $Q,R$ on the closed lower one. Strict ordering on that bank forces $ah>0$. For $d>0$ order forbids $Q$ on the closed upper bank, and for $d<0$ it forbids $S$ on the closed lower bank. Hence (2) vanishes. Near each simultaneous zero the two tests have the respective signs and zero sets of ordinary signed distance. On the bank allowed to include the tip this follows from the full strip test. On the other the omitted constraint and its replacement are both strictly slack. At $d=0$ both points are away from the tip with their opposite constraints slack.

## 4. Checking all four angles

The strip over a short closed interval, with the pole removed from its boundary, is path connected. At an upper pole use the direction lift cut along the upward vertical ray, which misses this punctured strip. At a lower pole cut downward. At zero either works. On directions to the remaining vertices these lifts agree up to translation by full turns with the lift through the Jordan disk. The following are the two adjacent directions, up to positive factors.
$$
 \begin{array}{c|cc}
 V & (-h,-d)&(d,-h)\\
 S & (h,d)&(d,-h)\\
 Q & (-d,h)&(h,d)\\
 R & (-d,h)&(-h,-d)
 \end{array}
$$
At $V,S$ the closed corner misses the upward ray and at $Q,R$ it misses the downward ray. For a lower $S$ we have $d>0$ so both vectors point right, and similarly for an upper $Q$ with $d<0$. The third direction in each case lies inside the corner. This checks all four tests, including either possible occurrence of the tip.

Consequently $a=1$ has no simultaneous zero. For small $q$ all simultaneous zeros are selected, since their coordinates tend uniformly to zero and hence their clocks to the tip, giving $g<g_0$ and $S\in I^\circ$. Straight interpolation to signed distances on an isolating neighborhood preserves degree by §3. Thus (2) has degree $-\mu(I)$.

## 5. What the square face must carry

Take any unit vector $(\alpha,\beta)$ in the closed first quadrant. At $a=1$ count the zeros in increasing $x$ of
$$
          \alpha v-\beta u,\qquad \alpha u+\beta v>0 .           \tag{3}
$$
Use one-dimensional degree, allowing nonisolated passages. The answer is $-\mu(I)$. Indeed the boundary winding computes the box degree, every other edge misses the ray, and the bottom edge runs to the right. Equivalently lift the boundary argument locally about that direction and add its signed passages.

For the positive diagonal, (2) gives $u,v>0$, hence (1). A connected set of these witnesses spans any compact interval of sufficiently small positive $q$. The zero set selected by (3) there is compact since the face has no simultaneous zeros. If no component joins the ends, separate the two end fibers by a relatively open and closed partition of this compact set. Such a partition follows from equality of components and intersections of clopen neighborhoods in compact metric spaces, then a finite cover of the first fiber. The degree carried by the part containing the first fiber would be nonzero there and zero at the other end, contradicting homotopy invariance on an isolating neighborhood. Here and for the spanning claim assume $\mu(I)\ne0$.

Keep the right endpoint fixed and take a Hausdorff convergent subsequence as the other tends to zero. The limit is connected, meets the right end, and has only the origin at $q=0$ by §3. At positive $q$ the strict ray condition persists since loss would give a square. This proves §1. The same argument applies to either axis, or even a continuous choice of ray for positive $q$. One may exchange the two banks by reflecting and reversing traversal. This preserves the signed reading with both far vertices in the arc by [L181](midarc.md), since swapping the outputs cancels the change of base orientation.

The [exact example](../CUSPRAY.md) compares three ray counts against an independent enumeration of rectangles. With squares allowed, these finite readings can change with $q$. The formula leaves open whether the required continua can persist to zero on arbitrary continuous banks.
