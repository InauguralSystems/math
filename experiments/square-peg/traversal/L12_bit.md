# L12 · Can one observer recognize a genuine return?

**25 December 2026 · Research note and reproducible counterexample**

A single interior point can see the same position in two different squares even after keeping track of how the boundary went around it. On the capped spiral below, two continuous families join perfectly in the measurements. One family comes from gap 0 and the other goes to gap 1. The physical chord jumps by a rotation of about **67.3°**. A separate check excludes every genuine traversal on this curve.

The counterexample applies to a particular choice of information. Another point inside this very curve supplies a working binary test. The universal square peg question remains open in this analysis.

## 1. What is measured

Take a counterclockwise simple closed curve $\Gamma$ with interior $\Omega$. A directed boundary chord $P\to Q$ defines
$$
d=Q-P,\quad R=P+id,\quad S=Q+id .
$$
A strict chord has $R,S\in\Omega$. A weak chord allows either on the boundary. A traversal is a continuous family with $P\ne Q$ whose forward parameter gap $g$ tends to 0 and 1 at opposite ends. A square-free Jordan curve would yield a strict traversal in the [proof of Theorem 1 by Cole Hugelmeyer, page 6](https://arxiv.org/pdf/2301.01340#page=6), before the outward perturbation. This is the implication we use.

For an observer $z\in\Omega$, the coordinates of $z$ in the frame taking $P,Q$ to $0,1$ are
$$
w=\frac{z-P}{d}.
$$
Let $\Delta$ be the real change of argument about $z$ along the **actual forward boundary arc**. Then
$$
e^{i\Delta}=\frac{L(w)}{|L(w)|},\qquad L(w)=\frac{w-1}{w}.
$$
Indeed $L(w)=(z-Q)/(z-P)$. A continuous lift of the whole boundary argument on the real parameter line has the form $2\pi t+f(t)$ with $f$ continuous and periodic. Subtraction at $t,t+g$ makes $\Delta$ continuous in the chord, tending uniformly to 0 and $2\pi$ at the respective ends. The same argument works without a tangent or a finite perimeter.

**The candidate bit.** At a specified $w$, the reading $b=e^{i\Delta/2}$ has two possible values. It records which of the two square roots of the known phase applies. It tends to $+1$ and $-1$ at the two collapses. A binary representation relative to a principal root needs a branch cut. The pair $(w,b)$ is continuous.

**What it guarantees.** Whenever $w$ matches, the difference between the real angles is $2\pi n$. The bit detects exactly the odd integers $n$. In particular it detects any nonzero difference of magnitude below $4\pi$. At a local join this has a geometric interpretation. If the two short endpoint shifts take place in arcs each contained in an open half-plane through $z$, their argument changes both lie in $(-\pi,\pi)$. Equality of $w$ makes these changes equal modulo $2\pi$, hence equal. Writing the short signed parameter shifts as $\delta_P,\delta_Q\in(-1/2,1/2)$ gives
$$
n=g'-g-\delta_Q+\delta_P\in\{-1,0,1\}.
$$
Thus an inserted whole turn at such a join is detectable. This assumes the bit comes from the actual boundary arc. Computing it solely by continuously lifting the recorded sequence of $w$ values supplies no independent comparison.

**Positive control.** In the earlier polygon with observer 0, the chords
$$
(-8-i,\,-1/4+2i),\qquad (-8+i,\,1/4+2i)
$$
have $Q=-iP/4$, so both give $w=(16-4i)/17$ and $|d|^2=1105/16$. Closing their forward arcs by the straight base gives windings 0 and 1. The closing segment adds $\pi/2$ in either case, so $\Delta$ is $-\pi/2$ and $3\pi/2$. The bits are opposite. The checker includes the polygon construction and verifies these values for six choices of the number of paired contacts.

## 2. A false join with equal length and equal gap

Fix $\beta=5/2$, $c=0.55(1+i)$ and $U(x)=\exp(-(1+i\beta)x)$. Start at the tip 0, follow $U(x)$ from $x=\infty$ to 0, go straight from 1 to $c$, and follow $cU(x)$ back to 0.

The homeomorphism sending $y$ to $y\exp(-i\beta\log|y|)$, with 0 fixed, straightens the two arms. It preserves radius. Its angle is $T(y)=\arg y-\beta\log|y|$ modulo $2\pi$. Write $\phi=T(c)=\pi/4-\beta\log|c|\in(0,\pi/2)$. On the cap $a(u)=1+u(c-1)$,
$$
|a|^2T'(u)=0.55-\beta(-0.45+0.505u)\ge0.4125.
$$
The cap radius exceeds $0.77$ by its line distance from 0. This proves simplicity and describes the interior. Up to radius $0.77$, membership means $0<T<\phi$. Multiplying by $U(x)$ for $x\ge0$ preserves the phase and decreases the radius, preserving interior membership everywhere.

Use normalized arclength for $g$. Put $k=7/4,\ h=3/100$, and define
$$
a=c,\quad b_0=U(k),\quad C=cU(h),\quad d_0=b_0-a,\quad d_1=C-1.
$$
The two families of ordered bases are

| Family | Ordered chord | Forward arc | Parameter |
|---|---|---|---|
| Low | $U(x)(a,b_0)$ | Through the tip | $x$ decreases from infinity to $s$ |
| High | $U(y)(1,C)$ | Through the cap | $y$ increases from $t$ to infinity |

Multiplication applies to both endpoints. The speed on the first arm is $\nu e^{-x}$ with $\nu=\sqrt{1+\beta^2}$. Write
$$
\mathcal L=\nu(1+|c|)+|1-c|,\qquad A=|a|+|b_0|,\qquad B=1+|C|.
$$
The gaps are $\nu A e^{-x}/\mathcal L$ and $1-\nu B e^{-y}/\mathcal L$. Both increase strictly in the indicated directions. To match lengths and gaps set
$$
r=\log\frac{|d_0|}{|d_1|},\quad
t=\log\frac{\nu(e^{-r}A+B)}{\mathcal L},\quad s=t+r .
$$
These choices give the two equalities algebraically. Now solve for the fixed point of the rotation that takes the high chord to the low chord,
$$
v=\frac{U(r)d_0}{d_1},\qquad W=\frac{U(r)a-v}{1-v},\qquad z=U(t)W.
$$
Then $|v|=1$ exactly, and $v\ne1$. At the join both endpoints satisfy $X_{\rm low}-z=v(X_{\rm high}-z)$. This holds for the added corners too. It forces equal $w$.

| Quantity | Low | High |
|---|---:|---:|
| Arm parameter | 0.34691719 | 0.24822208 |
| $P$ | $0.54796836-0.04497636i$ | $0.63472533-0.45366835i$ |
| $Q$ | $0.06208677+0.10598845i$ | $0.58653273+0.05283808i$ |
| Side | 0.50879396 | 0.50879396 |
| Gap | 0.32944720 | 0.32944720 |
| $w$ | $0.33754934+0.65955317i$ | $0.33754934+0.65955317i$ |

The observer is near $0.28439003-0.31448303i$. The rotation lies in $(67.30^\circ,67.31^\circ)$. The two positions of $Q$ differ by more than $0.52$, exceeding a full side length. The displayed decimals illustrate the exact construction.

**Strictness all the way to both ends.** In coordinates divided by the corresponding $U$ factor the two pairs of added corners are
$$
(a+id_0,b_0+id_0),\qquad (1+id_1,C+id_1).
$$
All four and $W$ pass the open phase test. At the join the physical radii of all four corners are below $0.67$ and $|W|<0.55$. The remaining tails contract the corners further at fixed phase. The observer stays fixed.

## 3. Even the full angle and the path around three marked points agree

Close each forward arc by $Q\to P$. In the square frame the three marked points are $w,i,1+i$. Both closed paths contract while avoiding **all three at once**.

**Low.** Divide by $U(s)$, so the observer is $Z=W/U(r)$. The forward path uses $cU(u)$ and $b_0U(u)$ for $u\ge0$. After further division by $c$, the loop lies above height $-0.60$. For the first arm the largest positive value of $e^{-u}\sin(\beta u)$ occurs at $\arctan(\beta)/\beta$ and is below $0.60$. The second arm has radius below $0.23$ in these coordinates. The closing segment satisfies the same height bound. Both added corners are below $-0.70$.

Contract the loop linearly to 0. To check the observer, work before division by $c$. We have $\Re Z>0.59$ and $0<\Im Z<0.02$. The second arm and base have real part at most $0.55$. On $cU(u)$ for $u\ge0.28$ the radius is below $0.59$. For $u\le0.28$ its argument is above $0.08$ radians, whereas $\arg Z<0.034$. No radial segment to 0 can reach $Z$. This proves the simultaneous contraction.

**High.** Divide by $U(t)$. Every part of the closed loop has radius above $0.75$. The arms stay at least as far out as their nearer endpoints, the scaled cap clears $0.77$, and the line through $1,C$ has distance $\Im C/|C-1|>0.75$ from 0. The forward argument change about 0 is $\beta t+\pi/4-\beta(t+h)=\pi/4-\beta h$. The segment back cancels it. A continuous angle lift with matching endpoints contracts the loop outside the disk of radius $0.75$, by first moving it radially to the unit circle. The observer and both corners are inside this disk.

It follows that the two forward paths in the common square frame are homotopic relative to their endpoints in the plane punctured at the same three points. Indeed both are homotopic to the segment from 0 to 1 there. This uses ordinary path homotopy, which can pass through self-intersections.

In particular the two real changes $\Delta$ agree exactly, since both closed windings about $w$ are zero and their closing segments coincide in this frame. **Every fixed normalized connector** from 0 to 1 that avoids $w$ gives the same winding at the join. A connector through $w$ registers a hit for both. This covers even a collection of such tests at the same observer. The matched real lift along the combined readings goes continuously from 0 to $2\pi$.

**Earlier indices.** Write $k_R,k_S$ for the closed forward loop's windings at the two extra corners. Write $j_P,j_Q$ for the windings about the base endpoints of an interior path $R\to S$ closed by the top segment. Interior paths are homotopic relative to their endpoints inside the Jordan domain. All four indices vanish on both tails. We have just checked both $k$ values at the join. They are constant along each strict tail. For the low $j$ values interpolate the principal complex logarithms of the two low added corners before scaling. Their arguments lie in $(-\pi/2,0)$ and radii in $(0.5,1)$, so their raw phases lie in $(-\pi,\pi)$ and interpolate inside the sector. After scaling the path stays inside. In low coordinates it and the closing top have negative height, whereas both base endpoints are above $0.16$. For the high top use a path in the untwisted sector of radius below $0.67$, then apply the inverse homeomorphism. The closed top in high coordinates misses both base endpoints outside radius $0.75$. Thus $F=k_S+j_P=k_R+j_Q=0$ as well.

## 4. Why this is a false traversal

A second observer $z_*=0.77-0.05i$ uses the broken line $P\to(P+R)/2\to Q$. The accompanying program reruns the separator calculation from L12_joint. For every weak chord this broken line misses $z_*$. The winding of the forward arc closed by the reversed broken line is consequently a continuous integer on the actual weak chord set. It is 0 near gap 0 and 1 near gap 1. At either end the shorter boundary arc and the connector shrink uniformly, so the assertion follows by subtracting a small loop from the full boundary at the upper end. This rules out any connected family approaching both ends. The two chords at our join therefore have **different values of this binary parity**.

Here are the checks underlying the certificate.

- The phase of $z_*$ is strictly between 0 and the phase at the cap midpoint, and its radius is smaller than the midpoint radius. The cap radius decreases to the midpoint. Hence $z_*$ is inside.
- Parametrize each arm by radius factor $\rho\in[0,1]$ as $\rho\exp(i\beta\log\rho)$ or $c$ times this, extending at 0. The two arms and the cap have respective speed bounds $2.693,2.095,0.711$. Enclose each parameter interval by a midpoint disk using speed times half-width plus evaluation error.
- For each pair of disks with radii $f,h$, the two broken-line segments move by at most $\max(h,1.119f+0.5h)$ from their center evaluations. This follows from $|1-i/2|<1.119$. The first acceptance test certifies distance greater than $0.017$ from $z_*$ after this allowance and rounding.
- The other acceptance test certifies an exterior added corner. Its center violates the phase sector, radius bound 1 or support bound $11\Re y+9\Im y\le11$. The support bound holds on the cap with equality. Its two arm expressions are $e^{-u}(11\cos(\beta u)-9\sin(\beta u))$ and $e^{-u}(11\cos(\beta u)+1.1\sin(\beta u))$. Up to $u=0.30$ use $\sin(\beta u)\le\beta u$ and $1+u\le e^u$. Thereafter use $0.75\sqrt{202}<11$. Separate disk tests exclude the entire boundary within $1.415f+h+0.03415$ or $f+1.415h+0.03415$ of the corresponding center. Since $1.415>\sqrt2$, the indicated corner stays exterior.
- The nine ordered piece pairs include both arms, all scales down to the tip, the cap and the endpoints. Subdivision produced **1,549 boxes including parents, 462 terminal misses, 317 terminal exterior tests and zero unresolved boxes**. The earlier extra margins are retained. This use needs only the fixed curve.

## 5. How robust is the ambiguity?

**Open set of observers with all the equalities.** Keep the curve fixed and vary $k,h$ in Section 2. The exact formulas keep length and gap matched. The strict bounds in Sections 2 and 3 persist by continuity, with contraction handling the infinite tails. For $J=1+i\beta$, $Y=e^{-r}A+B$ and differentials with respect to $k,h$,
$$
\begin{aligned}
\mathrm dr&=\Re(\mathrm d d_0/d_0-\mathrm d d_1/d_1),\\
\mathrm dt&=[e^{-r}(\mathrm d A-A\,\mathrm dr)+\mathrm d B]/Y,\\
\mathrm dv&=v(\mathrm d d_0/d_0-\mathrm d d_1/d_1-J\,\mathrm dr),\\
\mathrm dW&=[-JU(r)a\,\mathrm dr+(W-1)\mathrm dv]/(1-v),\\
\mathrm dz&=U(t)(\mathrm dW-JW\,\mathrm dt).
\end{aligned}
$$
The interval check gives $-0.623<\det D_{(k,h)}z<-0.622$. The inverse function theorem gives a neighborhood of observers with exact false joins. The matching chords move with the observer.

**A local orientation bit also agrees.** Hold $z$ fixed and vary the two endpoint arm parameters independently. The derivative columns of $w$ are the same complex multiplier $J/d$ times $(1-w)P$ and $wQ$. The oriented determinant of the latter pair is in $(0.0064,0.0065)$ on the low branch and $(0.1663,0.1665)$ on the high branch. Changing to forward arclength flips both signs since precisely one endpoint runs backwards on each pair of arms. Both sheets thus have the same orientation. The $w$ images of disjoint small neighborhoods overlap in an open disk, and the real lifts agree throughout a sufficiently small disk since their difference is a continuous multiple of $2\pi$. This local disk assertion concerns $w,\Delta$ only. The equality of length and gap has been proved at the splice.

**Every interior observer up to radius 0.52 if length and gap are omitted.** Take $k=1.7,h=0$ and free $r$ from the length equation. Set
$$
m=\frac{U(k)-c}{c-1},\qquad W(r)=\frac{U(r)(c-m)}{1-mU(r)},\qquad 0.10\le r\le0.31 .
$$
The checker covers this closed interval by 1,024 interval boxes. Throughout, $W$ is in the fourth quadrant and $0.52<|W|<0.77$. Its continuous raw phase is above $\phi$ at the left endpoint and below 0 at the right. For any interior $z$ in the stated disk choose $r$ by the intermediate value theorem with $T(W)=T(z)$ using the representative in $(0,\phi)$. Put $t=\log(|W|/|z|)>0$, $s=t+r$. Then $z=U(t)W$ and the two frames match algebraically.

The low corners stay interior even at initial scale 1. The larger has radius below $0.941$ and phase between 0 and that of $a(0.075)$, where cap radius still exceeds $0.967$. The smaller has radius below $0.56$. The high corners are $0.45-0.45i$ and $0.1i$ before scaling and pass the same sector test. Low $k_R=0$ follows from the same height argument. In the high frame both bases lie in the closed upper half-plane. Move the low $R$ inward by multiplying by $U(u)$ for $0\le u\le0.2$, staying strictly inside and below the axis. Its new high-frame position is in the fourth quadrant with radius between $0.5$ and $0.71$. Interpolate principal logarithms there to $W$. The raw phases interpolate inside the sector and the radius stays below $0.77$. This path avoids the low base and lies in the physical interior after scaling, so the low winding about $z$ is 0. The high closed arc stays outside radius $0.77$ in its own frame and winds zero about 0, hence also about $W$. The real angles agree. This region result does not impose matching length or gap.

## 6. What a single extra bit can still do

Two simultaneous position readings remain a useful control. For distinct fixed observers $z,z_*$ one recovers
$$
d=\frac{z_*-z}{w_{z_*}-w_z},\qquad P=z-dw_z,\qquad Q=P+d.
$$
Thus matching both positions fixes the actual chord. The one-observer experiment asks how much of the second reading can be discarded.

For this spiral the parity from $z_*$ separates the two families. At the false join a simpler question also distinguishes the chords. Does the forward arc contain the tip? It does on the low branch and does not on the high branch. Neither endpoint of any weak chord can be the tip. If $P=0$ then $R=iQ$, and if $Q=0$ then $S=-iP$. These rotations take the untwisted phase outside the closed sector of width less than $\pi/2$. Tip membership is therefore locally constant on the weak set. The specific join is blocked by this bit. The broken-line test establishes separation of the full ends.

On an arbitrary curve the full angle and all fixed connector windings at the original observer can miss a change of physical chord. The result leaves open whether every curve admits a suitable choice of observer and connector. A useful next target is to characterize which boundary information distinguishes components of the eligible chord set that have identical observer readings.

**Reproduction.** Run **python3 -I L12_bit.py** with assertions enabled. The standalone checker uses outward rounding at grid $2^{-72}$, series remainder enclosures, rational polygon tests and full interval subdivision. A failed bound aborts the run. The formulas and topological implications require mathematical review. This is a computer-assisted argument, without formal proof-assistant verification. The interactive view uses floating-point drawings for illustration.
