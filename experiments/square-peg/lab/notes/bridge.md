# A74 · Reading the side cut on diagonal components

Status: Proof draft

Assume a positive Jordan traversal has no inscribed square in any order. Then at least one of the following must occur.

* One strict side component with **all four angle defects zero** supports a spanning family for every prescribed continuous interior depth ratio, including equal depth.
* A fixed strict diagonal component has an odd contact count in one specified angular class. It supports a spanning family with a prescribed depth inequality and harmonic-measure order, with equality in at least one comparison.

The parity identity in §4 specifies which count is odd. We also obtain an exact observer test for the side cut of [A65](common.md), including its equality case.

Use A65's side $AB$ with $A=0,B=1,D=i,C=1+i$ and defects $\lambda=(r,u,p,v)$. Let $q$ be an arbitrary integer, not necessarily the fifth defect of a square.

At a single contact use an **ordered diagonal** $(U,Q)$ with the right and left observers
$$
 P=P_+(U,Q)=U+\tfrac{1-i}{2}(Q-U),\qquad
 R=P_-(U,Q)=U+\tfrac{1+i}{2}(Q-U).
$$
Here we use [A72](prism.md). At the contacts under study $P$ lies on the boundary and $R$ is interior. The identifications with side contacts are
$$
\begin{array}{c|cccc}
 &U&Q&P&R\\\hline
 C\text{ hit }(x)&A&C&B&D\\
 D\text{ hit }(z)&D&B&A&C.
\end{array}
$$
Let $X,Y$ be the windings of the forward arc $UQ$ with straight return about $R,P$, respectively. At $P$ use the reading from the inside. Both are constant on every component $H$ of the ordered diagonal set with **both** observers interior, and persist on its single-contact limits. Under transposition the two integers become $(1-Y,1-X)$. Thus $X-Y$ is independent of diagonal orientation.

**Side cut.** The condition $L\le -1-2q$ of A65 on these contacts is exactly
$$
 \begin{array}{ll}
 C\text{ hit}: & X-Y\ge q-r-p,\\
 D\text{ hit}: & Y-X\ge 1+q-r-p.
 \end{array}                                                    \tag{1}
$$
In particular on the two lines of A65 §5, $q=r+p$. The cut keeps $C$ hits with $X\ge Y$ and $D$ hits with $X<Y$. This requires only the orientation-independent comparison of the two diagonal winding numbers. The equality case goes with the $C$ hits.

## 1. Calculation in lifted angles

Write $\beta_{ST}$ for a real lift of the direction from a boundary point $S$ to another boundary or interior point $T$. For two boundary points take $T$ on the next positive lap from $S$, as in A65. One can extend continuously over interior values of $T$ by the disk chart and embedding deformation. In disk coordinates the forward directions lie on the inward semicircle and have their continuous real branches. Advancing the starting point by one lap adds $2\pi$ to the lift for either kind of endpoint. With $\gamma=\beta_{AB}$, A65's formulas for $\beta_{AD},\beta_{AC},\beta_{BC},\beta_{BD}$ remain valid when one of $D,C$ is interior, by the same chart transport.

Here is the additional direction. Write $\ell=\lceil L/2\rceil$. On a $D$ hit put $e=1$ if $D$ is on $AB$, zero if on $BA$. On a $C$ hit put $e=1$ if $C$ is on $BA$, zero if on $AB$. These two arc conventions give $L=2\ell-1+e$ in both cases. Then
$$
 \begin{array}{ll}
 D\text{ hit}:&\beta_{DC}=\gamma+2\pi(1-e-\ell),\\
 C\text{ hit}:&\beta_{CD}=\gamma+\pi-2\pi\ell.
 \end{array}                                                     \tag{2}
$$
To check the branches, take the centered unit disk with $A=-1,B=1$ and parameter $\phi$ for the contacting point running from $-\pi$ at $A$ to $\pi$ at its next occurrence. The inward real angles there are $(\phi+\pi/2,\phi+3\pi/2)$ relative to $AB$. For $D$ on the lower semicircle these lie in $(-\pi/2,3\pi/2)$, and for $D$ on the upper in $(\pi/2,5\pi/2)$. Translating A65's interval for $\theta$ by $2\pi(1-e-\ell)$ therefore gives precisely the needed disk branch for $DC$. For $C$ use the opposite angle $\theta+\pi$ and subtract $2\pi\ell$. Transport to the physical square.

The argument increment around an interior target $Z$ along an arc $S\to T$ equals $\beta_{TZ}-\beta_{SZ}$ when the starting times for $S,T$ are in that order on a single lift. This uses the common $\pi$ shift for reversing the two vectors. It continues to a distinct boundary target by interior limits. The straight return $Q\to U$ contributes $-\pi/2$ at $R$ and $+\pi/2$ at $P$. Substitution gives
$$
 \begin{array}{c|cc}
 & X & Y\\\hline
 C\text{ hit}&-\ell-r&p+e\\
 D\text{ hit}&\ell+p&1-r-e.
 \end{array}                                                     \tag{3}
$$
For the second row one can first use the opposite direction $BD$. The forward $BD$ readings at $A,C$ are $r+e,1-\ell-p$ since the starting time for $D$ must be advanced when $e=1$. Reversing the diagonal gives (3). For $AC$ use $\beta_{CB}=\gamma-\pi/2+2\pi(p+e)$ and (2). Formula (1) is immediate by taking the appropriate integer part.

## 2. Full labels on a diagonal component

Relative to $\gamma'=\beta_{UQ}$ let $(a,b,c,d)$ be the integer defects in the directions $UP,UR,QP,QR$ from the angles
$$
             -\pi/4,\quad\pi/4,\quad5\pi/4,\quad3\pi/4.
$$
The last two starting times are on the forward lap from $U$. In the two-interior region these are locally constant on $H$ and transposition takes them to $(d,c,b,a)$. Directly
$$
                 X=d-b,\qquad Y=1+c-a.                         \tag{4}
$$
On its $P$-boundary put $g=1$ if $P$ lies on the forward arc $QU$, zero on $UQ$. Let $n$ be the integer defect of $PR$ from $\gamma'+\pi/2$, taking the starting time of $P$ on the positive lap from $U$. These labels are locally constant on single contacts. The same data $(a,b,c,d,n,g)$ reconstruct the side defects for both readings:
$$
 \begin{array}{c|cccc}
 &r&u&p&v\\\hline
 x & b-a&-a&c-a+g&n-a\\
 z & a-c-g&n-c-g&d-c&-c.
 \end{array}                                                     \tag{5}
$$
Indeed for $x$ one has $\gamma'=\gamma+\pi/4+2\pi u$, $g=1-e$, and $\beta_{PR}=\beta_{BD}$. For $z$ one has $\gamma'=\gamma+7\pi/4+2\pi(v-e)$, $g=e$, and $\beta_{PR}=\beta_{AC}+2\pi$ by the starting time. When computing the $Q=B$ directions for this last row, advance $B$ one lap if $e=0$. These give (5) by subtraction. In particular $a,b,c,d,n,g$ can be used on the true single-contact set even if an individual boundary point belongs to the closures of more than one $H$.

The two common-index conditions in (5), **including vanishing of the individual connector windings**, are
$$
 \begin{array}{c|cc|c}
 &r=u&p=v&j\text{ when both hold}\\\hline
 x&b=0&n=c+g&n\\
 z&n=a&d=0&g-a.
 \end{array}                                                     \tag{6}
$$
A support at $U,Q,P$ respectively requires
$$
 U:\ a=b=0,\qquad Q:\ c=d=0,\qquad P:\ n=a=c+g.                \tag{7}
$$
Indeed directions based at a supported point, including directions to the interior observer, stay on its inward semicircle in the physical plane. Thus the defects there are principal. For $P$ one may use either (5) and A65 §7.

## 3. A parity reduction

Use the signed counts of A72 for the directed gaps $x=UP,z=PQ,y=UQ$, reduced modulo two. Sum over locally constant classes using brackets for restrictions. Write $G$ for the test $n=a=c+g$ in (7), irrespective of whether $P$ actually attains a support. In particular $y[G]$ is the diagonal count of that class.

The three-gap sum $x+y+z=0$ holds separately for each refined label $(H,a,b,c,d,n,g)$ by the same argument as in A72 §2. For clarity, $(a,b,c,d)$ are constant on the strict component. The additional contact labels $n,g$ are locally constant on actual single contacts. On compact gap bands or the truncated triangle simplex used there, separate their finitely many compact classes first by open neighborhoods. For all sufficiently small positive collar widths the retained solutions stay in those neighborhoods by compactness. This defines the refinements without treating $P$ on an inner collar as a point of the original boundary. Choices on overlapping compact bands agree for sufficiently small widths by the same limit argument. The projected counts summed over components agree with the usual single-contact degrees at zero width by homotopy. The three-end relation, pullback to loops and spanning families of A72 thus apply to the refinements. A nonzero $x$ class reaches a support at $U$ or $P$, a nonzero $z$ at $P$ or $Q$, and a nonzero $y$ at $U$ or $Q$, by the spanning-family argument. Thus (6) on a nonzero side class automatically includes the support alternative in A65.

Each tuple counted by (6) on a contributing class thus occurs exactly once in the sum over A65’s two lines, with $q=r+p$, including the origin only once. Conversely every tuple on those lines passes (6). Using the odd total of A65 §5 and (1), put $I=\mathbf 1_{X\ge Y}$ to obtain
$$
       x[I,b=0,n=c+g]+z[1-I,d=0,n=a]=1\pmod2.                  \tag{8}
$$
In (8), replacing $I$ by $1-I$ and $1-I$ by $I$ also holds. This is because the two cuts together include the total $C$ and $D$ counts of each of the chosen $\lambda$ classes, which agree modulo two. Indeed the minimum of the two signed distances has zero total degree on an isolating neighborhood of the weak class on the fixed gap circle, by A65 §6. Consequently
$$
       x[b=0,n=c+g]=z[d=0,n=a]\pmod2.                            \tag{9}
$$
If this common parity is odd, one of the contributing side tuples is odd. A65's argument with the difference of the two signed distances then produces an equal-depth family with that tuple. Equation (8) alone leaves this parity undetermined.

The first term in (8) has an extra support exclusion. If $Q$ is supported at any member of its spanning class then $c=d=0$, $n=g$, and $X=0\ge Y=1-a$. By (7) a support at $U$ or $P$ somewhere forces $a=0$ or $a=n$. Thus necessarily $a=n=g=1$. Except at this tuple $Q$ is buried. This argument uses the oriented $AC$ contact. Transposing or reversing side labels requires the corresponding change in (5).

## 4. A zero-defect parity

Put $x_0=x[\lambda=0]$ and $z_0=z[\lambda=0]$, each using its own side reading from (5). Then
$$
                    x_0=z_0=1+y[G]\pmod2 .                     \tag{10}
$$
Indeed partition the nonzero supported side tuples into two sets $V$ with $r=u=0$, and $U_0$ with $p=v=0$. The signed entry counts at any one side tuple sum to zero across the two readings by the minimum argument in §3. In particular $x[U_0]=z[U_0]$ modulo two.

If an $x$ class has nonzero degree, failure of $G$ forces $a=b=0$ by (7). Its side tuple then lies in $V$ since $c+g,n$ cannot both be zero. Conversely a tuple in $V$ fails $G$ since $G$ makes $p=v=0$ in the first row of (5). Likewise on contributing $z$ classes failure of $G$ is equivalent to membership in $U_0$. Thus
$$
 1+x_0=x[V]+x[U_0]=x[\neg G]+z[\neg G]=y[\neg G]=y[G]
                  \pmod2 .
$$
Here the first step uses A72's odd total $x$, and the last uses its zero total $y$ by transposition.

If $x_0$ is odd, on the weak side class of defects zero take the continuous test
$$
     \frac{\delta(D)}{\delta(D)+\delta(C)}-\lambda_*(A,B)
$$
for any continuous $\lambda_*$ into $(0,1)$ on the side cylinder. Here $\delta$ denotes distance to the boundary. The single contacts give opposite strict signs for the two targets and the negative part has odd contact degree $z_0$. The proof of [A69](strip.md) §2 applies verbatim with this sign assignment. The necessary compactness for choosing the component simultaneously uses a finite list of these tests, all with the same strict signs on single contacts. One fixed strict side component therefore supports a connected spanning family for each prescribed ratio. Its two arc windings vanish and its connector word is trivial by [L27](free-group.md).

## 5. If the diagonal class is odd

Suppose $y[G]$ is odd. Choose a component $H$ for which $y_H[G]$ is odd and $y_{H^*}[G]$ even. Such a pair exists by finiteness and the absence of a fixed component in A72. On $H$ the four defects are fixed, so $G$ specifies the unique values $g=a-c\in\{0,1\}$ and $n=a$. The $y$ family reaches a support at $U$ or $Q$. Hence
$$
  (a,b)=(0,0)\quad\text{or}\quad(c,d)=(0,0),
  \qquad Y=1-g\in\{0,1\}.
$$
If $y_H$ itself is odd, A72 already gives spanning families at all interior depth ratios. If it is even, $y_H[\neg G]$ is odd as well, so two different classes of $P$ contacts span the gaps in the same component's closure.

Here is a joint geometric restriction in either case. Normalize $U=0,Q=1$ and take the A69 strip chart with these endpoints. Write $p_*,r_*$ for the disk preimages of $P,R$. Let $\psi$ be the real lift of the direction of $W(r_*)-W(p_*)$ as in A69 §1, beginning the angle transport in the physical square at $\pi/2$ for $PR$. On $H$ put
$$
        m=-a-c,\qquad \rho=\frac{\delta(P)}{\delta(P)+\delta(R)} .
$$
For every continuous prescription $0<\lambda_*<1$ on the diagonal cylinder, a connected spanning family in $H$ satisfies
$$
       m\pi\le\psi\le(m+1)\pi,\qquad \rho\le\lambda_* ,          \tag{11}
$$
with at least one equality. The same constraints occur somewhere on every odd-winding loop of diagonals. In particular one may take $\lambda_*=1/2$. The angular interval compares the harmonic measures of the return arc $QU$ at $P,R$. The measure at $R$ is at least that at $P$ if $g=0$, at most that at $P$ if $g=1$. At either angular endpoint these harmonic measures agree.

To see the contact values, at a $P$ contact the floor of $\psi/\pi$ is
$$
                           g-2n.                                 \tag{12}
$$
Indeed the inward real direction at $p_*$ is the pulled-back angle plus $2\pi n$. It lies in $(-\pi/2,3\pi/2)$ for $g=0$ and $(\pi/2,5\pi/2)$ for $g=1$, as in §1. The strip correction has magnitude below $\pi/2$ and the sine of the strip direction is positive for $g=0$, negative for $g=1$. These facts give (12). Since $a-c$ is 0 or 1, the interval with floor $m$ is equivalent to $G$ on this component's $P$ contacts.

On the weak diagonal set with these four defects consider
$$
      f=\max\{\rho-\lambda_*,\ m-\psi/\pi,\ \psi/\pi-m-1\}.
$$
This function is strictly positive at $R$ contacts and at $P$ contacts failing $G$, strictly negative at $P$ contacts satisfying $G$. Its zero set in $H$ is closed in the open cylinder. Indeed limits with two interior targets stay in the component, and a single-contact limit would have a strict sign. No simultaneous boundary contact is possible.

On an odd-winding loop avoiding this zero set, perform the two-sided collar count of A72 §3 within $H$. Restrict the compact joint closed condition there to $f<0$, a clopen part by avoidance. For all sufficiently small collar widths the only retained entries are the specified $P$ contacts by the strict signs and compactness. The signed total on this part is zero on the loop, contradicting the odd $y_H[G]$. Thus the zero set meets every such loop. Compact-band separation and diagonal limits give (11). The argument permits either equality to occur at different chords.

The [exact checker](../BRIDGE.md) compares the two readings on polygonal contacts and tests the refined identities. The alternatives do not exclude either kind of spanning family on an arbitrary Jordan curve.
