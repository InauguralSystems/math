# A128 · Two winding numbers on one circuit

Status: Proof draft

Fix a Jordan curve $\Gamma$, a point $o$ in its interior at distance $b$ from $\Gamma$, and a side length
$$
                        0<\ell<\sqrt2 b .
$$
Assume there is no inscribed square at exactly $\ell$. Let $G$ be the parity of the larger geometric squares as in [L150](quartercut.md). We give a second derivation of the odd sum in [L104](route.md). The input for oddness here is a deformation of a **position** winding to a circle. It uses no odd-winding theorem for the completed corners.

## 1. Following a side

Work with either open side of $\Gamma$, interior or exterior, throughout the construction. A state is a directed segment $UV$ of length $\ell$ with $U,V\in\Gamma$ and the two remaining vertices of the positive square in the **closure** of the chosen side. At a positive square $A,B,C,D$ with three boundary vertices $A,B,C$ and $D$ strictly on that side, join states $AB$ and $BC$ by an interval. Call this a switch. Going from $AB$ to $BC$ is a positive switch, the reverse a negative switch.

Track two circle coordinates.

* Position is the direction from $o$ to the center $c$ of the square. It is constant during a switch.
* Heading is the direction from $U$ to $V$. At a positive switch interpolate from $AB$ to $BC$ through a positive quarter-turn, and reverse this interpolation in the other direction.

For regular data the joined states form finitely many circuits. On each, oriented either way, write $W$ and $H$ for the integer turns of position and heading. On **each side separately**,
$$
                  \boxed{\sum W\equiv1,\qquad \sum H\equiv G\pmod2.}       \tag{1}
$$
For arbitrary Jordan curves the sums are read by a common regularization. Section 3 gives a connected-set conclusion on the original curve itself. Formula (1) makes no claim about how the two totals are distributed among circuits.

## 2. The two calculations

Use variables $(c,\theta)$, where $\theta$ is the direction of the active side. Write $f_0,\ldots,f_3$ for signed distances at the four vertices, positive inside, starting with the active side. Make the four functions transverse to all coordinate strata by one small smooth perturbation respecting the cyclic shift, as in L150 §2. The center can be restricted to a large disk, and all vertex contacts miss a disk about $o$ since $|Z_i-c|=\ell/\sqrt2<b$. Four simultaneous zeros remain excluded.

The state arcs have equations $f_0=f_1=0$ and the two remaining outputs weakly of the chosen sign. Each end with three zeros occurs twice, once with active side $AB$ and once with $BC$. The switch joins exactly those ends. Thus the result is a compact one-manifold. In fact the number of switches on each circuit is even. Orient each two-equation arc by putting the two outputs first. At a switch the two arcs both enter or both leave in these orientations. The two triple determinants have the same sign because the output orders are $ABC$ and $BCA$ and the relabeling preserves domain orientation. Each switch therefore reverses agreement with an orientation of the circuit.

**Position.** Interpolate the signed distance to that of a circle about $o$ of radius greater than $\ell/\sqrt2$. Throughout the deformation all outputs are positive at $c=o$ and negative at a sufficiently remote center. The same statements hold on neighborhoods, even after a small equivariant perturbation transverse on the whole band and its ends. Fourfold zeros in the band are allowed.

The mod-two sum of position windings is invariant. Intersect the two-equation surfaces with a generic position ray out of $o$. The resulting compact curves have boundary on the initial and final faces and on the two third-contact faces. The ray misses the finitely many fourfold zeros. All third-contact ends occur in pairs at the same center, so their total is even. Switch intervals at the end levels are constant in position and miss a generic ray. This proves invariance, also for changes of regularization.

On the circle there are two placements for each directed chord, one with both remaining vertices inside and one with both outside. Indeed if the radius is $r$ the chord midpoint is at distance $\sqrt{r^2-\ell^2/4}>\ell/2$ from $o$. On either branch the square center makes one turn. This proves the first formula of (1).

**Heading.** Count crossings of direction $\theta_1=\theta_0+\pi/2$ for a generic $\theta_0$. On an active side this is precisely the pair term $P_\pm$ of L150, since $BC$ has direction $\theta_1$ when $AB$ has direction $\theta_0$. On a switch the crossing occurs precisely when $AB$ has direction in $(\theta_0,\theta_1)$, the triangle term $T_\pm$. Their sum is $G$ by L150 (1). The regularized functions at this length extend to the length band used there.

## 3. A direction test on the original curve

For a continuous map $\Phi(c,\zeta)$ to the unit circle, with $c\ne o$ and $\zeta$ on the unit circle, assume its degree in $c$ about $o$ is odd. Use $\zeta=e^{4i\theta}$ on an active side. During a switch **keep $\zeta$ fixed** at the value of the geometric square. Thus the field can depend on the square orientation independently of the choice of active side.

If there is no inscribed square of side at least $\ell$, then **on each side one compact connected set of joined states realizes every direction relative to every such field**. More precisely, on that set the heading divided by $\Phi(c,\zeta)$ is onto the unit circle for every allowed $\Phi$. One can restrict the field to an annulus containing the centers, with the same degree condition. A field on a closed annulus extends by radial retraction.

To see this, first use regularized circuits. Since $G=0$, some circuit has $H-W$ odd by (1). On it the turns of $\zeta$ equal $4H$ minus the signed number of switches. This is even. The turns of the field are a linear combination of $W$ and the turns of $\zeta$ with integer coefficients, the first odd, by the two generators of the torus. The relative heading therefore has odd degree and takes every value. The **same** circuit works for all such fields.

To pass to the original curve, regard joined states as triples $(c,\zeta,\text{heading})$. The heading during a switch stays on its closed quarter arc. Every limit of states from perturbations tending to zero is a genuine state or switch, by compactness and exclusion of a square on the cut. Take a Hausdorff limit of the chosen circuits in this compact range. It is connected. For any one field and target, take a converging subsequence of hits to obtain the target on the limit set. This proves the simultaneous assertion. No parametrized loop on a rough curve is assumed.

In particular, finding one such field and one direction missed by all the active sides **and their switches** on just one of the two sides forces a square of side at least $\ell$.

## 4. The discrepancy is carried by the switches

For an ordered pair $U,V$ on $\Gamma$ write $k_{UV}$ for the winding about $o$ of the forward arc closed by the segment $VU$. For the pairs below this segment misses $o$, since its length is at most $\sqrt2\ell<2b$. At a switch set
$$
                     a_B=e_B(C,A)
$$
using the lifted change from $C$ to $A$ about $B$ on the **interior** disk minus $B$, less the principal quarter-turn, in turns. This definition works on both sides since $A,B,C$ all lie on the boundary. Each oriented circuit satisfies an integer identity, where $\sigma=\pm1$ is its switch direction.
$$
           H-W=\sum_{\rm switches}\sigma(a_B+k_{AB})
               =\sum_{\rm switches}\sigma(a_B+k_{BC}).             \tag{2}
$$

Measure position instead at the starting vertex of the active side and interpolate by the segment $AB$ on a positive switch. This has the same winding. The triangle $cAB$ is contained in the union of the two closed disks of radius $\ell/\sqrt2$ about $A,B$, as one sees by bisecting $AB$. Thus the straight homotopy misses $o$.

In turns, let $v(s,t)$ be the continuous forward secant direction on $s<t<s+1$ and let $\phi(s)$ lift the direction of $p(s)-o$ along the positive period-one traversal. As in [L146 §2](lengthbins.md), $v(t,s+1)=v(s,t)+1/2$. Both lifts gain one under simultaneous translation of their time arguments by one. On active sides $v(s,t)-\phi(s)$ is therefore a single-valued real lift of relative heading.

At a positive switch take times $s<t<s+1$ for $A,B$ and $t<u<t+1$ for $C$. The change between the two prescribed secant lifts is $v(t,u)-v(s,t)=1/4-a_B$, since $v(t,s+1)-v(t,u)=1/4+a_B$. The actual heading changes by $1/4$. The actual position change on $AB$ is $\phi(t)-\phi(s)-k_{AB}$. The excess over the prescribed lift difference is exactly $a_B+k_{AB}$. Reverse switches negate it. Summation proves the first identity. The second follows because the active pair winding is constant between switches, so its signed jumps sum to zero.

For regularizations the pair lift extends to a neighborhood of the true pair set. Extend the real function first, then add the small principal correction to lift the actual relative heading. Extend each locally constant discrete label by disjoint neighborhoods of its compact classes. At nearby switches the integer excess agrees with the original integer by continuity and compactness. This also justifies using the labels in (2) on the regularized circuits. Without perturbing, (2) holds on any circuit of actual state paths with finitely many switches.

## 5. Reading the two counts of L104

Assume now there is **no inscribed square at any length**. Work with the interior circuits. At a switch a boundary pole is good when its three other vertices fit in a range shorter than half a turn in the interior lift. Equivalently both defects there vanish. Use the same definition on an active side with the other two vertices in the closed disk. Each endpoint's status is constant between switches.

For each portion between consecutive switches with **the same switch sign**, record the winding $k$ of the active side and the number of its bad endpoints. Include the last-to-first comparison. Let $J_r$ be the sum of these windings over the portions with $r$ bad ends, modulo two. Circuits without switches give zero. After summing over all interior circuits with arbitrary orientations,
$$
                        S=J_0,\qquad D=J_1,\qquad J_2=0 .           \tag{3}
$$
Here $S,D$ are the support-loop counts of L104. We use their definitions and transport, without invoking the odd winding used there.

**Transfer to the cut.** In the notation $ABC$ for the boundary triple, the side count $x$ prescribed on $AB$ is the sum of $k_{AB}$ over switches, and the diagonal count $y$ prescribed on $AC$ is the sum of $k_{AC}$. Both statements hold on the same good or bad selections. To verify them first take a sufficiently small length. In the ordered chord cylinder with coordinates starting time and forward gap, restrict the gap to $[1/2,1)$ and the chord length to at least $\ell$ for a side or $\sqrt2\ell$ for a diagonal. The length condition keeps the strip compact away from collision. At gap $1/2$ it is automatic for small lengths by injectivity. Impose the third boundary equation with the fourth corner interior and the prescribed labels. Its one-dimensional locus has ends at the half-lap loop and the length cut. At the cut the gap restriction selects exactly $k=1$, since sufficiently short chords have gaps near zero or one and the short arc closed by the chord misses a fixed neighborhood of $o$ and has zero winding there.

For this boundary-degree calculation isolate the compact selected locus and perturb the third equation and length together, with the two end faces disjoint near the zeros. The length-face degree is the switch degree. Indeed in physical pair coordinates one can use the two boundary distances, the third distance and the length equation. In each Jordan collar homotope signed distance to the signed collar coordinate by linear interpolation. The signs agree off the boundary and the zeros stay fixed. Eliminating the two collar coordinates gives the clock calculation, and eliminating the length in polar coordinates gives the fixed-length triangle calculation. Both eliminations preserve degree modulo two. The half-lap loop moves to the support loop by the chord-cylinder homotopy of L104. Finally the weighted switch sums persist to any cut below $\sqrt2 b$ by the length homotopy. The winding labels persist since the chord segments miss $o$, and a fourth contact is excluded throughout.

**Pairing the ends.** At a positive switch the incoming side is $AB$ and the outgoing side is $BC$. At a negative switch these roles reverse. A portion between switches is therefore counted exactly once as an $AB$ incidence if the signs agree, and twice or zero times otherwise. This gives $S=J_0$. It gives $J_2=0$ since a prescribed side on the support loop has a supported endpoint, which is good.

At a switch let $\chi$ be one for reverse chronological order of $ABC$ and zero otherwise. The triangle misses $o$ since its vertices have clearance at least $b$ and its circumradius is $\ell/\sqrt2<b$. Adding the forward arcs gives
$$
                   k_{AB}+k_{BC}-k_{AC}=\chi .
$$
The sum of $\chi$ over switches bad at $B$ is even. Indeed the signed triangle count on each of these labels is zero by extending length up to a bound above the diameter with the fourth corner interior. There is no square face, and the labels persist throughout. This is the band argument of [L149 §2](typetable.md), independent of the winding labels. The same argument gives $\sum a_B=0$ modulo two over all switches.

We may therefore count $D$ by $k_{AB}+k_{BC}$ at bad middle poles. This counts each portion at the ends where its shared pole is bad. Opposite switch signs use the same endpoint twice. Equal signs use opposite endpoints, contributing the winding exactly when one is bad. This gives $D=J_1$. The discrete labels used in these pairings can again be extended over the regularized state arcs by compact separation, with the same endpoint rules at every switch.

**The calibration.** Summing (2) modulo two and using (1), with $G=0$, gives
$$
              1=\sum k_{AB}=J_0+J_1+J_2=S+D\pmod2 .
$$
The single unresolved comparison in this language is an independent proof of $J_0=J_1$ for one sufficiently small length on a hypothetical counterexample. The circle deformation establishes the odd sum only.

## 6. A finite check

The [example](../SIDELOOPS.md) uses $o=(350,450)$ and the polygon with successive vertices
$$
\begin{array}{rrr}
(484,532)&(462,172)&(638,881)\\
(241,419)&(361,38)&(365,77).
\end{array}
$$
At length $60$ each side has one circuit. Orient them to make the position winding positive.

$$
\begin{array}{c|rrrrr}
     & W&H&\sum\sigma a_B&\sum\sigma k_{AB}&\text{switches}\\ \hline
  \text{inside}&1&0&1&-2&10\\
  \text{outside}&1&2&1&0&14
\end{array}
$$

The signed angle totals agree. It is the forward arcs that give the two circuits different heading windings. Both heading parities agree with the twelve larger squares found independently. With the sector starting along the positive horizontal ray, there are three triangle hits plus one pair hit inside, and four triangle hits plus two pair hits outside.

**Where the hypothesis matters.** On the interior circuit the two portions with unit winding and equal switch signs both have one bad endpoint. They contribute two to the unsigned mixed sum. Its parity is zero, whereas the diagonal winding sum at bad middle poles is odd. Their difference modulo two is the order correction $\sum\chi$ at those poles. Discarding it here would give a wrong answer.

**Reproducing the calculation.** At lengths $10$ and $70$ both headings wind once and there are thirteen and eleven larger squares, respectively. The checks concern (1), (2) and the local pairing rules. This polygon has inscribed squares, so (3) is not applied to its support loop.

```
python3 sideloops.py examples/sideloops.json --compare --details
python3 sideloops.py examples/sideloops.json --length 70 --compare
python3 -m unittest -v test_sideloops
```

In a further check on 120 seeded perturbations, 65 cases admitted both circuit tracing and direct comparison with larger squares. All 65 agreed. Of these, 61 also admitted the horizontal sector comparison, with agreement in every case. The other four had a contact on the angular boundary. The companion guide gives the sampling procedure.
