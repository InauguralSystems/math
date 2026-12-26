# A131 · Joining the inside and outside contacts

Status: Proof draft

Let $o$ be an interior point of a Jordan curve $\Gamma$, at distance $b$ from it. Use signed distance $\delta$, positive inside. Consider a square with vertices $P,S,Q,R$ in counterclockwise geometric order, satisfying
$$
             P,Q\in\Gamma,\qquad \delta(S)\ge0,\qquad\delta(R)\le0 .
$$
Call this the mixed set. The right corner of the directed diagonal $PQ$ is inside and the left one outside, with boundary contacts allowed.

* At a cut $0<\ell<\sqrt2 b$ without a square of side $\ell$, let $G$ be the parity of the larger geometric squares as in [L150](quartercut.md). If $G=0$, there is a compact connected part of the mixed set at that side length joining the two different third contacts. It realizes **every** ratio $\delta(S)/(\delta(S)-\delta(R))$ between zero and one.
* Under global square exclusion, **two disjoint families** can be required, distinguished by the parity of a fixed integer $M$ from §2. They occur throughout the length range. At every sufficiently short prescribed forward time gap from $P$ to $Q$ there are actual parameter intervals with the two parities and **opposite crossing directions**.
* On each parity class one can also test the two lifted angles at $R$. The resulting two-by-two table in §4 reads the two counts of [L104](route.md). The two row sums alone leave their comparison open.

## 1. Reading a circuit from diagonals only

Use the side circuits of [L151](sideloops.md). At a switch $ABC$ on the boundary, $D$ is the strict corner. Passing from active side $AB$ to $BC$ has sign $\sigma=1$ and passing the other way has sign $-1$. Write $W$ for the winding of the square center around $o$ and $H$ for the winding of the active heading, with a quarter-turn during each switch. The forward arc $UV$ closed by the segment $VU$ has winding $k_{UV}$ about $o$. Put
$$
  \kappa_{UV}=\begin{cases}
      k_{UV}&\text{interior},\\ 1-k_{UV}&\text{exterior}.
   \end{cases}
$$

For each oriented circuit individually, including the regularized ones in L151,
$$
              \boxed{2(H-W)=\sum_{ABC}\sigma\kappa_{AC}.}             \tag{1}
$$
No argument lifts are required to evaluate the right side. In particular $H-W$ is odd precisely when the signed sum on the right is $2$ modulo $4$. The only square exclusion needed for (1) is at the cut itself.

**An integer on the active states.**

Use interior defects $e$ on the interior side and exterior defects $e^*$ on the exterior side, denoting either by $e$. These are the changes in lifted angle minus principal angle in whole turns, with the correction at $o$ in the exterior case ([L149 §5](typetable.md)). On active $AB$ put
$$
   (p,u)=(e_A(B,D),e_A(B,C)),\quad
   (q,v)=(e_B(C,A),e_B(C,D)),\qquad
   E=\kappa_{AB}+q+u-v .
$$
All labels are constant along portions between switches. They extend to regularizations by compact separation as in L151 §4. All the needed label equations at nearby switches hold exactly, by taking limits if they were to fail. Here and below the exterior formulas use the fact that on the exterior side the four vertices have distance at least $b$ from $o$. Their convex hull misses $o$, since the square circumradius is $\ell/\sqrt2<b$ (average squared distance to $o$ over any convex combination giving $o$). Their directions at $o$ are in one open semicircle.

At a switch $ABC$ let $r=e_C(D,B)$ and $w=e_C(D,A)$. The labels on $BC$ are $(q,v,r,w)$. In the interior case
$$
          u+q+r-w=-\chi,
$$
and in the exterior case the right side becomes $-(1-\chi)$, by L149 (3),(6). Indeed $r-w=e_C(A,B)$, and $\chi$ is the bit for reverse chronological order of $ABC$. Since $k_{AB}+k_{BC}-k_{AC}=\chi$, this gives the local identity
$$
                          E_{AB}+E_{BC}=\kappa_{AC}.                 \tag{2}
$$

To relate this to $H-W$, write $a_B$ for the interior angle defect of L151, on either side. On the interior side $q=a_B$. On the exterior side
$$
                   q=a_B-k_{CA}+\chi=a_B+k_{AB}+k_{BC}-1.
$$
Indeed compute both lifts along the boundary from $C$ to $A$ avoiding $B$. Relative to the forward arc this removes one lap exactly in reverse order. The change at $o$ less the principal change is $k_{CA}-\chi$ turns, which the exterior lift subtracts. Thus L151 (2), using its first version inside and its second outside, reads
$$
                   H-W=\sum_{ABC}\sigma(q+\kappa_{AB}).
$$
In this formula $AB$ is the incoming portion at a positive switch, the outgoing portion at a negative one. A portion between equal signs is counted once with that sign. A portion between opposite signs is counted twice with cancelling signs or skipped altogether. Also $v$ on $AB$ is exactly $u$ on $BC$ at every switch. Hence $\sum\sigma v_{AB}=\sum\sigma u_{BC}=\sum\sigma u_{AB}$, since the last two sums differ by the total jump of $u$ around the circuit. We may therefore insert $u-v$ and apply the pairing to get
$$
              H-W=\sum_{\rm equal\ signs}\sigma E.                   \tag{3}
$$
Now sum (2) with the switch signs. Each portion contributes the sum of its end signs times its $E$, proving (1). If there are no switches the identities follow directly from L151.

## 2. One weight on both sides

The ends $R\in\Gamma$ and $S\in\Gamma$ are disjoint. The former is an interior switch $(A,B,C,D)=(Q,R,P,S)$, the latter an exterior switch $(A,B,C,D)=(P,S,Q,R)$. These correspondences are bijective for switches recorded in their geometric order. The other ordering of the diagonal exchanges the remaining corners and fails the mixed inequalities.

On the entire mixed set put $p_0=k_{PQ}$ and
$$
        M=1+e_R(S,Q)+e_Q^*(R,P)
         =1+e_S^*(R,P)+e_P(S,Q).                                  \tag{4}
$$
Here unstarred $e$ denotes the interior lift and starred $e^*$ the exterior one. The interior lift works also for a pole strictly exterior, and the exterior lift for a pole strictly interior. Indeed in the former case an ordinary argument lifts on the whole interior disk. In the latter case the argument of $(z-S)/(z-o)$ lifts on the whole closed exterior disk in the sphere. The only correction at $o$ in (4) uses $R,P$, both with distance at least $b$ from $o$. No direction toward the possibly much closer $S$ is needed. All the labels in (4) are locally constant, including on the end faces, by disk charts and compactness of the paths away from the poles.

For equality, join $S$ to $Q$ through the interior and $R$ to $P$ through the exterior, keeping the open paths in the open sides. Their images are disjoint. On the product of the path parameters lift the argument of $x-y$, where $x$ travels the first path and $y$ the second. The difference of its $x$-increments at $R$ and $P$ equals the difference of its $y$-increments at $S$ and $Q$. One may choose the second path finite in the plane. Each of the four principal changes is $\pi/4$. In the difference of the two exterior increments the correction at $o$ cancels. This proves (4).

At **either** end, using the side of the corresponding switch, one has
$$
            E_{AB}=M-p_0,\qquad E_{BC}=1-M.                        \tag{5}
$$
To see this, the boundary path $B\to C$ avoiding $A$ gives
$$
           e_A^*(B,C)-e_A(B,C)=-k_{BC}+\chi=k_{AB}-k_{AC}.
$$
Also $q-v$ in the active labels is the chosen side's defect at $B$ for $D\to A$. Thus at the interior end
$$
    E_{AB}=k_{AC}+e_A^*(B,C)+e_B(D,A),
$$
and at the exterior end
$$
    E_{AB}=1-k_{AC}+e_A(B,C)+e_B^*(D,A).
$$
Here $k_{AC}=1-p_0$ at the interior end and $k_{AC}=p_0$ at the exterior end. Substitution proves the first equality of (5), and (2) gives the second.

Also retain $h=e_R(P,S)$ and $j=e_R(S,Q)$ from [L133](splitpole.md), so $j$ is the first defect in (4). At the interior end $h=v$. At the exterior end $h,j$ are the windings at $R$ of the forward arcs $PS,SQ$ closed by their returns.

Give any switch the weight
$$
        F=\binom{E_{AB}+1}{2}+\binom{E_{BC}}{2}\pmod2
$$
using $\binom x2=x(x-1)/2$ for every integer. By (5) this is the restriction of a single locally constant weight on the mixed set. On each side circuit
$$
                        \sum F\equiv H-W\pmod2 .                   \tag{6}
$$
Indeed a portion between opposite signs appears twice in the same role $AB$ or $BC$, contributing zero. Between equal signs it appears once in each role and contributes $E^2\equiv E$, which gives (6) by (3).

Consequently **if $G=0$, a compact connected subset of the mixed set with $F=1$ joins an interior switch to an exterior switch**, with the same $M,p_0$ and the same ordered pair of $E$ values. This holds on the original Jordan curve. It also carries all values of
$$
                 t=\frac{\delta(S)}{\delta(S)-\delta(R)}\in[0,1].
$$
In particular it has a configuration with strictly positive equal clearances on opposite sides.

For regular data the mixed equations are the two opposite zero outputs with two remaining weak signs. The locus is a compact one-manifold with boundary precisely the two stated types of switches. Use the same cyclic regularization as for the side circuits. The regularized mixed labels extend by compact separation, with (5) unchanged at the ends. By (6) and L151 (1) the $F=1$ ends of each type occur an odd number of times. Intervals returning to the same type use two of them. Hence an odd number of intervals join opposite types. A Hausdorff limit of such intervals is the required continuum, since each face and every retained label persist. All switches with $F=1$ have at least one incident state of nonzero $E$.

At sufficiently small cuts $p_0\in\{0,1\}$. For $p_0=1$ the two readings in (5) are negatives, so $F=0$. For $p_0=0$, $F=M\pmod2$. Thus a forced mixed interval has $p_0=0$ and **odd $M$**, with $E_{AB}$ odd and $E_{BC}$ even at both ends. In particular the observer sees the forward $PQ$ arc closed by the return with winding zero. This is the short forward arc for sufficiently small cuts. Along its diagonal $P\to Q$ the corner on the right is inside, the one on the left outside, allowing the two endpoint contacts.


## 3. Two opposite passages at each short forward gap

Assume henceforth that $\Gamma$ has **no inscribed square at any length**. Choose a positive period-one traversal $\gamma$. In the ordered diagonal cylinder set
$$
              P=\gamma(u),\qquad Q=\gamma(u+g),\qquad 0<g<1.
$$
The prescribed vertices determine $S,R$. For every sufficiently small fixed $g$ follow $u$ once around. At contacts with $S$ on the boundary and $R$ strictly outside use the signed entry of $S$. Keep separately every class of the four integers in (4) and the extra integer $h$. Write $Y_L$ for the signed entry count of a class $L$. Use the local one-dimensional degree of $\delta(S)$ near this compact contact class. The mixed labels are defined on the closed mixed set and remain locally constant up to both faces.

For sufficiently small $g$ the side length is uniformly below $\sqrt2 b$ and $p_0=0$ throughout. This follows from uniform continuity, since the short forward arc and its closing segment lie in a small disk missing $o$. All counts $Y_L$ are independent of the choice of such a gap by compact homotopy between any two of them. A fourth contact would be a square. Thus the finite list of classes with nonzero counts can be read at any one small gap.

**Transfer from the length cut.** The parity of $Y_L$ equals the parity of exterior switches with those labels and $p_0=0$ at every sufficiently small length. To see this, fix a small gap $g_0$ and restrict the diagonal cylinder to $0<g\le g_0$ with $|Q-P|/\sqrt2\ge\ell$. For small enough $\ell$ the gap face is complete by injectivity. At the length face, $p_0=0$ selects exactly gaps below $g_0$, since uniformly short chords have gaps near zero or one. The latter case has $p_0=1$ by use of the short complementary arc. Impose $\delta(S)=0$, $\delta(R)<0$ and class $L$.

The two boundary degrees agree modulo two. As in [L151 §5](sideloops.md), one can isolate the selected compact locus and regularize $\delta(S)$ and the length function jointly, then count ends. No fourth contact or collision occurs in this band. For the length face, use physical coordinates $(P,Q)$ with four equations given by the two endpoint distances, $\delta(S)$ and the side length minus $\ell$. In Jordan collars the first two distances can be homotoped to signed collar coordinates and eliminated. Eliminating the length instead in polar coordinates gives exactly the exterior switch count, with no sign issue modulo two.

Let $Y_0,Y_1$ sum the $Y_L$ according to even or odd $M$. By (6) and the small-cut weight, $Y_1$ is odd. But
$$
                         Y_0+Y_1=0\quad\text{over the integers}.    \tag{7}
$$
Indeed the total signed degree of $\max(\delta(S),\delta(R))$ on the circle is zero. At its zeros the two kinds of entry have equal total counts by transposing the ordered chord and moving the transposed loop back through the chord cylinder. This uses global square exclusion and does not keep the labels during this last homotopy. It is the total-count argument of L133. So the two row sums are nonzero and opposite.

**Intervals without regularization.** In each row choose a class with count of the same strict sign as the row. Positive $Y_L$ forces a closed interval of $u$ from $S\in\Gamma$ to $R\in\Gamma$ in this class, with strict mixed signs throughout its interior. Negative $Y_L$ forces the reverse. Thus the chosen intervals are disjoint and travel in opposite directions.

To see this even for arbitrary contacts, put $f=\min(\delta(S),-\delta(R))$. If $f\ge0$ everywhere all local entry counts are zero, since near the $S$ face $f=\delta(S)$ and a nonnegative scalar has zero isolated degree. Cut the circle where $f<0$. The zeros split into finitely many compact classes according to the face and the labels. Cover them by finitely many disjoint intervals with nonzero endpoints, each meeting only a single class on one face. Such intervals exist by compact separation, merging overlapping neighborhoods. Across a group on the $S$ face the contribution is the change of $[f>0]$. On a gap between groups this indicator is constant.

On a positive gap the last and first zeros on either side are joined by a strictly mixed open interval. Their labels agree by continuity. A gap joining two $S$ groups cancels from their total and one joining two $R$ groups contributes nothing. The remaining positive gaps give exactly the asserted signed passages.

## 4. Which intervals contribute to the diagonal count?

Use $S_{104},D_{104}$ for the two counts in L104, to avoid confusing them with individual corners. Form the table $T_{uv}$ modulo two by summing $Y_L$ in row $u=M\bmod2$ and column $v=[(h,j)\ne(0,0)]$. Both row sums are one by §3. Then
$$
                D_{104}=T_{01}+T_{11},\qquad
                S_{104}=1+D_{104}\pmod2.                         \tag{8}
$$
Indeed L133 follows the two defects $h,j$ from the exterior hit to the interior hit of the transposed diagonal. There they are the two successive increments at the tested right-angle pole less the principal angles, in whole turns. The pole is bad precisely in column one. The loop at fixed gap transports to the support loop by square exclusion. The second equality is L104, or the independent odd sum of L151 §5.

Thus the odd entries of the two rows are in different columns when $D_{104}=1$, and in the same column when $S_{104}=1$. The common diagonal intervals relate the two readings on opposite sides, but do not establish $S_{104}=D_{104}$.

## 5. Holding labels fixed as length varies

In each row take a class $L$ with odd $Y_L$. These choices need not coincide with those used to prescribe crossing direction in §3. Require $p_0=0$ as well. At a small cut the exterior-end count in each chosen class is odd by the transfer. This remains true at every length in $(0,\sqrt2 b)$ by the homotopy of the three boundary equations on a compact length band. There is no square face, and all labels persist there. The interval argument in §2 therefore gives two disjoint connected sets joining the different contacts at each length, one with even and one with odd $M$.

There is a two-parameter version. For any compact band $[a,d]\subset(0,\sqrt2 b)$ of positive length, one compact connected subset of the mixed locus in each chosen class projects onto the entire rectangle
$$
                     [a,d]\times[0,1]\quad\text{by }(\ell,t).
$$
Within this set, for each fixed length, there is a connected subset joining the two end types. Here is a justification with regularizations. Use transverse perturbations on the length band including its end faces. The mixed locus in each chosen class is a compact surface with corners whose boundary maps into the rectangle boundary, using the perturbed outputs in $t$. Over the corner $(a,0)$ there are an odd number of points by the class count. Near every one of these points the projection is a local diffeomorphism of quadrants. Indeed transversality of the three zero outputs on the initial slice makes length and the output at $S$ local coordinates on the two-zero surface, and the remaining output is strictly negative there. Thus some connected component has odd relative mod-two degree, computed at an interior regular value sufficiently close to this corner. Its projection is onto. At any interior length regular for the length projection on this component and all its boundary strata, the slice is a compact one-manifold, and the projection of this slice to $t$ has odd mod-two degree by counting a common regular value. Hence it contains an interval joining the two end types. Approximation by such lengths and Hausdorff limits yield the same connected-subset assertion at every length. Finally take a Hausdorff limit of the selected surface components as the perturbations tend to zero. It is compact and connected, retains all labels, and for each fixed length one can take a further Hausdorff limit of its selected slice intervals. The ratio stays well-defined since simultaneous vanishing of all four outputs is excluded on the compact band.

## 6. Check on a polygon

The [checker](../MIXEDPATH.md) follows the side circuits and independently follows diagonals, splitting at edge changes and third contacts. On the six-vertex example of L151, both sides have one circuit at each of the following cuts.
$$
 \begin{array}{c|rr|r|r|r}
 \ell & 2(H-W)_{\rm in} & 2(H-W)_{\rm out} &
      \text{intervals}&\text{weighted joins}&\text{larger squares}\\ \hline
 10&0&0&12&0&13\\
 60&-2&2&12&1&12\\
 70&0&0&10&0&11
 \end{array}
$$
The diagonal sum (1) independently reproduces both signed differences after doubling. Each weighted join uses $F=1$ and connects opposite kinds of end. At length $60$ the only such interval joins switches 7 and 19. At both ends $p_0=0$, $M=1$, all four defects of (4) vanish and $(h,j)=(-1,0)$. Thus the additional pole test sees a defect even though the four integers used in (4) are zero.

The polygon has squares, so only the cut results of Sections 1–2 and the local labeling rules are tested here. The global interpretation of the table requires square exclusion.

```
python3 mixedpath.py examples/mixedpath.json --compare --details
python3 -m unittest -v test_mixedpath test_sideloops
```
