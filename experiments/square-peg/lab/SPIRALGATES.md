# Missing corners on one logarithmic spiral

Status: Proof draft

~~~sh
python3 -B spiralgates.py
python3 -B -m unittest test_spiralgates test_spiralcut
~~~

[The spiral construction](notes/spiralgates.md) sets
$Y=1$, $Z=e^{(1+i\omega)t}$, $X=1+i(Z-1)$ and $W=X+Z-1$.
The checker bounds $F(z)=\arg z-\omega\log|z|$ using the principal
argument. It certifies opposite signs at the two time endpoints
for $X$ and separates the phase of $W$ from both arms. It checks
the full interval $2.266\le\omega\le2.267$.

All enclosures use rational arithmetic, with lower endpoints
rounded down and upper endpoints rounded up. The exponential
remainder from term 12 is bounded by twice that term for
$0\le t\le1$. Alternating sums bound sine and cosine on the
positive angle interval below one radian. The logarithm and
arctangent bounds come from [the spiral cut checker](spiralcut.py).
Four closed time strips cover the interval for the fourth corner.

The program checks the phase inequalities for the undeformed
spirals. The existence of square-free parameters with odd local
count and the continuation through infinitely many insertions are
separate arguments in the notes.
