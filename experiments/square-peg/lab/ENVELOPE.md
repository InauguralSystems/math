# Angular bounds for moving disks

Status: Proof draft

[Angular envelope](notes/envelope.md) · [L74](../../../lemmas/analysis/L74-envelope.md)

The checker tests one radius window of a moving disk path. It computes necessary conditions for avoiding squares, including the frozen-center margins, angular tail bounds and a mean bound. Violating any one of these conditions forces a square on the supplied continuous path.

```sh
python3 -B envelope.py examples/envelope.json
python3 -B envelope.py - < examples/envelope.json
python3 -B -m unittest -v test_envelope
```

## Profiles

Supply `kappa`, `lambda` and an ordered list `samples`. Each sample has four rational entries `[radius, center_x, center_y, lift_in_turns]`. Use integers, decimals or quoted fractions. The radii must increase strictly. The center $c$ and the **lift in turns** $f$ vary linearly with radius between samples, so the actual path is

$$
 z(s)=c(s)+s\exp(2\pi i f(s)).
$$

The checker uses exact rational arithmetic throughout. It requires $0<\kappa\le\lambda<1$, a window of width $w$ and midpoint $q$ with $w\le q/128$, and a certificate of the center inequalities. Each secant velocity of $c$ belongs to the convex hull of its segment velocities. The code requires the hull's distance from zero to be at least $\kappa$ and the largest velocity norm to be at most $\lambda$. This sufficient check can miss a valid lower bound if the center doubles back.

In the [example](examples/envelope.json), $q=128$, $w=1$ and $c(s)=(s/4,0)$. Seven turns occur within a radius interval of width $1/1024$. The checker finds a minimum traversal width of $3/14336$. The two end oscillations around the chosen middle are zero. The necessary net bound is strictly below a threshold of $25/4$ turns, so the seven turns force a square.

## Exact envelope checks

The core is $[q-w/8,q+w/8]$. The program finds the midpoint $s_*$ of a shortest interval traversing $3/2$ turns. On each pair of linear pieces, fixing the signed angular difference to $\pm3/2$ gives a linear constraint on two radii. The minimum separation occurs at a box edge since equality of radii is impossible. Thus one endpoint can always be taken at a sample. The code checks all sample and piece pairs, breaking ties by earliest midpoint.

With no such interval the case is `short`, and the core oscillation is less than $3/2$ turns. Otherwise the necessary oscillation bound on each side at distance at least $w2^{-j}$ from $s_*$ is

$$
 T(j)=\tfrac32(1+21j/\kappa).
$$

This uses the [two-level concentration estimate](notes/offsets.md). Each doubling contributes at most one to the integral of $ds/|s-s_*|$. If $|s_*-q|>w/4$ the case is `peripheral`, so $T(3)$ bounds the core oscillation.

In the `central` case the middle interval extends $L=(1-\lambda)w/256$ to either side of $s_*$. The checker verifies the three strictly positive squared-distance margins of the frozen-center argument. Write $H$ for the larger end oscillation of the moving lift. The change to frozen angles adds less than $1/2$ turn to either oscillation and to the absolute net change. Thus [A45](notes/plateau.md) gives

$$
 N=\lceil H+1/3\rceil,\qquad
 |f(q+w/2)-f(q-w/2)|<4N+9/4 .
$$

The uniform version $G$ uses $T(\lceil\log_2(w/L)\rceil)$ instead of $H$. The code obtains this logarithmic cutoff by an integer bit count. With the starting lift of the whole window as baseline, every absolute deviation outside $|s-s_*|<w2^{-j}$ is at most $G+T(j)$. The probes report the exact maximum on this part of the core for four depths, with at most $8\cdot2^{-j}$ of the core removed.

For the core mean absolute deviation the bound is $G+T(5)$. Indeed the mean of $\lceil\log_2(w/|s-s_*|)\rceil$ on the core is at most $\sum_{j\ge0}\min(1,8\cdot2^{-j})=5$. The exact integral of the absolute deviation splits each affine piece at its zero. Short and peripheral cases use the starting core value and their respective uniform oscillation bounds.

## Result and limitations

Exit 0 means `square_forced`. Exit 1 means `inconclusive`, which does not exclude squares. Exit 2 indicates an input error or unsupported profile, including an insufficient slope-hull certificate. Rational quantities are strings. The test concerns this finite profile and gives no vertex coordinates. It does not establish an asymptotic condition at radius zero or certify Liouville regularity from finitely many samples.
