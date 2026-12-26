# Numerical checks near the spiral fold

Status: Experimental

~~~sh
python3 spiraljump.py --details
python3 -m unittest test_spiraljump
~~~

The [proof draft](notes/spiraljump.md) chooses a direction by a
compactness argument. This diagnostic uses the explicit direction
$v_*=(1+i\omega_*)/|1+i\omega_*|$. On this ray $\omega$ is
constant. The output field `t` is distance along the ray, denoted
$s$ in the proof. The field `delta` is the phase separation $\Delta$.

The program bisects the outgoing phase equation for the small vertex,
then reconstructs the square directly from the four radii and arm
phases. It checks angular order by closing each successive arc by
its chord, using the circular closure at radius two. It compares
the second local solution of the base equations with the two arm
phases. The code uses the normalized square with $Q=1$. For each row
the clock gap is fixed at its own value when taking derivatives.

| Phase index | Ray distance | Signed-distance determinant in first clock and ray distance |
|---|---:|---:|
| 3 | 5.080884e−5 | 5.086341e−4 |
| 4 | 3.175552e−6 | 3.178969e−5 |
| 5 | 1.984720e−7 | 1.986856e−6 |

The determinant uses the phase gradients at the two outgoing targets,
with their lengths divided out. The base clocks move together, preserving
the gap. The phase offset uses
$(2e^\ell-1)e^{-2\ell}=1-(1-e^{-\ell})^2$ to avoid subtracting
two nearly equal first-order terms. The three square residuals are
below $2\cdot10^{-15}$ in a local run.

These are floating-point checks at crossings where squares exist.
The calculation does not establish exclusion of other squares on
this particular ray or evaluate the total local degree. The existence
of a suitable ray in L207 §5 is a separate argument.
