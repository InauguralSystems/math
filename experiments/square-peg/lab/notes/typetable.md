# A126 · Recovering all angular types at one length

Status: Proof draft

Take a positively traversed Jordan curve $\Gamma$ and a side length $\ell>0$ at which it has no inscribed square. If it does have one at the cut, that is already a size witness. Use geometric counterclockwise order
$$
  (Z_0,Z_1,Z_2,Z_3)=(A,B,C,D)=(A,A+z,A+(1+i)z,A+iz).
$$
Count triangles of side $\ell$ with $A,B,C\in\Gamma$. The fourth point $D$ is determined by the first three. The following two measurements at this one length have different roles.

* With $D$ **strictly inside**, the signed counts by six angular defects determine the signed counts of all **larger** labeled squares, separately for each cyclic order and all eight angular defects. This part needs no reference point.
* If $\ell<\sqrt2\,\operatorname{dist}(o,\Gamma)$ for an interior point $o$, add the corresponding measurement with $D$ **strictly outside**. This also determines the parity of the larger **geometric** squares in every orbit of types, including types for which rotation forces the signed count to vanish.

All counts are degrees on isolated parts of compact zero sets. In particular these statements do not require transversality. They concern algebraic counts. Distinct geometric solutions with cancelling contributions can go undetected.

## 1. What is measured

Use signed distance $\delta$ positive inside. At $z=\ell e^{i\theta}$ take the degree at zero of
$$
        \big(\delta(A),\delta(B),\delta(C)\big)
            \quad\text{in }(\Re A,\Im A,\theta).                 \tag{1}
$$
We use **three positive signs on both sides**. This reverses the convention of [L146](lengthbins.md) for exterior triangles.

For $D$ inside, at each of the three boundary poles use [L145](mixedpair.md) with the interior disk. Write $e_i(j,k)$ for the lifted angle change from $Z_j$ to $Z_k$ about $Z_i$, less the principal change, in turns. Work in the closed disk with the pole deleted, so this does not depend on a path. Use subscripts modulo four and measure
$$
        \alpha_i=e_i(i+1,i-1),\qquad \beta_i=e_i(i+1,i+2),
                  \qquad i=0,1,2 .
$$
At a full square use the same definitions at all four poles. A type consists of these eight integers and the cyclic order of the four times on the traversal. The target signed count for each type is the degree on $|z|>\ell$ of
$$
   \big(\delta(A),\delta(B),\delta(C),\delta(D)\big)
             \quad\text{in }(\Re A,\Im A,\Re z,\Im z).            \tag{2}
$$

Let $\chi_i=0$ when $Z_i,Z_{i+1},Z_{i+2}$ occur on the curve in that cyclic order and $1$ for the reverse. At a triangle only $\chi_0$ is available. At a full square the six possible order vectors, in our column order, are
$$
                  0000,\quad0011,\quad0110,\quad1001,\quad1100,\quad1111.
$$
Indeed if $t_i$ are the times in one lap, $x_i=[t_i>t_{i+1}]$, $z_i=[t_i>t_{i+2}]$, then $\chi_i=x_i+x_{i+1}-z_i$. With $m=\sum x_i$ we get $\chi_0+\chi_2=\chi_1+\chi_3=m-1$. The two cyclic orders give the constant vectors and the other four are rotations of $0011$.

At each available triple,
$$
          \beta_i+\alpha_{i+1}+\alpha_{i+2}-\beta_{i+2}=-\chi_i.   \tag{3}
$$
In fact these are the three triangle defects, splitting the last angle by taking a difference. The principal changes sum to $\pi$. The interior changes sum to $\pi$ in chronological order and $-\pi$ in reverse. For chronological times $P<Q<R$ in one lap, let $v_{PQ},v_{QR},v_{PR}$ be the real forward secant directions using the lift in L146 §2. The changes at $P,Q,R$ are
$$
             v_{PR}-v_{PQ},\qquad v_{PQ}+\pi-v_{QR},\qquad
             v_{QR}-v_{PR}.
$$
Their sum proves (3), including at the cut. Thus the six integers already determine the order bit there. Summing (3) over the full square gives $\sum\alpha_i=-d_\chi$, with $d_\chi=\tfrac12\sum\chi_i$.

## 2. Relabeling one cut supplies four projections

Start the three boundary equations at index $i$, omitting $j=i-1$ into the interior. Relabel (1) accordingly, moving the three measured pairs to positions $i,i+1,i+2$, and **multiply the degree by $(-1)^i$**. This gives exactly the sum of the degrees (2) with the specified six labels and bit $\chi_i$. The relabeling preserves domain orientation both at fixed length and in the full space. The sign comes from cyclically permuting four outputs.

To check the length sign, vary $\rho=|z|$ from $\ell$ to a bound above the diameter. Use the three ordered outputs followed by the missing output $H=\delta(Z_j)$. Orient the inverse curve of the first three equations by placing their outputs first and then the curve coordinate. The change in $[H>0]$ counts crossings with the sign of the four-output degree. The only contributing length face is the lower one. Its boundary sign is minus the sign of the derivative of $\rho$ along the curve. This equals the three-output slice sign since deleting row four and column three in $(\Re A,\Im A,\rho,\theta)$ has negative cofactor.

For continuous data first isolate the chosen labels on the compact three-contact locus with $H\ge0$. The lifts are locally continuous through fourth contact by paths in disk charts, and no two vertices coincide. Thus the selections are relatively open and closed and only finitely many occur. On an isolating neighborhood perturb the four functions slightly to be transverse, including on the end faces. No contributing ends can escape, and there is no simultaneous zero at the cut. Degree stability gives the assertion for the original functions.

## 3. Reading off the missing vertex

Group the four projections by rows $(i,\chi_i)$. In each row complete the omitted pair by
$$
     \widehat\alpha_j=-\sum_{k\ne j}\alpha_k,\qquad
     \widehat\beta_j=\beta_{j+2}-\alpha_{j+1}-\alpha_{j+2}.
$$
Keep the other entries as measured. Add the corrected degrees at identical completed tuples within a row. By (3) a full type contributes with only the following changes to its entries.
$$
           \widehat\alpha_j=\alpha_j+d_\chi,\qquad
           \widehat\beta_j=\beta_j+\chi_j.                         \tag{4}
$$
Thus within a given column the map to any of its rows is injective.

Use just the first six rows in order $(0,0),(0,1),(1,0),(1,1),(2,0),(2,1)$. Give full types score $4(\beta_0+\beta_3)-p_\chi$ and row tuples score $4(\widehat\beta_0+\widehat\beta_3)-q_{\rm row}$. Use
$$
                p=(3,0,2,0,2,1),\qquad q=(4,5,4,6,3,2).
$$
The entries below are $p_\chi+4\chi_j[j\in\{0,3\}]$ for columns contributing to the row. A dash means no contribution.
$$
\begin{array}{c|rrrrrr}
 &0000&0011&0110&1001&1100&1111\\ \hline
 (0,0)&3&\mathbf4&2&-&-&-\\
 (0,1)&-&-&-&4&2&\mathbf5\\
 (1,0)&3&0&-&\mathbf4&-&-\\
 (1,1)&-&-&2&-&\mathbf6&5\\
 (2,0)&\mathbf3&-&-&0&2&-\\
 (2,1)&-&0&\mathbf2&-&-&1
\end{array}
$$
Each row has a unique maximum $q_{\rm row}$, and each column wins exactly once. Hence no projection increases the score. Each full type has one projection preserving it.

Take any remaining nonzero row tuple of greatest score. It has to come from the winning column of its row. Indeed the greatest score of a nonzero full type must be visible, since its preserving contribution cannot cancel against another type by uniqueness and injectivity. Every other contribution from that score drops strictly. Undo (4) using the winning column, record the degree, and subtract its contributions from all four projections. Repeat until empty. Finiteness follows from the actual finite table of full types. The two unused rows give additional checks. This proves the signed reconstruction.

One can also bound the loop for inconsistent inputs. With multiplier $-4$ in place of $4$, take $p'=(1,2,0,2,0,3)$ and $q'=(1,0,2,0,2,3)$. The same row check works with winning columns numbered $0,4,1,2,3,5$ starting at zero. If $w$ is the least initial $4(\widehat\beta_0+\widehat\beta_3)$ among the first six rows, the reverse score is at most $-w$ on the full support. Thus the original full scores are at least $w-6$.

## 4. Which geometric parities are still missing?

Group the full types under geometric rotation. A shift by one negates (2). If a type orbit has size four or two, choose a representative and divide its signed degree by the stabilizer size, respectively one or two. Reduction modulo two gives the geometric orbit count. Indeed all stabilizing rotations are even shifts. For a nonisolated locus, perturb the four-distance section on the free cyclic quotient, lifting the perturbation to all four sheets as in [L142 §4](levelgap.md). Isolate the finitely many patterns before perturbing. Each geometric zero then contributes the indicated number of equal signs to the representative.

The signed count of a type fixed by all four shifts is automatically zero. Such a type must have constant $\chi,\alpha,\beta$. The relation $\sum\alpha_i=-d_\chi$ excludes $\chi=1111$ and forces
$$
             T_k:\quad\chi=0000,\quad\alpha_i=0,\quad\beta_i=k
                          \quad(k\in\mathbb Z).                   \tag{5}
$$
The next measurement recovers every missing parity separately.

## 5. The exterior measurement

Assume $\ell<\sqrt2\,\operatorname{dist}(o,\Gamma)$ and take $D$ strictly exterior at the cut. Use (1) with the same signs, but measure exterior defects $\alpha_i^*,\beta_i^*$ using [L146 §1](lengthbins.md) and [L148 §1](exactleg.md). Thus the lifted argument at pole $Z_i$ is that of $(Z-Z_i)/(Z-o)$ on the closed exterior in the sphere with that pole removed. Add back the principal change about $o$ before subtracting the principal angle at the pole. The order bit for this table is **$1-\chi_i$**.

Use the smooth approximation of L146 §3, which preserves the two slice tables, the larger signed counts and the larger quotient parities by isolation. On that curve run the length argument from a sufficiently tiny positive scale up to $\ell$. The lower end is empty by regularity. The upper face sign is reversed from §2, as is the sign for the change of $[H<0]$ in place of $[H>0]$. Thus the row correction is again $(-1)^i$. This time the projected counts are those of **smaller** squares with exterior labels on the smooth approximation.

To verify the complemented bit, take the times and offsets of L148 §1 at a smaller square. The clearance condition places all four directions about $o$ in a common open semicircle. With $k_i$ the integer offsets in turns of the continuous traversal arguments from these representatives, the boundary paths avoiding the poles give
$$
 \begin{aligned}
    \alpha_i^*&=\alpha_i+x_i+x_{i-1}-1+k_{i+1}-k_{i-1},\\
    \beta_i^*&=\beta_i+x_i-z_i+k_{i+1}-k_{i+2}.
 \end{aligned}
$$
Substitution in (3) gives
$$
 \beta_i^*+\alpha_{i+1}^*+\alpha_{i+2}^*-\beta_{i+2}^*
                  =-(1-\chi_i),\qquad
 \sum\beta_i^*=\sum\beta_i+m-2.                                   \tag{6}
$$
The first equality also holds at a cut triangle for its three boundary poles. In the difference $\alpha_{i+2}^*-\beta_{i+2}^*$ the omitted target cancels, since the principal angles at that pole split within a right angle and the corrections at $o$ add within the common semicircle. Indeed the convex square misses $o$ by the circumradius bound even with one exterior vertex. The calculation thus involves only the three boundary times.

Complementation permutes the six columns. Equations (3) and (4) now apply with the complemented bits and starred integers. By §3 the second measurement reconstructs the entire signed smaller table with those labels. The reconstruction is independent of the sufficiently close smooth approximation. It makes no assertion about summing infinitely many small squares on $\Gamma$.

## 6. Recovering the symmetric types

Fix $k$. On the smooth approximation consider the smaller squares with
$$
                         m=1,\qquad\sum\beta_i^*=4k-1 .
$$
The order column here is $1111$ in the complemented table. Every such exterior orbit has size four because even a half-turn symmetry would make the sum even. Hence we know its parity from one signed representative. Sum these parities to get $E_k$. By (6) it is the smaller geometric parity for the ordinary class $m=1,\sum\beta_i=4k$.

On the entire smooth approximation the latter class has parity $[k=0]$. This is the ellipse calibration of L142 §4, which gives odd count only for the positive cyclic all-good type. Let $L_k$ sum the already recovered larger parities of size-four and size-two ordinary orbits in that class. The only remaining type in the class is (5). Thus
$$
          \boxed{\ \#_{\rm larger}(T_k)\equiv[k=0]+E_k+L_k\pmod2.\ } \tag{7}
$$
All sums are finite. Only $k=0$ and values seen in the two reconstructed tables can have odd parity. Equation (7) explains what the outside measurement supplies when the inside contributions cancel.

For example, under global square exclusion the interior signed table must vanish at every length by §2, while $E_0$ must be odd at every sufficiently small length by (7). These requirements are compatible in this argument. An independent exclusion of their coexistence would still be needed.

## 7. An exact check

The [checker](../TYPETABLE.md) uses a positive six-vertex polygon and $o=(350,450)$. At $\ell=60$ there are ten interior and fourteen exterior contacts. The larger signed table has four nonzero labeled entries. A representative with order $0011$ has
$$
           \alpha=\beta=(0,0,0,-1),\qquad \deg=1 .
$$
The other entries are its rotations with alternating signs. There is one odd geometric orbit of this order type. Equation (7) also gives odd parity for $T_0$. Independent enumeration finds twelve larger squares and one smaller square, and agrees on the signed counts and both odd orbits.

```
python3 typetable.py examples/typetable.json --compare --details
python3 typetable.py examples/typetable.json --length 90 --compare
python3 -m unittest -v test_typetable
```
