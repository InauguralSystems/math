# Checking two simultaneous spiral folds

Status: Proof draft

~~~sh
python3 -B doublefold.py
python3 -B -m unittest test_doublefold
~~~

The [example](notes/doublefold.md) starts with a root of
$q^{19}-q^{16}-q^{15}+1$ in $(1.2116,1.2117)$. The checker verifies
opposite polynomial signs and bounds
$x_+=q/(1+q)$ and $x_-=1/(1+q^{19})$. It checks the five algebraic
inequalities in §2 at their worst endpoints. Each difference from
one in the required direction exceeds $1/16$ before taking logarithms.
The output phase bounds are strict, in units of $\pi/2$ modulo four.

The two branches stay on opposite sides of $x=1/2$. In particular
$E_{tt}$ and $E_\Delta$ in §3 are strictly negative, and the partial
derivative $2x/(2x-1)$ of the log radius lies in $(11,12)$ or
$(-.06,-.05)$. Calculations use exact fractions. The printed
$x$ bounds are rounded outward to multiples of $10^{-6}$.

The subsequent perturbation to square-free parameters, estimates
for the insertions and density of the primitive values are proved
in the note. The program checks the starting inequalities only.
