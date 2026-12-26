# A148 · A connected family through three quadrants

Status: Proof draft

Suppose a positively oriented Jordan curve $\Gamma$ contains no square and $D$ of [L104](route.md) is odd. After a possible reflection choose the gap $G$ and nonzero pair $(h,j)$ of [L157](pocket.md). Use coordinates $A=0$, $B=L>0$ for its ends, with the hull above the line. Write $J$ for the complementary arc from $B$ to $A$, $K$ for the closed Jordan disk, $E$ for the open pocket between $G$ and its chord. Use positive geometric squares
$$
     P=R+v,\qquad S=R+(1+i)v,\qquad Q=R+iv .
$$

**Claim.** There is a compact connected family of such squares with
$$
        R\in G,\qquad S,Q\in\Gamma,\qquad P\notin K\cup\overline E .
$$
The family stays away from collapse. It has one cyclic order of the three marked boundary points, and both angle defects at the exterior point $P$ are zero. One continuous real lift of $\arg(P-R)$ covers an interval **strictly containing $[0,3\pi/2]$**. In particular all four choices of the missing corner occur for squares aligned with the hull chord.

Only a nonzero signed pocket reading $N=N_G(V,(h,j))$ at one $V\in J\setminus\{A,B\}$ and square exclusion are used below. Odd $D$ supplies an odd such reading. There is no restriction on projection past the gap endpoints and no need for $j$ alone to be nonzero.

## 1. A larger disk for the moving corner

Draw downward vertical rays from $A,B$ meeting at infinity on the sphere. Together with $J$ they bound two domains. Let $F$ be the open one away from the open chord and $F^*$ its closure in the finite plane. The other domain contains the open chord and the strip $0<x<L,\ y<0$. The finite part of the closed disk formed by gluing $K$ to the spherical closure of $F$ along $J$ is
$$
                           K^+=K\cup F^* .
$$
Indeed $K\cup\overline E$ is the disk bounded by $J$ and the chord. Gluing the strip on its lower side gives the side of the two rays containing $K$. Equivalently the boundary of the enlarged disk $K^+$ on the sphere is the gap with its ends and the two rays. Its omitted finite region consists of $E$, the open chord and the open strip. In particular $F^*\setminus J$ lies outside $K\cup\overline E$.

For $R\in E\cup G$ take the lift $\phi_R$ of the argument from $R$ on $K^+\setminus\{R\}$ with
$$
       \phi_R(B)=\arg_-(B-R)\in(-\pi,0).
$$
This lift exists since we removed infinity and possibly one other boundary point from a closed disk. It varies continuously by paths in a disk chart, with their open portions in the interior. On $K$ it agrees with the lift of [L170 §1](lidjump.md). Use the corresponding argument increments through $K^+$, less the principal increments in turns, for
$$
               h=e_R^{K^+}(P,S),\qquad j=e_R^{K^+}(S,Q).
$$
Both principal increments are $\pi/4$. These labels remain defined for $P$ moving in $F^*$ at roots with $S,Q\in\Gamma$. The second agrees with the original defect through $K$.

## 2. The moving pivot cannot lose a nonzero pair at the cuts

At a noncollapsed hit with $R$ on the closed chord the two increments are principal. Indeed the downward ray from $R$ misses the interior of $K^+$. For $v=(x,t)$, the two heights relative to the chord require $x\ge0$ and $x+t\ge0$. The branch $(-\pi/2,3\pi/2)$ therefore gives $\arg v\in[-\pi/4,\pi/2]$, and the rays to $S,Q$ have the next two principal angles. At a chord endpoint the same branch works along paths with open parts in the disk interior. None of the target directions is downward.

Take the two short cuts of [L158 §2](lid.md) near the ends. Their locally empty quadrants remain empty of $K^+$ in a fixed ball.

* At $A$ in Case 1 the lower right quadrant of the vertical cut lies locally in $0<x<L$. Below the real line it is in the removed strip and on the line it is on the open chord. Its positive-height part misses $K$, is connected and meets $E$ by proximity to the open cut, so lies in $E$.
* In Case 2 the upper right quadrant lies above the line and misses $K$. It meets $E$ arbitrarily close to the apex. On the horizontal part move first a little right along the cut then up, and on the vertical part move up then right. At the bend the open pocket itself is a neighborhood. At either endpoint use nearby open-cut points. Connectedness gives the same conclusion.
* Reflect at $B$.

A sequence of selected hits on shrinking cuts has a convergent subsequence since $P=S+i(Q-S)$ is bounded. A noncollapsed limit at an endpoint is excluded above. At collapse all targets lie in one small disk-chart cap of $K^+$ about the endpoint. The cap remains connected after deleting the pole if necessary. Its argument lift fits a branch of width $3\pi/2$, too small for either nonprincipal increment. Thus the cuts exclude all these hits uniformly.

Trim to a closed middle chamber $C$ retaining the selected roots at $V$. It meets $\Gamma$ in a compact subarc $T$ of $G$ and misses $F^*$. Consequently collapse is uniformly excluded over $F^*$. On $J$ the selected degree in $R\in\operatorname{int} C$ of
$$
                         (\delta(S),\delta(Q))
$$
is $N$ by compact homotopy, with signed distance positive inside. No roots can escape across $T$ there by square exclusion.

## 3. From one downward ray to the other

Parametrize a compact part of $F^*$ by a topological rectangle $P(u,t)$ with $0\le u,t\le1$. Its bottom follows $J$ from $A$ to $B$, its sides are the downward rays from $A,B$ stopped far away, and its top is beyond the bounded region of all completions. Take a chart of the closed spherical disk and remove a small cap at infinity for the last requirement. Reparametrize the remaining boundary and extend over the disk. The rectangle has positive orientation in $(u,t)$ since the positive boundary of $F$ traverses $J$ backwards.

For fixed $u$ consider $C$ times the $t$ interval, with $P=P(u,t)$. The selected slice degree changes from $N$ to zero. As in [L170 §2](lidjump.md), the total oriented boundary degree vanishes and the positive boundary of $C$ runs backwards on $T$. Thus the plane degree on $T$ in positive gap clock followed by $t$ is **$-N$**. The selected roots stay compact and isolated over the whole $u$ interval and avoid every edge.

One connected component of these roots spans the two $u$ faces. Otherwise a relatively open and closed partition of the compact root set separates the two end fibers, by equality of components and quasi-components in compact Hausdorff spaces. On the part containing the first fiber the degree would change from $-N$ to zero. The cyclic order stays fixed because $S,Q,R$ are distinct. The two defects at $P$ through $K$, for the rays to $S,Q,R$ in succession, are locally constant. They vanish at either end since $P$ is strictly below the support. Hence they vanish throughout this component.

Set $\theta=\phi_R(P)$. At an end write $P=(p,-z)$, $R=(p-x,y)$ with $z,y>0$. Then $S=(p+y+z,x-z)$ gives $x\ge z>0$. So the lower branch of $\arg(P-R)$ lies strictly between $-\pi/2$ and zero. On the ray at $B$ this is $\theta$, whereas on the ray at $A$ one must add $2\pi$ by L170 §1 and continuation down that ray. This proves the assertion. It even permits prescribing $\theta$ by any continuous function of the family into $[0,3\pi/2]$, by taking the difference of the two real functions.

## 4. The signed count at one heading

Fix $0\le\gamma\le3\pi/2$. On $T$ times the rectangle, in the order positive gap clock then planar $P$ coordinates, take
$$
              \delta(S),\qquad \delta(Q),\qquad\theta-\gamma .
$$
For the selected pair the degree at zero is $-N$. The boundary calculation on the positive third ray sees only the side at $A$. Its induced orientation is the positive gap clock followed by increasing $t$. The other ray has strictly negative third coordinate, and all remaining boundary hits are excluded by `2–3. As in L170, these boundary computations can be made after local regularization on an isolating neighborhood. The entire selected preimage of the closed output ray is compact and isolated by the two tests, which only require the first two equations there.

More generally allow inscribed squares on the open arc of $J$, retaining the endpoint exclusions. Write $N^A,N^B$ for the two endpoint degrees in the chamber. Assume no selected square there has heading exactly $\gamma$. The bottom now contributes, giving
$$
     \text{exterior degree at }\gamma
        =-N^A+\deg_{(R,P)\in T\times J}
              [\,\delta(S),\delta(Q)\,;\ \theta>\gamma\,].           \tag{1}
$$
Both arcs in this term use their positive curve clocks. Indeed the product boundary at $t=0$ has the opposite orientation to the gap clock followed by increasing $u$, and increasing $u$ reverses $J$. The same solid calculation as in §3 gives total degree $N^A-N^B$ on $T\times J$. Formula (1) explains how inscribed squares can interrupt the sweep even for two equal nonzero endpoint readings.

## 5. Exact angular checks

For polygons the selected arc hits can be counted over the entire open gap. Indeed near a support endpoint the gap has a single straight edge. At poles on that edge sufficiently close to $A$, the same fixed empty quadrant as in §2 is available. If the edge goes right, the lower right quadrant points below the edge in the pocket and into the omitted strip. If it goes left or straight up, the upper right quadrant points into the pocket. These assertions hold inside a sufficiently small fixed neighborhood by the local straight sides of $K^+$. Reflect at $B$. Thus the collapse argument of §2 still applies. Noncollapsed limits at the endpoints are excluded by support.

The [checker](../RAYSWEEP.md) computes both sides of (1) independently for regular inputs. It uses the real lift, so different turns of the same direction need not contribute together. On the six-vertex example of L157 the nonzero pair $(0,-1)$ has both endpoint readings zero. The four selected inscribed squares have headings in ascending order approximately
$$
           123.51^\circ,\quad127.43^\circ,\quad129.04^\circ,\quad132.60^\circ
$$
with signs $-1,+1,+1,-1$. Between the successive headings the three exterior degrees are $+1,0,-1$. The tests also compare the two sides at rational directions just to either side of each jump.

The family in §3 would be a consequence of odd $D$ under square exclusion. No contradiction is known from its angular range alone.
