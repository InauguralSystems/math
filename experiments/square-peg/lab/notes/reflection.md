# A132 · Recovering both signed counts from outside

Status: Proof draft

The [L154](mixedpath.md) comparison can be made **before using any oddness theorem**. At a short forward diagonal gap, keep the fourth vertex strictly outside. Group the signed entries by one integer $m$ and a pair of integers $b=(h,j)$. Write the table as $Y_m(b)$ and its row sums as $Y_m$. With $0$ denoting the pair $(0,0)$ when used as a pole label, the answer under square exclusion is
$$
 \boxed{\begin{aligned}
     Y_m &=-Y_{1-m},\\
     S_{\rm signed}&= Y_0(0)+\sum_{b\ne0}Y_1(b),\\
     D_{\rm signed}&= \sum_m\sum_{b\ne0}Y_m(b).
 \end{aligned}}                                                     \tag{1}
$$
These are **integer** equalities. The second formula computes the good side count directly. It does not take the complement of the diagonal count. The central rows 0 and 1 suffice for the good side. A fixed nonzero pair $(h,j)$ can have nonzero signed count only at $m=-h$ and $m=1+j$.

The only square exclusion needed for the signed reflections and reconstruction at a single length in Sections 2–3 is at that length itself. They also require the indicated winding labels to be binary. The global hypothesis enters when we transfer to loops.

## 1. Which signs and angles to use

Use the notation of L154. Let $\delta$ be positive signed distance inside a positively traversed Jordan curve. At the cut use side length $\ell$ strictly below $\sqrt2$ times the clearance of an interior point $o$. At a positive geometric square $A,B,C,D$ with the first three vertices on the curve take the degree of
$$
       (\delta(A),\delta(B),\delta(C))\quad\text{in }
       (A_x,A_y,\theta),\qquad B-A=\ell e^{i\theta}.
$$
Call the local sign $\tau$ for regular data. Use the same three positive outputs on both sides. This sign is independent of the choice of orientation on any one side circuit. L154's direction $\sigma$ for traversing a switch reverses with that orientation.

At an interior switch $D$ is strictly inside. At each of $A,B,C$ take the two successive defects from the next corner to the opposite corner, then to the previous corner. Denote the three pairs by $a,b,c$. For example
$$
  a=(e_A(B,C),e_A(C,D)),\qquad b=(e_B(C,D),e_B(D,A)).
$$
Here $e$ is lifted change in the closed interior disk less principal change, in turns. Each principal change is $\pi/4$. A pole passes the test of [L104](route.md) precisely when its pair is zero. On the active side $AB$, both $a,b$ and
$$
         E_{AB}=k_{AB}+r(a,b),\qquad r(a,b)=a_1+b_2
$$
are constant until a switch. The subscript 1 means the first entry, 2 the second. The integer $k_{AB}$ is the winding at $o$ of the forward arc closed by the straight return. This is the interior $E$ of L154 §1.

At a mixed diagonal use geometric order $P,S,Q,R$, with $P,Q$ on the curve, $S$ in the closed interior and $R$ in the closed exterior. Use
$$
 p=k_{PQ},\quad b=(h,j)=(e_R(P,S),e_R(S,Q)),\quad
 m=M=1+j+e_Q^*(R,P).
$$
The star uses the exterior lift corrected at $o$, as in L154 §2. At an interior switch $(A,B,C,D)=(Q,R,P,S)$, so the two definitions of $b$ agree. At an exterior switch $(A,B,C,D)=(P,S,Q,R)$, $S$ hits and $R$ is strictly exterior. The same $b$ is available there. At **either** end, with $E$ taken on the corresponding side, L154 gives
$$
                 E_{AB}=m-p,\qquad E_{BC}=1-m.                     \tag{2}
$$

## 2. Reflection on a single circuit

Take a regularized side circuit on either side as in [L151](sideloops.md). Suppose each of its switches has $p=0$ or $1$. This holds uniformly at sufficiently small cuts, since a short chord has a short forward or a short complementary arc in a disk missing $o$. Let $T_{p,m}$ sum $\tau$ on that circuit by $p,m$. Then
$$
             T_{0,m}=-T_{0,1-m},\qquad T_{1,m}=-T_{1,2-m}.         \tag{3}
$$

Indeed on any active portion the two end signs $\tau$ are opposite. Orient the two-zero locus using the two outputs of its active side in order, followed by the curve coordinate. At the third contact the derivative of the hitting output along that orientation has sign $\tau$. If the third hit is at the preceding vertex, moving its output from first to last is a cyclic permutation of three outputs. Relabeling a square preserves the domain orientation. One end enters the selected side and the other leaves it. This proves cancellation on each portion, also for the exterior choice of side.

Group the two incidences per switch by $E=e$. Using (2) gives
$$
          T_{0,e}+T_{0,1-e}=-(T_{1,1+e}+T_{1,1-e}).
$$
The left side is invariant under $e\mapsto1-e$ and the right under $e\mapsto-e$. Their common value has period one and finite support, so is zero. This proves (3), including $T_{1,1}=0$.

On a mixed interval the same cancellation holds for $\tau$, even when one end is interior and one exterior. Orient the two-zero locus by $P,Q$. At a hit of $R$, the order $P,Q,R$ differs from $Q,R,P$ by a cyclic permutation. At a hit of $S$, the order $P,Q,S$ differs from $P,S,Q$ by a transposition. Thus the two boundary tests $\delta(S)$ and $-\delta(R)$ for entering the mixed interval both have derivative sign $-\tau$. Summed over circuits, the two sides give opposite tables even with $b$ retained.

These arguments use a common cyclic regularization. Locally constant labels extend to the regularized pieces by compact separation as in L154. Every total over an isolated class is its degree on the original curve. The assertion for an individual circuit concerns the regularized circuits, without assuming a smooth parametrization of an actual component.

By (3) the sum of $T_{0,m}$ over $m>0$ has the parity of its sum over odd $m$. Exactly one index in each reflected pair is positive and exactly one odd. This parity equals $H-W$ by L154 (6), where $H,W$ are the heading and position windings of that circuit.

## 3. Recovering the two angles at one cut

Suppose $p$ is binary at all switches. Sum the interior signs $\tau$ with $p=0,M=m$ and middle pair $b$ to get $U_m(b)$. Use $V_m(b)$ for $p=1$. At each interior switch record the first active side $AB$ and its labels $E=e,a,b$. Let $Z_e(a,b)$ sum $\tau$ on these records. Use $Z_e^L(b)=\sum_c Z_e(b,c)$ and $Z_e^R(b)=\sum_a Z_e(a,b)$ for the two margins.

Equation (2) and cancellation on active portions give
$$
 \begin{aligned}
    U_m(b)+V_m(b)&=-Z_{1-m}^L(b),\\
    U_{m-1}(b)+V_m(b)&= Z_{m-1}^R(b).
 \end{aligned}
$$
The first equation reads the $BC$ incidences with first pair $b$, which cancel the corresponding $AB$ incidences. The second reads $AB$ with second pair $b$. Hence
$$
        U_m(b)-U_{m-1}(b)=-Z_{1-m}^L(b)-Z_{m-1}^R(b).              \tag{4}
$$
Summing from the negative end reconstructs $U$ uniquely. This uses the table of signed first-side incidences alone. One does not need to trace the diagonal intervals to compute their signed totals.

## 4. Transferring the signs to loops

Assume henceforth that the Jordan curve has **no inscribed square in any order**. On a short forward gap from $P$ to $Q$ let $Y_m(b)$ be the signed entry count of $S$ with $R$ strictly exterior, by the labels in §1. On the side loop of L104 define $X(a,b)$ by counting entries of $C$ with $D$ strictly interior, prescribing $A,B$ and retaining the first two pole pairs. For both, use positive starting time and entry into the interior as positive. L154 §3 gives independence of the choice of sufficiently short gap for the first table. L104's homotopy works with the individual pole pairs for the second table. In particular
$$
                      X(a,b)=0\qquad(a\ne0,\ b\ne0),               \tag{5}
$$
since a supported pole is good.

For every sufficiently small cut,
$$
       U_m(b)=Y_m(b),\qquad
       Z_e(a,b)=\big([e=r(a,b)]-[e=r(a,b)+1]\big)X(a,b).           \tag{6}
$$
Here is the orientation check. Use a prescribed pair $L,N$ at starting time $t$ and forward gap $g$. Write $f$ for the distance output at the tested third point and $\rho$ for the implied side length. On the band $g\le g_0,\ \rho\ge\ell$ choose $g_0$ small and then $\ell$ small enough that the gap face is complete. On the selected contacts the degree of $(f,\rho-\ell)$ in $(t,g)$ equals the entry count at $g_0$. Indeed on a regularized curve $f=0$ oriented by putting $f$ first, the positive length crossings enter the band and the positive gap crossings exit. For the long band $g\ge1-g_0$ the sign reverses. No other ends occur. As in L154, short and long bands pick out exactly pair windings zero and one at the cut. These degree calculations can be made by perturbing both outputs near the isolated compact locus, with the length and gap faces disjoint there.

In the physical pair variables use the four outputs
$$
             \big(\delta(L),\delta(N),f,\rho-\ell\big).
$$
Eliminating the two distances in positive boundary clocks followed by inward collar coordinates contributes a minus sign from columns two and four. Signed distance can be homotoped to the inward coordinate with the same zero set. Passing from the clocks to $(t,g)$ preserves sign. Alternatively use the first point, length and angle, a positive change of variables, and eliminate row four against column three, also giving a minus sign. Thus the cut sign **in pair-first output order** agrees with the $(f,\rho-\ell)$ sign. The argument by degree uses no differentiability of the boundary.

For $A,B$ the order is already $A,B,C$. The signs summed with $k_{AB}=0,1$ are respectively $X,-X$, proving the formula for $Z$. For $P,Q$ at the exterior switch, the order $P,Q,S$ reverses the triangle sign. Thus the exterior triangle sum at $p=0$ is $-Y_m(b)$. Mixed cancellation in §2 makes the interior sum $Y_m(b)$. This proves (6) and the reflection in (1).

## 5. The two possible indices

Substitute (6) into (4) and sum the differences. Each side entry $X(a,b)$ contributes its value at $(-r(a,b),a)$ and its negative at $(1+r(a,b),b)$ in the diagonal table. Explicitly,
$$
       Y_m(b)=\sum_{c:\ r(b,c)=-m} X(b,c)
                      -\sum_{a:\ r(a,b)=m-1} X(a,b).               \tag{7}
$$
Indeed these two contributions give the prescribed jumps and vanish sufficiently far to the left. For $b=(h,j)\ne0$ the support condition (5) reduces (7) to
$$
          Y_m(b)=[m=-h]X(b,0)-[m=1+j]X(0,b).                      \tag{8}
$$
When $h+j=-1$ only the difference survives. In all other cases the two entries can be read separately. These exclusions apply to signed counts. Individual contacts can cancel.

For the zero pair, $Y_0(0)$ counts $X(0,0)$ plus all $X(0,b)$ with $b\ne0,j=0$, less all $X(b,0)$ with $b\ne0,h=-1$. Adding the nonzero-pair entries at $m=1$ cancels exactly the last two groups by (8). This proves the formula for $S_{\rm signed}=X(0,0)$ in (1). The formula for $D_{\rm signed}$ is the transposed diagonal comparison of [L133](splitpole.md). At the other face of the mixed set the two defects at $R$ are precisely those of the tested boundary pole. Transposition preserves loop direction. Transport the resulting interior contacts to the support loop using square exclusion.

Consequently a single **exterior** comparison sufficient to close the route is
$$
           \boxed{\quad Y_0(0)\equiv\sum_{m\ne1}\sum_{b\ne0}Y_m(b)
                     \pmod2.\quad}                               \tag{9}
$$
It is equivalent to $S=D$ modulo two. The derivation of (1), (7) and (9) uses the definitions and loop transports of L104, L133 and L154 and the local side labels of L151 and L154. It uses neither the odd sum nor a calibration on a smooth curve. L104 gives the opposite parity using L83. An independent proof of (9) is **open**.

## 6. Both collapsed ends determine the full side table

Take a second exterior reading $\widetilde Y_m(b)$ at a forward gap sufficiently close to **one**, with exactly the same definitions of $m,b$ and the same positive entry sign. The long-band sign in §4 gives $\widetilde Y_m(b)=-V_m(b)$. By the first equation of §3,
$$
       \widetilde Y_m(b)-Y_m(b)=Z_{1-m}^L(b)
        =\sum_c\big([m=1-r(b,c)]-[m=-r(b,c)]\big)X(b,c).          \tag{10}
$$
Thus each entry creates a unit shift in the index of its first pole. All other contributions at its second pole agree. In particular, for each $b$ the difference has sum zero. Its first moment is the entire first-pole margin
$$
         L(b):=\sum_m m\big(\widetilde Y_m(b)-Y_m(b)\big)
                         =\sum_c X(b,c).                          \tag{11}
$$
For every nonzero $b$ this recovers $X(b,0)$, including the exceptional case $h+j=-1$ in (8). Then
$$
      X(0,b)=L(b)-\sum_m Y_m(b)\quad (b\ne0)
$$
by (7), and (1) already gives $X(0,0)$. This recovers **every** entry of $X$, since (5) kills the rest. The converse follows from (7) and (10).

Even without separating poles, the total moment of the difference is the signed count of all side entries. Oddness of that integer is the input of L104.

## 7. A moving interior point

Here is what prevents a direct homotopy of the two exterior readings. Fix $b$ and an integer $r$ for which
$$
                 \sum_{c:\ r(b,c)=r}X(b,c)\ne0 .
$$
Such a choice exists by the odd side count. For each pair $P,Q$ choose **any** interior point $o(P,Q)$ continuously, with image in a compact subset of the open interior. There is a contact with $S$ on the boundary, $R$ strictly exterior and pole pair $b$, at which **the chosen point lies on the open segment $RP$**. One may also prescribe the precise half-integer below.

On these contacts write $\Lambda$ for a real argument of $(z-Q)/(z-o(P,Q))$ on the closed exterior disk in the sphere minus $Q$. Form
$$
           B=1+j+\frac{\Lambda(P)-\Lambda(R)-\pi/4}{2\pi}.
$$
This is continuous on the selected contacts. Indeed one computes the difference by a compact path in an exterior chart avoiding $Q$, also for nearby configurations. The argument at the pole from $R$ to $P$ has principal change $\pi/4$. Consequently $B$ is a half-integer exactly when the two directions from the chosen point to $R,P$ are opposite. Near either collapsed end, $B$ rounds to $m$ because the correction at the chosen point is uniformly small. This integer agrees there with that for the original fixed $o$. In fact deform the point to $o$ in an interior disk chart. The deformation of the compact image stays in a compact interior set, so the rounding is valid uniformly near both ends.

If $B$ missed $1/2-r$, then the signed entry count with $B>1/2-r$ and pole pair $b$ would be constant between the two gap loops, by isolation on the compact intervening band. Yet (10) gives
$$
         \sum_{m\ge1-r}\big(\widetilde Y_m(b)-Y_m(b)\big)
                   =\sum_{c:\ r(b,c)=r}X(b,c).
$$
The nonzero difference proves the assertion with $B=1/2-r$. In particular one fixed choice of the pair and the half-integer works for every such interior point rule. Allowing the point to run arbitrarily close to the boundary near collapse would invalidate the uniform rounding argument.

## 8. Direct and reconstructed counts

At length $60$ on the six-vertex polygon of L154, the nonzero $p=0$ counts are
$$
 \begin{array}{c|c|rrr}
     m & b &\text{interior}&\text{from (4)}&\text{exterior}\\ \hline
     0 &(0,0)&-1&-1& 1\\
     1 &(-1,0)&1&1&-1
 \end{array}
$$
Both $p=1$ tables summed over $b$ vanish. The interior circuit has $H-W=-1$ but its signed sum for $p=0,m>0$ is $+1$. The parity conclusion in §2 allows this. This example checks the cut calculation. The polygon has squares.

For a separate test of the inversion take $b=(-1,0)$ and formal entries
$$
                  X(0,0)=1,\qquad X(b,0)=X(0,b)=2 .
$$
The two extra entries cancel completely from the short-gap table. On the long-gap table they yield $-2$ at $(1,b)$ and $+2$ at $(2,b)$, with first moment $2$ at this pole. This distinguishes the table from the one with $X(0,0)=1$ alone. The [checker](../REFLECTION.md) also tests both parity alternatives and signed recovery on 200 generated tables. These are tests of the formulas, with no claim of geometric realization.

```
python3 reflection.py examples/reflection.json --details --compare
python3 -m unittest -v test_reflection test_mixedpath
```
