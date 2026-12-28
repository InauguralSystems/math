# A108 · The fourth corner outside

Status: Proof draft

**Answer.** Requiring the fourth corner to be strictly outside preserves the odd side count. One can run the transfer argument with exterior windings. It gives $S_E+D_E=1$ modulo two for the exterior tests below. The comparison with [A81](route.md) leaves two correction terms involving the direction to the fourth corner. Even the signed balances in §5 permit both $(S,D)=(1,0)$ and $(0,1)$ modulo two with **the same exterior table**. This is a limitation of these equations. Realizability of formal tables on a square-free curve is a separate question.

**Later comparison.** [A110](splitpole.md) follows both windings through the mixed region. Its additional identity recovers $D$ and excludes the second formal table of §5.

[A300](triplegate.md) combines (8) with [A60](orders.md) to obtain the [A184 barriers](completiongate.md) on every square-free Jordan curve.

## 1. Which counts survive the change of side?

As in [L104](route.md), suppose a Jordan curve has no inscribed square in any order. A support point lies on the boundary of its convex hull. The traversal $p$ has period one and positive orientation. For three support times $s<t<w<s+1$, move the ordered chord in time coordinates along
$$
 \begin{aligned}
 (s,t)&\longrightarrow(s,w)\longrightarrow(t,w)\longrightarrow(t,s+1)\\
      &\longrightarrow(w,s+1)\longrightarrow(w,t+1)
                                      \longrightarrow(s+1,t+1).
 \end{aligned}
$$
Write $\Gamma$ for the curve, $I$ for its bounded open interior and $E$ for its open exterior. The geometric order of the square is $U,P,Q,R$ counterclockwise. Keep $U,P,Q$ on $\Gamma$. The subscript on each count specifies $R\in I$ or $R\in E$ strictly. Use the following three readings.
$$
 \begin{array}{c|cc}
      &\text{prescribed pair}&\text{tested boundary point}\\ \hline
 x&UP&Q=P+i(P-U)\\
 z&PQ&U=P+i(Q-P)\\
 y&UQ&P=U+(1-i)(Q-U)/2.
 \end{array}
$$
Use signed contact degrees with entry of the tested point into $I$ positive on **both** readings of $R$. At transverse crossings this is the entry count minus exits. Equivalently use the residual $p(v)-Z(l)$ in the variables loop time $l$ and missing boundary time $v$, with $Z$ the tested point. Brackets select locally constant labels.

On a moving side $A,B$ put $L=A+i(B-A)$ and $M=B+i(B-A)$. In $x$ the point $M$ hits and $L=R$. In $z$ the point $L$ hits and $M=R$. Write $\delta$ for signed distance positive inside. The two horizontal rays of the winding test $(\delta(L),\delta(M))$ give
$$
                 x_I=-x_E,\qquad x_I\equiv x_E\equiv1\pmod2.       \tag{1}
$$
Here the odd winding is exactly the input to A81. The same comparison applies to $z$. Also, separately in each region and for any common locally constant contact label,
$$
                 x_I+z_I+y_I=0,\qquad x_E+z_E+y_E=0.             \tag{2}
$$
Indeed the three-gap proof of A81 applies verbatim to either strict region. In a chronological order, on each truncated end face use the starting time of the long gap followed by the third clock. Cyclic changes of the three coordinates preserve orientation. Reversing the gap changes the frozen gap to its complement and translates the starting clock. Solving the complex triangle residual for another vertex multiplies it by a nonzero complex constant. Thus the three face signs agree in the stated convention.

These arguments allow nonisolated contacts. On compact gap bands a collision forces total collapse, and the other possible loss of isolation is a square. This gives the same compact isolating neighborhoods as in A81.

## 2. The direction missing from the exterior

For a boundary base $B$ let $\phi_B$ be a continuous real argument on the closed interior punctured at $B$. For the other corners within this domain put
$$
     e_B(X,Y)=\frac{\phi_B(Y)-\phi_B(X)-\operatorname{Arg}((Y-B)/(X-B))}{2\pi},
$$
with principal argument. Use the three integers
$$
       a=e_U(Q,P),\qquad c=e_Q(U,P),\qquad t_0=e_P(U,Q)
$$
on either side. Let $g=1$ in chronological order $UQP$ and $g=0$ in $UPQ$. Then
$$
                         t_0=c+g-a.                              \tag{3}
$$
For $R\in I$ also put $b=e_U(Q,R)$, $d=e_Q(U,R)$, $n=a+e_P(U,R)$. The A81 tests at $U,P,Q$ are respectively
$$
            a=b=0,\qquad n=a=c+g,\qquad c=d=0.                   \tag{4}
$$
Recall that the A81 test at a boundary base passes if the three other corners have lifted arguments of range less than $\pi$. Hence $S=x_I[U,P\text{ pass}]$ and $D=y_I[P\text{ fails}]$, reduced modulo two. To see (4), any two of the geometric rays at a vertex differ by at most a right angle on their principal branches. Passing the range test means all differences are principal.

To verify (3), use a real lift $\beta$ of the forward secant direction on real clocks less than one lap apart. Reversal to the next lap adds $\pi$ and shifting both times by one adds $2\pi$. These identities hold on a circle and persist under a positive embedding deformation by Jordan–Schoenflies and the Alexander trick. At each base the lift differences agree with those of $\phi$ by connectedness of the punctured boundary. With $\gamma=\beta_{UQ}$ and starts on the lap beginning at $U$, the directions $UP$ and $QP$ have lifts $\gamma-\pi/4+2\pi a$ and $\gamma+5\pi/4+2\pi c$. Reversing them to compare $PU$ and $PQ$ adds the extra turn $g$ in (3).

When $R\in E$, **there is no continuous exterior analogue of this single-base argument on the whole exterior**. A large circle in $E$ winds once about $B$. Following a path to $R$ with one extra such turn changes a real argument by $2\pi$. The comparisons between boundary rays still make sense using the original closed interior. Even granting a separate choice of sheet for the ray to $R$ at each base, the possibility of fitting that ray is just the test on the two boundary rays.

There is a canonical relative reading. For a forward arc from $A$ to $B$, let $k_{AB}(Y)$ be its winding around $Y$ after the straight return. In the uses below the return misses $Y$. At a boundary target take the limit from the indicated side. Write
$$
                   h=k_{UP}(R),\qquad j=k_{PQ}(R).
$$
These are available on either side. On the exterior the difference of directions at two bases can also be read by lifting the argument of $(Y-B)/(Y-A)$ from zero at infinity. The ratio extends across infinity and is nonzero on the compactified exterior away from the two bases. Its lift agrees with the angle change on the arc by normalization at infinity. This recovers relative turns, leaving the individual sheet undetermined.

For an interior target the arc winding is the difference of the endpoint direction defects. Indeed the angle change along the forward arc equals the difference of the lifted directions from its endpoints to the target. One can extend the forward lifts to the interior by a disk chart, with a full turn added on shifting the starting clock one lap. The straight return removes the principal geometric change. In particular
$$
       h=n-b,\qquad j=d-n+g\qquad(R\in I).
$$
For $R\in E$, $k_{UQ}(R)=h+j$, since the extra full lap winds zero and the straight returns bound a triangle missing $R$. For $R\in I$ it is $h+j-g$.

At a boundary target the exterior limit equals the interior limit minus one if the point lies on the forward arc, and equals it otherwise. This follows by adding the complementary arc with its reverse return. The full winding drops by one and the arc missing the target has no jump. The three boundary readings are therefore
$$
\begin{array}{c|cc}
      &\text{from inside}&\text{from outside}\\ \hline
 k_{UP}(Q)&c+g&c\\
 k_{PQ}(U)&g-a&-a\\
 k_{UQ}(P)&1+c-a&t_0.
\end{array}                                                       \tag{5}
$$
In the last row the indicator of the forward arc is $1-g$. The first two use $g$. The interior column follows by the same endpoint subtraction as (3).

## 3. An exterior version of the supported-loop proof

When $L,M$ both lie in the closed exterior, flag the first endpoint of the moving side if
$$
                     k_{AB}(L)>0,\qquad k_{AB}(M)\ge0,            \tag{6}
$$
using exterior limits. This is a choice of test. It is useful because it is constant locally there and cannot flag both relevant vertices at an $x_E$ contact on the support loop. In fact by (5) the two versions of the flag on one exterior triangle are
$$
       F_U=[h>0,\ c\ge0],\qquad F_P=[-a>0,\ j\ge0].
$$
Apply (6) on $UP$ and $PQ$ respectively. Both flags would require $a<0\le c$. Support at $U$ forces $a=0$, and support at $P$ forces $t_0=0$, hence $a=c+g$. This proves the exclusion.

Define
$$
 S_E=x_E[\text{neither flag}],\qquad D_E=y_E[F_P].
$$
With $R$ strictly outside we have
$$
                         S_E+D_E\equiv1\pmod2.                    \tag{7}
$$
Indeed the maximum of the two signed distances is nonpositive on the closed exterior pair. Its signed crossing count on the flagged part gives
$$
                          x_E[F_U]+z_E[F_P]=0 .
$$
The return segment stays clear of the two targets. In a chart for the closed exterior the relative lifts extend continuously to boundary targets away from the bases, so the flag is locally constant there. The flagged part is compact and separated from the rest of this closed set. Cut off to a positive constant elsewhere, making the transition where the maximum is positive. Its total crossing degree on the circle is zero. Only one coordinate can vanish at a time. This proof works in Jordan charts with local degrees as in A81. Now apply (2) to $F_P$ and substitute in (1) to obtain (7). With the chosen entry signs the integer identity is $x_E=S_E-D_E-2z_E[F_P]$.

The individual flags are **different tests** from (4). A direct use of just $t_0$ at $P$ does not furnish the same transfer. Section 6 gives a concrete interval on which it changes.

## 4. Exact comparison with the interior parities

For each fixed triple label $(a,c,g)$ we have signed equalities
$$
             x_I=-x_E,\qquad z_I=-z_E,\qquad y_I=-y_E.           \tag{8}
$$
Forget $R$ entirely in each triangle problem. Deform the loop to a fixed gap, say $1/3$, and the curve to a parametrized unit circle through positive embeddings. This homotopy only tests three vertices, so squares during it cause no problem. The prescribed pair stays separated, all three labels persist at genuine contacts and the selected degree is constant. On the circle an inscribed right isosceles triangle in these roles requires a side gap of $1/4$ or $3/4$ or a diagonal gap of $1/2$. There are no triangle hits at $1/3$. Thus the total signed degree is zero. At the original loop it is the sum of the two strict counts. This argument for (8) also works on any particular loop missing squares in the three tests.

In order to keep the notation $S,D$ of A81, define four auxiliary counts
$$
 \begin{aligned}
 T&=x_E[a=t_0=0],& J&=y_E[t_0\ne0],\\
 H&=x_I[a=t_0=0,\ (b,n)\ne(0,0)],&
 K&=y_I[t_0=0,\ n\ne a].
 \end{aligned}
$$
Here $H,K$ count failures that are invisible on the boundary triangle. By (4) and (8),
$$
        S=-T-H,\qquad D=-J+K, \qquad
        S\equiv T+H,\quad D\equiv J+K\pmod2.                    \tag{9}
$$
The first two formulas use signed versions of $S,D$. In particular the two formulas (7) and $S+D\equiv1$ yield $S+S_E\equiv D+D_E$. They supply no independent equality of $S$ and $D$.

## 5. Checking the mixed regions as well

There is more information available than (8). Here $x_I[f_1,\ldots,f_k]$ denotes a signed table indexed by the **values** of the listed labels, with identical convention for the other counts. Equalities hold coefficient by coefficient. In addition to (2) and (8) the side loop gives
$$
 \begin{aligned}
 x_I[b-a,-a,t_0,n-a]+z_I[-t_0,n-c-g,d-c,-c]&=0,\\
 x_E[h,c]+z_E[-a,j]&=0,\\
 x_I[b-a,n-a,c]&=z_E[-t_0,-c,j],\\
 z_I[n-c-g,d-c,-a]&=x_E[-a,t_0,h].
 \end{aligned}                                                    \tag{10}
$$
In the region where both targets are inside, retain the individual direction defects at $A,B$ toward $L,M$, in the order $AL,AM,BM,BL$ relative to the ray to the other base endpoint. Subtraction as in (3) gives the first row. For both outside, retain the two exterior windings. In the region $L$ inside and $M$ outside, retain the defects toward $L$ at $A,B$ and the exterior winding at $M$. An $x_I$ entry leaves this region, while a $z_E$ entry joins it. That is the third row. Interchange the targets for the last row. Each calculation is the crossing degree of one region with locally constant labels. Take boundary limits in that region. They are locally constant on its closure by the disk chart and (5).

The same argument on diagonals, interchanging $U,Q$ at the other boundary hit, gives
$$
 \begin{aligned}
 y_I[a,b,c,d]+y_I[d,c,b,a]&=0,\\
 y_E[t_0,h+j]+y_E[-h-j,-t_0]&=0,\\
 y_I[b,d,t_0]&=y_E[c,a,-h-j].
 \end{aligned}                                                    \tag{11}
$$
For example in the mixed region with $P$ outside, $R$ inside, retain the two interior defects toward $R$ and the exterior winding at $P$. At the other hit, transposition interchanges the two ends and reverses the exterior winding since the full lap has winding zero about an exterior point. For a single loop on a curve with squares use the **transposed** loop for the second term in each row, including the right side of the last row. Under square exclusion these loops are homotopic through admissible loops.

### Two formal tables with the same exterior data

Use the order $(x,z,y)$ for each signed vector. Start with one interior row $(a,b,c,d,n,g)=(0,0,0,0,0,0)$ of weight $(1,-1,0)$ and one exterior row $(a,c,g,h,j)=(0,0,0,0,0)$ of weight $(-1,1,0)$. For the second table keep the exterior row unchanged and **subtract** the following seven interior rows from the first table, combining equal labels.
$$
 \begin{array}{rrrrrr|rrr}
 a&b&c&d&n&g&x&z&y\\\hline
 0&0&-1&-1&0&1&-1&1&0\\
 0&0&-1&0&0&1&1&-1&0\\
 0&0&0&0&0&0&1&-1&0\\
 0&0&0&0&0&1&-1&0&1\\
 0&0&0&0&1&1&1&0&-1\\
 0&0&0&1&0&0&0&1&-1\\
 0&0&0&1&1&0&-1&0&1
 \end{array}
$$
Every nonzero interior entry has a passing endpoint of its prescribed pair by (4). The exterior row has neither flag. Each row sums to zero. Grouping by $(a,c,g)$ gives zero in all three columns of the difference. Substitution gives zero change in (10) and (11). For example the nonzero changes in $x_I[b-a,n-a,c]$ cancel in row pairs $(1,2),(3,4),(5,7)$. The [signed checker](../OUTSIDE.md) verifies every coefficient.
$$
 \begin{array}{c|rr|rr|rrrr}
 \text{table}&S&D&S_E&D_E&T&J&H&K\\\hline
 0&1&0&-1&0&-1&0&0&0\\
 1&0&-1&-1&0&-1&0&1&-1
 \end{array}
$$
Consequently even the full exterior array with these five labels and all the listed balances cannot determine which interior alternative occurs. The tables only test the implications of those equations and support exclusions. They assert neither geometric realization nor compatibility with every other condition in the lab.

## 6. Two polygon checks on the distinction

The [example polygon](../examples/outside.json) is traversed through
$$
 \begin{gathered}
 (0,4),\ (-3,-4),\ (9,-5),\ (8,7),\ (3,7),\ (6,-3),\\
 (-2,-2),\ (-1,1),\ (1,-1),\ (4,-1),\ (4,1),\ (1,5).
 \end{gathered}
$$
Use support indices $0,2,11$ with one unit per edge. At clocks $(0,15/2,19/2)$ the vertices are $U=(0,4),P=(0,0),Q=(4,0),R=(4,4)$. The three boundary directions have $a=c=t_0=0$. Indeed each open edge of the triangle is interior. But with $\phi_P(Q)=0$ and $\phi_P(U)=\pi/2$, follow the boundary from $U$ through $(-3,-4),(9,-5),(8,7)$ and then the interior segment to $R$. The lifted direction ends at $9\pi/4$. The full label is $(0,0,0,1,1,0)$. This one contact contributes $-1$ to $H$ and $+1$ to $K$ on the two readings.

For a failure of triangle transfer on a particular exterior interval take the polygon
$$
         (0,0),\ (1,-1),\ (3,2),\ (3,-2),\ (7,6)
$$
with support indices $0,1,4$. Use the side loop with clocks $(l_1,l_2)$ for $A,B$. Between the two crossings below $L,M$ are both strictly outside. At both ends $L$ hits and $M$ is outside.
$$
 \begin{array}{c|c|c}
 (l_1,l_2)& L&M\\\hline
 (5/3,5)&(10/3,-4/3)&(1,-7/3)\\
 (2,5)&(5,-1)&(2,-3)\\
 (3,5)&(1,-5)&(-2,-3)\\
 (4,5)&(13,-1)&(6,-7)\\
 (4,6)&(14,0)&(8,-7)\\
 (128/27,6)&(118/27,20/27)&(32/9,-49/27)
 \end{array}
$$
Interpolate each column linearly. For the strict exclusions use that the polygon satisfies $y\ge-2$ and $2x-y\le8$, splitting an edge where it crosses $y=-2$ if needed. In the $z$ reading $P=A,Q=B,U=L$. The angle lift from $PQ$ to $PU$ changes from $-3\pi/2$ at the first crossing to $\pi/2$ at the last. At the first crossing $A$ lies inside the clockwise triangle $B,(7,6),L$ and its first two sides are a boundary path avoiding $A$. At the last crossing $A$ is supported. Thus the triangle test at $P$ changes even though the exterior winding pair of (6) is constant.

Both polygons have squares elsewhere. They test local distinctions and the loop identities. The global three-gap comparison requires the hypothesis of §1.
