# A125 · Prescribing the base and the longer leg

Status: Proof draft

Let $p$ be a positive period-one traversal of a Jordan curve $\Gamma$. For three points $X,Y,Z$ in order on a short clock interval, put
$$
                  b=|XZ|,\qquad M=\max(|XY|,|YZ|).
$$
Suppose there is no inscribed square in any order. Then **for every sufficiently small $s>0$** there is a number $d_s$ with $0<d_s<s$ such that **every pair**
$$
                   s-d_s\le b<M\le\sqrt2 s                         \tag{1}
$$
occurs. The widths of the clock intervals tend uniformly to zero with $s$. One can take $d_s$ bounded below by a positive constant on each compact subinterval of the permitted range.

In particular one can prescribe the longer leg $M=\sqrt2 s$ exactly and take **any** base in $[s-d_s,s)$. The middle angle is then strictly below $45^\circ$. The sine rule gives this since an obtuse middle angle would make the base longest, and in the collinear case the middle angle is zero. This removes the multiplicative bands in [L147](sharparc.md). The proof uses a different exterior angle.

## 1. A single diagonal test at a length cut

Fix $o$ inside $\Gamma$ with clearance $h$. Assume for now just that $0<s<\sqrt2 h$ and there is no inscribed square of side exactly $s$. Use counterclockwise squares with vertices
$$
 (Z_0,Z_1,Z_2,Z_3)=(A,B,C,D)=(A,A+z,A+(1+i)z,A+iz),
 \qquad z=s e^{i\theta}.
$$
Require $A,B,C$ on $\Gamma$ and $D$ strictly outside. Take the degree of $(-\delta(A),\delta(B),\delta(C))$ in $(\Re A,\Im A,\theta)$ with signed distance positive inside, as in [L146](lengthbins.md). At $i=0,1,2$ let $T_i=e_i^*(i+1,i+2)$, with indices modulo four. In detail, on the closed exterior in the sphere minus $Z_i$, lift the argument of $(Z-Z_i)/(Z-o)$ to $\Lambda_i$. Set
$$
  2\pi T_i=\Lambda_i(Z_{i+2})-\Lambda_i(Z_{i+1})
       +\operatorname{Arg}\frac{Z_{i+2}-o}{Z_{i+1}-o}-\pi/4 .
$$
The principal correction is unambiguous by the clearance bound. These integers are locally constant even at a fourth boundary contact by [L145 §4](mixedpair.md).

Let $N_i(j)$ be the degree restricted to $T_i=j$, and $N$ the sum of $N_2(j)$ for odd $j$. Only finitely many occur. At a **larger** inscribed square let $B_i=e_i(i+1,i+2)$ be the analogous defect computed on the closed interior using the argument of $Z-Z_i$ alone, with no correction. Let $m$ be the sum in laps of the four positive clock gaps in geometric order. Write $G$ for the mod-two count of geometric larger squares with $\sum_i B_i+m$ odd, using the free cyclic quotient. Then
$$
             N_0(j)=-N_1(j)=N_2(j),\qquad G\equiv1+N\pmod2 .       \tag{2}
$$
Thus if there is no square of side at least $s$, some contact has $T_2=e_C^*(D,A)$ odd.

**Proof of (2).** Use the smooth approximation and length cut of L146 §3. At the upper end the triangle locus is compact and disjoint from fourth contact, so each selected degree is stable. The same applies to the larger squares. On the smooth regular approximation infinitesimal perpendicular chords at one vertex are impossible. Each selected degree is therefore minus the signed labeled square count below the cut with the given test. The cut argument needs each label only at three contacts with the fourth point in the closed exterior. At a square all four labels are defined. One geometric shift permutes them and reverses the four-equation degree, proving the first assertion.

For a smaller square write $t_i$ for its times in one lap, $x_i=[t_i>t_{i+1}]$ and $z_i=[t_i>t_{i+2}]$. The square misses $o$ since every point of the square is within one circumradius of a vertex. Take the four directions about $o$ in a common open semicircle and write $k_i$ for the integer offsets of the continuous argument along the traversal from these representatives, in turns. On the boundary path avoiding pole $i$, the same calculation as L146 §4 gives
$$
 T_i=B_i+x_i-z_i+k_{i+1}-k_{i+2},\qquad
 \sum_i T_i=\sum_i B_i+m-2 .
$$
Indeed the two target times are moved into the lap following $t_i$ by adding $x_i,z_i$, respectively. The offsets telescope, $\sum x_i=m$ and $\sum z_i=2$.

Thus the number of labelings selected by the odd test, modulo two, depends only on the cyclic order and interior defects. Over the whole smooth approximation only the positive cyclic type with all interior defects zero has odd orbit count by [L142 §4](levelgap.md). There $m=1$. Subtract the smaller orbits from this total to obtain (2). For nonisolated solutions the argument uses the same perturbation on the quotient lifted to all four sheets as in L146 §5, separating the finitely many label patterns first. This does not require a count of arbitrarily small squares on the original curve.

## 2. An aligned triple on the original curve

Take a contact with $T_2$ odd. Normalize by a positive rigid motion so that $A=(0,0),B=(s,0),C=(s,s),D=(0,s)$. Put $d=\operatorname{dist}(D,\Gamma)>0$ and let $U$ be the first point of $\Gamma$ on the segment from $D$ to $A$. Then
$$
                         U=(0,u),\qquad 0<u\le s-d .              \tag{3}
$$
Indeed if the entire segment lay in the closed exterior, the straight path would give principal changes about both $C$ and $o$, forcing $T_2=0$. Hence it enters the open interior and the first hit is strictly before $A$.

Choose a clock interval containing $A,C,U$ such that directions from $o$ to its whole image and to $D$ lie in one open semicircle. For a uniform choice let $\omega$ be the largest circular clock distance of any two points within $\sqrt2 s$ of each other. Take the interval of radius $\omega$ about the time of $A$. For small enough $s$, $\omega<1/4$, the image lies within distance $h/2$ of $A$ and $s<h/2$, by uniform continuity of $p$ and its inverse. This suffices.

On the exterior segment $DU$ the angle at $C$ changes by the principal amount. The directions to $D,U,A$ from $C$ lie in one eighth turn. The corrections at $o$ also add, so
$$
                      e_C^*(U,A)=T_2\ne0 .
$$
The subarc between $A$ and $U$ in our interval contains a point
$$
                         P=(s+r,s+r),\qquad r\ge0.                \tag{4}
$$
If it contains $C$, take $P=C$. Otherwise use the arc from $U$ to $A$ to compute the change about $C$. It equals $\phi+2\pi T_2$, where $0<\phi\le\pi/4$ is the principal change, since the arc correction about $o$ is principal. Its magnitude is at least $7\pi/4$. The lifted angle must pass through the direction opposite to $A-C$, giving (4).

The resulting triple $A,P,U$ in one order or its reverse has a $45^\circ$ angle at $A$. The perpendicular projection of $P$ onto the base line lies at least $d+r$ beyond $U$. In particular
$$
     |AP|=\sqrt2(s+r),\qquad
     \tan\angle APU=\frac{u}{2(s+r)-u}\le\frac{s-d}{s+d}.
$$

## 3. Choosing both lengths

For any $u\le b<M\le |AP|$, move from $U$ toward $P$ along the subarc until reaching $U'$ with $|AU'|=b$. From $U'$ toward $P$ the continuous function
$$
                        Q\longmapsto\max(|AQ|,|U'Q|)
$$
starts at $b$ and reaches at least $M$. Stop at equality. The three distinct points $A,Q,U'$ in chronological order or its reverse give the desired lengths.

Under global square exclusion take $d_s$ to be the minimum of $d$ over the contacts with $T_2$ odd at $s$. This set is nonempty by (2) and compact since fourth contact is excluded. By (3) we have $0<d_s<s$. The construction proves (1). On a compact subinterval of scales the same compactness gives a common positive lower bound. Thus for a fixed sufficiently small base $b$ one may also take $s$ just above $b$ and obtain **every** ratio $M/b$ sufficiently close to $\sqrt2$ from above, setting $M=\sqrt2 s$.

In particular, if some fixed clock window bound excludes triples with **exactly** $(b,M)=(s_j,\sqrt2 s_j)$ for a sequence $s_j\downarrow0$, there is an inscribed square. The proof provides no uniform lower bound on $d_s/s$ near zero and no general exclusion of these triples. The [checker](../EXACTLEG.md) verifies (2) on polygon examples and constructs the points in both cases of (4).

## 4. The examples on the cover

In each drawing the side is 100, $A=(0,0)$, $C=(100,100)$, and $T_2=-1$. Only the arc joining $A$ to $U$ is drawn. These are local checks, with no exclusion of squares elsewhere.

* **Through the pole.** The first hit is $U=(0,80)$. Use $P=C$, take $U'=(30,86)$ and $Q=C$. This gives $b^2=8296$ and $M^2=20000$.
* **Around the pole.** The first hit is $U=(0,60)$ and $P=(155,155)$. The turn from $D$ to $U$ and then back along the arc to $A$ is $-315^\circ$ about $C$. Take $U'=(25,85)$ and $Q=(40,100)+t(5,55)$, with $t$ the positive root of $3050t^2+11400t-8400=0$. Here $b^2=7850$ and $M^2=20000$.

For a separate check of (2), the six-vertex polygon in the example file has 16 exterior triangles at $s=6/5$. Their signed counts at $j=-1$ are $(-1,1,-1)$, hence $G$ is even. Direct enumeration finds 14 larger squares and confirms the predicted parity of the selected class.

```
python3 exactleg.py examples/exactleg.json --case cut --compare
python3 exactleg.py examples/exactleg.json --case pole
python3 exactleg.py examples/exactleg.json --case sweep
python3 -m unittest -v test_exactleg
```
