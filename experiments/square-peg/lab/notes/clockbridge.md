# A130 · Holding the first corner fixed

Status: Proof draft

Suppose a Jordan curve $\Gamma$ has no square. Fix a conformal span $0<h\le1/2$. Choose an exterior clock and an interior clock as in [L152](chordrise.md). There are two triples of offsets
$$
              (a_-,b_-,h),\quad(a_+,b_+,h),\qquad 0<a_\pm<b_\pm<h.
$$
For each **same physical starting point** $A\in\Gamma$, mark $B,C,D$ at those forward times, using the exterior clock for the minus triple and the interior clock for the plus triple. Join the two readings continuously, keeping $A$ fixed and keeping $A,B,C,D$ distinct and in positive chronological order. Use the same continuous rule for all $A$. Such a change always exists by linearly interpolating the three forward times measured in one reference clock.

Write
$$
 \begin{gathered}
 U=B-A,\quad V=C-B,\quad W=D-C,\quad X=D-A,\\
 x=U/X,\qquad y=-W/X,\qquad
 P=x-y,\qquad H=(UW-VX)/X^2=P-1-xy.
 \end{gathered}
$$
The positive geometric square is $(x,y)=(-i,-i)$. The two tests have simple meanings.

* $P=0$ gives a parallelogram, allowing a collinear one.
* $H=0$ gives a harmonic quadruple. The cross ratio $(A-B)(C-D)/((A-D)(C-B))$ is $-1$, so the points lie on one circle or line.

Together they give a square of one of the two orientations, since $x=y$ and $x^2=-1$. Thus the ratio $[P:H]$ is defined throughout the change of clocks.

**Claim.** For **every** such change the ratio covers the whole complex projective line. For every nonzero complex row $(r,s)$, the equation $rP+sH=0$ occurs. If neither end loop hits it, the signed degree in the order (change parameter, positive starting time) is **at least two**.

One can also use the same exterior offsets in the interior clock, with the lower bound reduced to one. The interior origin may be chosen freely. No angular comparison between the two clocks is assumed.

## 1. The signed comparison

For the two triples use the level squares in L152 §1. Their existence uses the odd type of [L142 §3–4](levelgap.md). Each clock separately extends its normalized chords to the disk in the variable $\xi$ of L152 §2. At zero the normalized positions are those of four unit-circle points at the given offsets. No two coincide anywhere in the closed parameter disk after removal of the common scale, so $x,y$ are holomorphic on the open disk and continuous on its closure. Each disk contains an interior parameter giving the positive square.

More generally let $F(x,y)$ be **any complex polynomial** vanishing at $(-i,-i)$. A zero at an end already suffices. Otherwise let $n_-,n_+$ be the numbers of its disk zeros, with multiplicity. For the chosen profiles both are positive. For increasing physical starting point the exterior parameter runs clockwise and the interior parameter counterclockwise. Hence the two boundary windings are $-n_-$ and $n_+$, even when one boundary is reparametrized to match $A$ on the other.

The cylinder degree is the final winding minus the initial one, namely
$$
                          n_++n_-\ \ge\ 2 .                      \tag{1}
$$
This follows directly by the boundary formula for degree and requires no regularity of the change. The argument with only one selected profile gives the bound one. Taking $F=rP+sH$ proves the claim, including surjectivity when there are endpoint hits. In the language of rational convexity, the square point belongs to the rational hull of the compact surface of normalized shapes, since every polynomial vanishing there has a zero on the surface. The point itself is missing under square exclusion.

One can keep the offsets fixed while changing only the clock in the one-profile version. For each intermediate positive traversal, start at its unique time for $A$ and advance by the fixed offsets. Continuity of the inverse time follows by compactness and injectivity.

## 2. Tests that use the position of the first corner

There is extra freedom in (1). Write $P_0,H_0$ for the values at the center of the **exterior** parameter disk and put
$$
                      J=P_0H-H_0P.
$$
Here $P_0\ne0$. On the source circle the first and last chord angles differ by $\pi(b_-+h-a_-)\in(0,\pi)$. Thus $[P:J]$ is also a coordinate on the same sphere of ratios.

For **every complex polynomial $q$ of degree at most two**, the surface contains a hit of
$$
                          P=q(A)J .                              \tag{2}
$$
Again (1) holds when there are no end hits. At any hit $J\ne0$ under square exclusion. Thus even a target that moves quadratically with the actual position of the first corner cannot be missed.

Indeed the exterior parameter gives $A=f_{\rm out}(1/\xi)$ with a simple pole at zero. In the normalized chords of L152 the constant Laurent term cancels and there is no linear term. Consequently $J=O(\xi^2)$ and $q(A)J$ extends holomorphically there. Inside, $A=f_{\rm in}(\xi)$ has no pole. Each selected level square still kills both sides of (2), so the winding argument applies. This cancellation is why the physical position can enter with degree two.

## 3. Area and one synchronization that must separate

For smooth data with no square on the cylinder, integrate the sphere area of $[P:H]$, counting signs and normalizing the whole sphere to area one. The answer is
$$
                     N_++N_-+\mathcal A_++\mathcal A_- .          \tag{3}
$$
Here $N_\pm$ count the common disk zeros of $(P,H)$ with minimum multiplicity. The quantities $\mathcal A_\pm$ are the nonnegative disk areas of the corresponding projective maps after dividing out common zeros, computed as in L152 (4). Thus (3) is at least two for the two selected profiles.

To verify this, take the unit lift $g=(P,H)/\|(P,H)\|$. The normalized area form pulls back to the exterior derivative of $\operatorname{Im}\sum\bar g_j\,dg_j/(2\pi)$, by differentiating in either affine chart. Stokes gives the interior mean turn minus the exterior mean turn. Disk factorization as in L152 gives the two turns $N_++\mathcal A_+$ and $-N_--\mathcal A_-$. Here the ratios already remove the physical rotation, so the extra one of L152 does not appear.

For rough clocks, define this signed integral by approximation with the two canonical boundary parametrizations. Reparametrize the cylinder slices to obtain these parametrizations at the ends by interpolating increasing time lifts. Smooth the end loops radially in their own disks. Their normalized pairs converge uniformly and in the half-derivative norm, since normalized chords have finite Dirichlet integral, their denominators stay away from zero, and the boundary pair never vanishes. The difference estimate in L152 §4 applies to these smooth operations. Extend to smooth approximations of the pair on the cylinder with exactly these ends by interpolating on thin collars. Uniform closeness keeps the pair nonzero. Stokes and continuity of the boundary mean turns give (3) as the limit. This definition makes no claim of invariance of a rough mean turn under an arbitrary change of time.

**A different comparison.** Start at any one exterior marked quadruple of the selected profile. Choose the interior offsets and starting time to mark exactly those four points, which is possible by chronological order. Now advance both clocks by the same number $t$ of turns. This synchronization fixes all four points at the start only. Write $Z_\pm(t)=(P_\pm(t),H_\pm(t))$ for the two pairs. For some $0<t<1$,
$$
      \sum_j Z_{+,j}(t)\overline{Z_{-,j}(t)}<0
                  \quad\text{as a real number}.                  \tag{4}
$$
In particular $\|Z_+-Z_-\|^2>\|Z_+\|^2+\|Z_-\|^2$ there.

Indeed the left side is the boundary value of a holomorphic scalar in $e^{2\pi it}$, since conjugation reverses the exterior clock. It is positive at zero time and has a disk zero from the selected exterior square. Its image meets every open ray on the boundary by L152 §2. Moreover, with $\mu$ the Poisson probability measure of that disk zero, every entry of the matrix $Z_+ Z_-^*$ has integral zero against $\mu$. Consequently
$$
           \int\|Z_+-Z_-\|^2\,d\mu
           =\int(\|Z_+\|^2+\|Z_-\|^2)\,d\mu .
$$
These last formulas require simultaneous angular advances. The anchored cylinder of §1 need not synchronize the two angular speeds.

## 4. A check on one curve

Take the Cassini oval $|z^2-c|=1$ with $c=24/25$. The two normalized maps are
$$
 f_-(w)=w\sqrt{1+c/w^2},\qquad
 f_+(w)=w\sqrt{1-c^2}/\sqrt{1-cw^2}.
$$
Take the roots with value one when the variable terms vanish. For the interior map,
$f_+(w)^2-c=(w^2-c)/(1-cw^2)$. Squaring determines the preimage up to sign, and oddness with no other zero gives injectivity. The exterior verification is L152 §5.

In **both** clocks take the same four unit vectors, the principal square roots of
$$
           (-3-i,\ 1-3i,\ 1+3i,\ -3+i)/\sqrt{10}.
$$
The exterior profile gives the square exhibited in L152. For the two complete boundary loops the [checker](../CLOCKBRIDGE.md) gives exact windings and their difference.
$$
 \begin{array}{c|rr|r}
     &\text{exterior}&\text{interior}&\text{degree}\\ \hline
 P   &-2&2&4\\
 H   &-2&2&4\\
 P+H &-6&2&8\\
 P-H &-2&0&2
 \end{array}
$$
The oval itself has squares. Only the scalar endpoint exclusions are needed to compute these degrees. In particular, the degree of $P-H$ comes entirely from the exterior clock. The two-profile hypothesis of (1) is unnecessary for this numerical check.

```
python3 clockbridge.py examples/clockbridge.json
python3 -m unittest -v test_clockbridge
```

**What is missing.** The parallelogram and harmonic tests can vanish at different positions of $A$ and at different stages of the change. Even a compact set meeting every polynomial zero set through a point need not contain the point. For example the unit sphere in $\mathbb C^2$ has this property at zero, since a complex polynomial zero set through zero cannot have a compact positive-dimensional component in $\mathbb C^2$. A proof using the special geometry of the ordered marks on a single Jordan curve is still needed.
