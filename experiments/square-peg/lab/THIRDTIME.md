# Third-corner times on conformal levels

Status: Proof draft A120 / L143

[Proof](notes/thirdtime.md) · [L143](../../../lemmas/analysis/L143-thirdtime.md) · [Example](examples/thirdtime.json)

Run from the lab directory.

```sh
python3 thirdtime.py examples/thirdtime.json
python3 thirdtime.py - < examples/thirdtime.json
python3 -m unittest -v test_thirdtime
```

The map is $f(z)=z+bz^m$. Use `exponent` $m$ in $[-64,-1]$ for the exterior or $[2,64]$ for the interior, with `coefficient` $b$ satisfying $0<|mb|<1$. The bound guarantees injectivity on the closed side by the difference quotient of the power (for negative powers first use inversion). All complex inputs are pairs of rational real and imaginary parts.

Supply `side` $A=e^{2\pi i q}$ and `start`, `end` for the third rotation $B=e^{2\pi i s}$. All three are unit vectors. The side must differ from $1,i$. The cut arc runs counterclockwise, is shorter than half a turn and misses $1,A$ including at its ends.

## Certificate

Take $R=f(z), X=f(Az), Y=X+i(X-R), H=R+i(X-R)$. Define
$$
 U=B-1-(1+i)(A-1),\quad V=B^m-1-(1+i)(A^m-1).
$$
Then $f(Bz)=Y$ exactly when $z^{m-1}=-U/(bV)$. The checker proves $|U|<|bV|$ throughout the closed arc. Since $U\ne0$, each time has exactly $|m-1|$ simple triangle roots in the chosen open side and none on the unit circle.

At each cut set $d=-U/V$. Dividing all points by $z$ makes the level contour and the fourth corner
$$
        \xi+d\xi^m\quad (|\xi|=1),\qquad
        1+i(A-1)+d(1+i(A^m-1)).
$$
These are independent of the root chosen. A positive winding at the displayed point counts every root toward $N^+$, otherwise none. Equation (2) of A120 gives `square_degree` as the initial minus final $N^+$. When they differ, continuity gives a time where every root is a square. This extra symmetry justifies `labelled_lower_bound` in this family even for singular squares. The same lower bound cannot be inferred from degree alone in a general family.

Both checks use $\xi=\xi_0(1+it)/(1-it)$ with real $t$, increasing from zero and with speed at most two. Over a subinterval of width $h$ the sum of the variations from the midpoint of $|U|,|bV|$ is bounded by $2h$. The normalized contour stays in a disk of radius $2h$ about the midpoint image. If that disk misses the corner, the corresponding arc can safely be replaced by a straight chord. Otherwise subdivide. All strict tests use rational squares. The depth limit is 22. A failed inequality or unresolved cut gives `certified: false` with no degree.

In the example $m=-1$, $b=1/2$ and $A=(-3+4i)/5$. The initial two roots have $H$ inside and the final two have it outside. The degree is $+2$. Independently the ellipses have their square at $B=-1$ and $\rho^2=3/2$ by A119 §2. The two occurrences here are labellings of one geometric square. The test suite includes an interior example with degree $-1$ and an exterior example with degree $+3$.
