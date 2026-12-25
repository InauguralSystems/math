# A110 · Reading both parities from the exterior diagonal

Status: Proof draft

**Answer.** On the original [L104](route.md) diagonal loop keep the fourth corner $R$ strictly outside. Count contacts at which **either** of the two consecutive windings about $R$ is nonzero, counting the contact just once. This gives $D$ even with signs. The complementary parity gives $S$ under the square-free hypothesis. No bound on hull gaps and no extra observer are needed.

## 1. The exterior test

Write $\Gamma$ for the positively traversed Jordan curve, $I$ for its open interior, $K=\overline I$ and $E$ for its open exterior. In geometric counterclockwise order take $U,P,Q,R$. Prescribe the ordered chord $UQ$ and compute
$$
          P=U+(1-i)(Q-U)/2,\qquad R=U+(1+i)(Q-U)/2.
$$
Count the contacts $P\in\Gamma$ with $R$ strictly in the indicated region. Use $+1$ for entry of $P$ into $I$ in either count. For arbitrary contacts use the signed degree of $p(v)-P(l)$ with loop time $l$ first and unknown boundary clock $v$ second, as in [A108](outside.md).

For $T\in E\cup\Gamma$ take a continuous real argument $\phi_T(Z)$ of $Z-T$ on $K\setminus\{T\}$. This is possible by a Jordan disk chart. Put
$$
 e_T(X,Y)=\frac{\phi_T(Y)-\phi_T(X)-\operatorname{Arg}((Y-T)/(X-T))}{2\pi}
$$
using the principal argument. For $R\in E$ set
$$
                    h=e_R(U,P),\qquad j=e_R(P,Q).
$$
These are exactly the two A108 windings of the forward arcs $UP,PQ$ closed by their straight returns. Indeed the arc gives the lifted difference and the return subtracts the principal increment.

For $R\in I$ call $P$ good if the lifted arguments at $P$ of $U,Q,R$ fit in an interval of length less than $\pi$. Let $D=y_I[P\text{ bad}]$ as in A81. On the six-leg support loop of A81, provided no inscribed square occurs on that diagonal loop,
$$
 \boxed{\quad D=y_E[(h,j)\ne(0,0)].\quad}                         \tag{1}
$$
This is an **integer equality**. In particular, retain both windings even when their sum is zero. The exterior flag count $D_E$ in A108 §3 uses a different test.

In fact $y_E=0$ as a signed total on this loop. On a curve with no inscribed square in any order, A81 gives $S+D\equiv1$. Thus
$$
       D=-y_E[h=j=0],\qquad S\equiv1+y_E[h=j=0]\pmod2.       \tag{2}
$$
Here $S$ counts interior side contacts with both prescribed endpoints good. The only unresolved step on this route is still to prove $S\equiv D$ independently. Formula (2) by itself gives complementary parities for either value of the exterior count.

## 2. Following the two angles

Take any loop of distinct ordered boundary points $U,Q$ avoiding inscribed squares in this test. Let $\delta$ be signed distance, positive inside. On the closed set
$$
              f=\min(\delta(P),-\delta(R))\ge0
$$
we have $P\in K$ and $R\in E\cup\Gamma$. Consequently **both** $h$ and $j$ above still make sense. Even when $P$ leaves the boundary, it remains a target in the disk for the argument based at $R$.

These integers are locally constant on the closed set. Join the two targets in a fixed Jordan disk chart by the image of a straight chord of the model disk. Its open part is interior. At each limiting configuration this compact path misses $R$, including when $R$ reaches the boundary. The change of argument therefore varies continuously. The principal increments are each $\pi/4$. The corners stay distinct since the loop is compact and the prescribed endpoints never coincide.

The two faces $f=0$ are disjoint. At $P\in\Gamma$ the fourth corner is strictly outside. At $R\in\Gamma$ the point $P$ is strictly inside. Relabel on the second face by
$$
                  (U',P',Q',R')=(Q,R,U,P).
$$
The ordered chord has been transposed, with the same loop direction. The two integers become
$$
                  h=e_{P'}(Q',R'),\qquad j=e_{P'}(R',U').
$$
The rays to $Q',R',U'$ successively turn through $\pi/4$ in the plane. Their lifted range is less than $\pi$ exactly when both increments are principal. Thus the exterior failure in (1) is precisely the interior failure at $P'$ on this face.

For each fixed pair of integers the total signed crossing degree of $f$ on that part is zero. Indeed the selected part of $\{f\ge0\}$ is compact and separated from the rest. Cut $f$ off to a negative constant away from it, making the transition where $f<0$. A real function on a circle has zero total crossing degree. Near the first face $f=\delta(P)$ and near the second $f=-\delta(R)$. Thus the signed contact counts with the same labels agree. For nontransverse contacts, straighten the Jordan boundary in an oriented chart. Its tangential coordinate solves for the missing clock with degree one, and the normal coordinate tests entry. This gives the signed distance calculation by local degree, with no assumption of finitely many hits.

This proves (1) with the **transposed loop** on the interior side. On the A81 loop transposition just shifts the six legs by three, preserving their directions. More generally, under square exclusion the loops are homotopic in the ordered chord cylinder. Either argument gives the claimed comparison.

For the signed total $y_E$, take the maximum of the two signed distances on the whole loop. Its crossings count entry at either corner with the other strictly outside. Thus the total is $y_E$ plus its transposed version. It is zero, giving $2y_E=0$ over the integers on the A81 loop. This proves the first formula of (2) under the same local hypothesis as (1).

## 3. What the sum of the windings misses

At the interior face write $t_0=e_{P'}(U',Q')$. The two principal increments at $P'$ add to a right angle, so $h+j=-t_0$. Failure at $P'$ with $t_0=0$ is exactly the correction $K$ of A108 §4, denoted $K_{\rm corr}$ here to distinguish it from the disk. Thus
$$
  K_{\rm corr}=y_E[h=-j\ne0],\qquad D=y_E[h+j\ne0]+K_{\rm corr}. \tag{3}
$$
The first term in the expression for $D$ is $-J$ by A108 (9). Looking at the single winding of $UQ$ about $R$ discards the second term. A109 gave conditions for this correction to vanish. Equation (3) measures it directly in all cases.

## 4. Three signed comparisons

One can retain two more integers at the fixed endpoints and do the same calculation on sides. For reference the A108 labels are
$$
 \begin{aligned}
  a&=e_U(Q,P), & c&=e_Q(U,P), & t_0&=e_P(U,Q)=c+g-a,\\
  b&=e_U(Q,R), & d&=e_Q(U,R), & n&=a+e_P(U,R).
 \end{aligned}
$$
The second line is used only inside. Here $g=1$ in chronological order $UQP$ and zero in order $UPQ$. Write $x,z$ for the contacts prescribing the sides $UP,PQ$. The following signed equalities hold for **each fixed value of the displayed tuple**, in the entry convention of §1.
$$
 \begin{aligned}
 x_E[h,j,a,t_0]&=z_I[-a,b,c+g-n,d-c],\\
 z_E[h,j,c,t_0]&=x_I[-d,c,a-n,a-b],\\
 y_E[h,j,a,c]&=y_I[n-c-g,a-n,d,b].
 \end{aligned}                                                   \tag{4}
$$
As in §2 the right side in the last row uses the transposed loop. For each row it suffices that the loop avoid squares in that test.

For the first row keep $U,P$ on $\Gamma$, $Q$ in $K$ and $R$ in the closed exterior. The labels $a,t_0$ at $U,P$ both extend because the moving target $Q$ stays in $K$. At the other face use $(R,U,P,Q)$ as the new $(U',P',Q',R')$. Thus $h,j$ become $-a',b'$ and $a,t_0$ become $e_{P'}(R',Q'),e_{Q'}(P',R')$. Subtracting the principal angles gives the first row. In the second row keep $P,Q$ fixed on the curve as the prescribed pair, move $U$ into $K$ and use $(P,Q,R,U)$ at the other face. Then $h,j$ become $-d',c'$ and $c,t_0$ become $e_{P'}(R',U'),e_{U'}(R',P')$. In the last row use §2, where $a,c$ become $d',b'$. The signed cutoffs work in all three regions with the two additional labels.

## 5. What the equations decide

The two formal tables of A108 §5 agree on the old balances and share their entire exterior array. Its second table has $D=-1$ with zero exterior diagonal entries. It fails (1). Its first table passes (4). Thus (4) removes that ambiguity.

**Both parity alternatives still survive with different exterior data.** For a control, take the following signed rows adapting [A80](formal.md) at twist $-1$. Give the interior tuple the vector in the last column and the exterior tuple its negative. All other entries vanish.
$$
 \begin{array}{c|c|r}
  (a,b,c,d,n,g)&(a,c,g,h,j)&(x,z,y)\\\hline
  (0,0,0,0,0,0)&(0,0,0,0,0)&(1,-1,0)\\
  (0,0,-1,-1,0,1)&(0,-1,1,0,-1)&(-1,1,0)\\
  (0,0,-1,0,1,1)&(0,-1,1,0,0)&(-1,0,1)\\
  (0,-1,0,0,0,0)&(0,0,0,1,-1)&(0,1,-1)
 \end{array}
$$
Summing by the keys in (4) gives equality in all three rows. The two nonzero exterior diagonal entries have $(h,j)=(0,0),(1,-1)$ with signs $-1,+1$. Thus $D=1$ and $S=0$, whereas the first table of A108 has $D=0$ and $S=1$. Both have $D_E=0$ for the flags in A108. The [checker](../SPLITPOLE.md) compares every coefficient. These are controls for the displayed equations only. No simultaneous geometric realization is asserted.

**Dependencies.** The signed comparison (1) uses only the loop and the goodness test of A81, the winding notation of A108, Jordan–Schoenflies and local degree. The global parity formula (2) uses the A81 reduction, whose only numbered input is the odd winding in L83. A80 supplies an example. Neither the estimates in A109 nor any annulus statement is needed.
