# Reading the arc integer at the two base endpoints

Status: Proof draft

## 1. From the middle clocks to the full arc

Use the positive period-one Jordan traversal $\gamma$ and signed distance $\delta$ positive inside. Suppose there is no inscribed square with all four corners good in the sense of [L175](fourgood.md). Let $I=\gamma([a,b])$, $0<b-a<1$, have endpoints $A,B$ touched by open interior disks, possibly different. Use the arc integer $\mu(I)$ of [L178](contactlift.md).

**If $\mu(I)\ne0$ there is a compact connected family of all-good right trapezoids with all four clocks in $[a,b]$, in order, and either $V=A$ or $R=B$.** It meets every $0\le s\le1$ in the prescription
$$
\begin{gathered}
 V=\gamma(u),\quad R=\gamma(v),\quad w=R-V,\qquad a\le u<v\le b,\\
 S=V-i(1+st)w,\quad Q=R-i(1+(1-s)t)w,\qquad t>0 .               \tag{1}
\end{gathered}
$$
The case $s=1/2$ is a rectangle. At each extreme three vertices are corners of a square, and the fourth vertex lies strictly beyond its square position. If no configuration in (1) uses both $A,B$ as the base, the same endpoint works throughout the family.

We give a signed formula. The cut used in it matters if configurations based at one endpoint can shrink into that endpoint. Compare [L128](arcends.md) for a different family with a restriction on the partition points. Here the input is a particular nonzero contact arc, even when every neighborhood of its ends contains ordered parallelograms.

## 2. Contacts on both sides with a uniform exclusion

For a contact $A$ there are sequences of contacts $Y_j$ approaching $A$ from **each clock side**, with the following property on each sequence. There exists $h_0>0$ independent of $j$ such that on all-good hits of (1) anywhere on the curve with $0<v-u\le h_0$, neither $S$ nor $Q$ can be $A$ or any $Y_j$. The arc values between $A$ and $Y_j$ on the short side are zero for all sufficiently large $j$.

To find the contacts use the nested sets $C_r$ of [L183 `1–2](capchain.md) accessible from one fixed interior point. For small $r$ we have $A\in C_r$. Let $r_j$ decrease to zero. On the desired side, if there is a gap immediately adjacent to $A$ in $C_{r_j}$, take its other end $Y_j$. Both endpoints are nearest to the same center $O_j$ of clearance $r_j$. These gaps shrink. Otherwise take another point $Y_j$ of $C_{r_j}$ on that side arbitrarily close to $A$. By compactness of the centers at this fixed radius, we can take $|Y_j-A|<r_j/10$ and find centers $D_j,O_j$ of clearance $r_j$ touching $Y_j,A$ respectively with $|D_j-O_j|<r_j/10$. In the gap case set $D_j=O_j$. In both cases the segment $D_jO_j$ has clearance at least $0.9r_j$ and stays within $1.1r_j$ of $Y_j$.

After a subsequence the directions of $O_j-A$ converge. One fixed earlier disk $B(C,D)$ tangent at $A$ then contains all late $O_j$, as in [L181 §4](midarc.md). Indeed choose its direction with dot product above $1/2$ against all late directions and use $r_j<D$.

Let $F(Z)$ be the lifted change of argument on the complementary arc $R$ to $V$ about $Z$. At $F(Z)=3\pi/4$ both far corners are at distance at least $\sqrt3\rho(Z)$ from $Z$, with $\rho$ denoting clearance. This follows separately for each leg by [L181 (2)](midarc.md), with the weak inequality when that leg equals the base. If $S=Y_j$, goodness gives $F(Y_j)=\arctan(1/(1+st))\le\pi/4$. Starting along the radius to $D_j$ and then moving to $O_j$, the distance to $Y_j$ stays strictly below $\sqrt3$ times clearance apart from the starting point. Hence $F(O_j)<3\pi/4$. This works for $Q=Y_j$ with the other leg and for either corner at $A$ along the radius to $O_j$.

On the other hand $F(C)>\pi$ uniformly for short gaps. At an intermediate hit of $F(Z)=3\pi/4$ on $CO_j$, the four directions from $Z$ have maximum circular gap at most $3\pi/4$. Indeed in coordinates centered at $Z$ along $w$ the base ends are $(-x,d),(y,d)$ with $x,y,d>0$, $x+y=L=|w|$, $xy-d^2=Ld$. Thus $d\le L(\sqrt2-1)/2$. Their arguments lie in $(3\pi/4,\pi)$ and $(0,\pi/4)$. Both other heights are below $-L/2$, so those two rays make an angle less than $\pi/2$ by $xy\le L^2/4$. The two remaining gaps obey the bound by quadrants.

In particular $Z$ lies inside the trapezoid. For $|C-Z|\le D/2$ every vertex is at least $D/2$ away from $Z$. Otherwise one vertex $T$ points within $3\pi/8$ of $C-Z$ and
$$
                |T-Z|>2|C-Z|\sin(\pi/8)>D\sin(\pi/8)
$$
by expanding $|T-C|^2\ge D^2>|C-Z|^2$. Thus the trapezoid has diameter at least $D\sin(\pi/8)$. All four vertices lie on the short forward arc by [L180 §1](rhombfan.md), impossible for $h_0$ small enough. This proves the uniform exclusion.

At gap $h_0$ and $s=1/2$ the compact selected set stays a positive distance from $A$ at $S$. Hence the short arc to $Y_j$ has zero count there for large $j$. Lowering the gap preserves this reading by the uniform exclusion, so [L179 §2](arcflux.md) gives the asserted vanishing.

## 3. The signed boundary formula

Take such cuts $\alpha>a$, $\beta<b$ approaching $a,b$ from within, and a common small $h_0<b-a$. Require
$$
           \alpha<\operatorname{clock}(S)<\operatorname{clock}(Q)<\beta       \tag{2}
$$
in the lift $u<\operatorname{clock}(S)<\operatorname{clock}(Q)<v$. For $v-u\le h_0$ the two cut equalities are impossible by §2. On the compact band $h_0\le v-u\le b-a$, $a\le u<v\le b$, (2) holds automatically for sufficiently close cuts. Indeed a limit with $S=A$ or $Q=B$ contradicts the strict clock order. Compactness here follows from base separation, size bounding $t$, and exclusion of $t=0$. These assertions hold uniformly over $s$.

Take $0<h<\min(\alpha-a,b-\beta,h_0,1-b+a)$. On $v-u=h$ the restriction (2) with $a<u<v<b$ reads the joint middle count for $[\alpha,\beta]$. In fact the middle clocks cannot cross the seam of this arc while both belong to it. The gap is too short to span the complementary interval. The end margins then force both base clocks into $(a,b)$. At sufficiently small $h$ the negative of the degree in $(u,t)$ is
$$
                 \mu([\alpha,\beta])=\mu(I)
$$
by [L181](midarc.md), its right trapezoid extension and §2. We use clock intervals also for their images under $\gamma$.

Fix $s$. In coordinates $(u,t,v)$ impose $a\le u<v\le b$, $v-u\ge h$, $t\ge0$. Truncate $t$ above by size. Use the two outputs $(\delta(S),\delta(Q))$ on the all-good selection with (2). This is an isolated compact selection. The boundary sum of its degrees is zero, by local regularization or the boundary property of degree. The lower gap face contributes $\mu(I)$ since its orientation is minus $(u,t)$. The square and upper $t$ faces contribute nothing.

On the two remaining faces take a path of base pairs **from $(a,a+h)$ through $(a,b)$ to $(b-h,b)$**, and put the increasing path variable first and $t$ second. This orientation agrees with the boundary orientation on both faces, $(v,t)$ on $u=a$ and $(u,t)$ on $v=b$. The path is one interval through the corner even if there are simultaneous hits. Thus
$$
       -\deg_{\rm path,\,t}\big(\delta(S),\delta(Q)\big)=\mu(I).     \tag{3}
$$

No selected hits on this path occur at gaps below $\min(\alpha-a,b-\beta)$ because of (2). Therefore (3) is compact uniformly in $s$. For a nonzero arc some connected component of the selected path hits over $[0,1]$ meets every $s$. Otherwise each component has a relatively open and closed neighborhood missing a parameter value. A finite disjoint refinement would split the count into pieces each of constant degree and each missing a fiber, giving total zero. This proves §1.

In particular some contact arc of **every finite contact partition** supplies such a family, since the sum is odd. For an individual nonzero arc the conclusion constrains the original boundary itself. For instance, if the arc lies in closed right angles based at both ends, a rectangle hit needs its two rays at the chosen end to be precisely the two bounding rays. Excluding that possibility at both ends forces zero arc value.

## 4. A signed check on polygons

Allow squares on a positive Jordan polygon, use $s=1/2$ and omit (2). Assume no all-good square vertex lies at either cut. The same boundary sum works. The small gap face vanishes by monotone local projections on a polygon. The square face has orientation $(u,v)$ and contributes the signed count of all-good squares with all four clocks in the open arc, labeled starting at the first clock there. Thus (3) now equals that square count.

The [checker](../BASECUT.md) solves each endpoint problem independently of the squares. For the [example](../examples/basecut.json) the columns give the two contributions with the minus sign of (3) included, followed by the square count. Parentheses give unsigned counts. Clocks are in edge units, advancing across zero when needed.
$$
 \begin{array}{cc|rr|r}
 a&b&V=A&R=B&\text{squares}\\\hline
 0.1&5.9& 1\ (1)& 1\ (3)& 2\ (6)\\
 0.3&0.1&-1\ (3)& 1\ (3)& 0\ (6)\\
 0.3&5.9&-1\ (3)& 2\ (2)& 1\ (5)\\
 1.1&0.9& 1\ (5)& 0\ (0)& 1\ (7)\\
 3.1&2.9& 2\ (2)&-2\ (2)& 0\ (6)\\
 0.5&3.5& 0\ (0)& 0\ (2)& 0\ (2)
 \end{array}
$$
The checks concern the face signs and selection. They do not test the limiting contact construction of §2.
