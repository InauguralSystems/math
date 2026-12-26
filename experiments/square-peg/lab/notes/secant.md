# A75 · Equal horizontal steps on opposite arms

Status: Proof draft

Use [A66](tips.md). A chord divides a Jordan curve into two open arms on strictly opposite sides. At each tip the curve fits in a closed sector of aperture at most $90^\circ$, and no two rays to curve points of equal positive radius make a right angle there. A positive cyclic square has its positive geometric order agreeing with the positive traversal.

Assume there is no such square. Use the one common tip of A66, normalized to $q=(1,0)$ with opposite tip $(0,0)$. Read both arms away from $q$, and put $r=1-x$. On the upper arm use height $u=y$ and on the lower use depth $v=-y$. Distances and heights are in units of the tip separation. Arms can fold in both coordinates.

## 1. A pair of secants

Fix **any** point $A=(r,u)$ on the open upper arm, written in these distance and height coordinates. There must be an earlier open upper point $D$, an open lower point $B$ and an earlier open lower point $Z$ before $B$, of the following form.
$$
 \begin{array}{c|cc}
   &\text{horizontal distance}&\text{height or depth}\\\hline
 A&r&u\\
 D&r-w&u-k\\
 B&r+k&v\\
 Z&r+k-w&v+k+e
 \end{array}
 \qquad w=u+v,\quad e>0.                                      \tag{1}
$$
The same assertion holds with the arms exchanged. Thus both horizontal steps have **exactly the same width**. Moving toward the tip over these two steps strictly increases the sum of the two heights. Neither sign of $k$ is assumed.

Indeed take an A66 §3 triple with the specified $A$. The suffix runs from $B$ to $q$ and on to $D$. Its straight closure from $D$ to $B$ has odd winding about the missing corner $C$. The square equations give the first three rows of (1) and put $C$ at horizontal distance $z=r+k-w$ and physical ordinate $-v-k$. The strict suffix hull condition gives $z>0$. Also $z<r+k$ since $w>0$.

If $v+k\le0$, continuity on the lower prefix gives a point at distance $z$ and positive depth, as required. If $v+k>0$, the downward ray from $C$ must meet the closed suffix, since a curve missing that ray has winding zero about its origin. The ray misses the upper prefix. It also misses the straight return. In the original plane coordinates
$$
 C-B=(w,-k),\qquad D-B=(w+k,w-k).
$$
The determinant of $D-B$ and $C-B$ is $-w^2-k^2$. If $w+k\ge0$ the determinant stays negative on the entire downward ray. If $w+k<0$, the return stays to the left of $C$. Thus the hit lies on the lower prefix, strictly below $C$ because $C$ is off the suffix. This proves (1), including the time order. The other family in A66 gives the statement with the arms interchanged.

## 2. Opposite slopes at the same scale

If $A$ maximizes $u-sr$ along its closed prefix for some $s\ge0$, then $k\ge sw$ in (1) by comparison with $D$. Thus the two secants oriented **away** from the tip have slopes in the height coordinates satisfying
$$
                 \frac{u_A-u_D}{r_A-r_D}=\frac{k}{w}\ge s,
 \qquad          \frac{v_B-v_Z}{r_B-r_Z}<-\frac{k}{w}.          \tag{2}
$$
They overlap horizontally since $k<u<w$. In fact the second interval contains $r_A$ and starts at $r_A-(u_D+v_B)$.

There is a version with no record test. For any upper probe at distance $R$ and height $h$ set $s=h/R$. Then a match satisfying (2) exists with $r_A\le R$, $u_A\ge s r_A$ and $r_B<2R$. Maximize $u-sr$ over the prefix of the probe **restricted to $r\le R$**. The probe itself gives zero, so a maximizing point other than the tip exists. For this choice $D$ remains in the restricted prefix, giving (2). We have $r_B=r_A+k<r_A+u_A<2R$ by A66. In particular $w>s r_A$ and $k>s^2 r_A$.

For instance, the tip is excluded if at some such probe every ordered lower secant $Z,B$ with $0<r_Z<r_B<2R$ satisfies
$$
                       v_Z-v_B\le s(r_B-r_Z).
$$
It suffices even to test just those with relative width
$$
                  \frac{r_B-r_Z}{r_B}>\frac{s}{1+s}.
$$
Indeed $u_A\ge s r_A$ and $k<u_A$ give $w/(r_A+k)>u_A/(r_A+u_A)\ge s/(1+s)$. This permits unrestricted steep falls on narrower intervals if they do not extend to a violating wider secant. For a positive limiting upper inclination the restriction applies at arbitrarily small scales with a uniform positive width fraction.

## 3. Example with folds

Consider the [nine-edge example](../examples/secant.json) in units of its tip separation. From either tip the top arm is linear of slope $1/5$ up to its peak $A$ at $r=1/2$, $u=1/10$. The lower arm has depth $3/100$ for $3/10\le r\le7/10$, and folds at both ends outside this range. Its largest depth is $2/25$.

Equation (1) would give $k=w/5$, so $1/2<r_B<3/5$. Thus $v=3/100$, $w=13/100$, $r_B=263/500$, and $r_Z=99/250$. Both lower points have the same depth, contradicting (2). This excludes both tips. The same argument allows arbitrary simple modifications off the central lower interval preserving the arm hypotheses and the stated depth bound. Only the upper linear part up to the probe is used for the corresponding tip.

The [checker](../SECANT.md) also recovers an ordered square. At this probe both the series and ratio tests of A66 pass. At the single cut $R=1/2$ the horizontal comparisons of A70 and the narrow slab of A73 likewise give no exclusion. The lower arm has already dropped from a depth of $2/25$ and still reaches the required slab. This example separates the tests at the specified probe. We have no argument forcing a failed match on every possible pair of arms.
