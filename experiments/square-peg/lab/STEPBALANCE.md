# Reverse rectangle counts between clock cuts

Status: Proof draft

~~~sh
python3 stepbalance.py examples/stepbalance.json --balance --details
python3 -m unittest test_stepbalance
~~~

Use a positive simple polygon with rational coordinates and either
`gaps` or `ranges` in units of one clock step per edge. Each range
gives its lower and upper gap. Use integers or quoted rationals.
A lower endpoint zero means the empty count at the short end.
The optional details include isolated roots and signed square labels.

For a base $V,R$ let $w=R-V$. The [L204](notes/stepbalance.md)
reverse targets are $V+i w/(1-X)$ and $R+i w/(1-X)$ with $0<X<1$.
We use the [rhombus solver](RHOMBFAN.md) for the negative degree in
increasing first clock and $X$. For the reverse labels the return from
$Q$ to $S$ closes the middle arc with winding $+1$ at both base ends.
Indeed the lift at $V$ from $S$ to $Q$ is $3\pi/2-\arctan(1/(1-X))$,
strictly above $\pi$. Reflection in the perpendicular bisector with
reversal gives the other end. The six other return windings vanish.

The whole clock circle is used. As the gap increases, the change in
the reverse degree equals the signed number of selected reverse square
labels in that open range by the boundary sum of [L201](STEPGAP.md).
The initial count vanishes since a polygon is locally a graph, excluding
all short ordered rectangles. The program checks both the cumulative
counts and the differences. With `--balance` it independently solves
for the forward rectangles and equal steps, including straight components.

| Gap on the [notch](examples/stepbalance.json) | Forward | Equal steps | Reverse |
|---|---:|---:|---:|
| $33/4$ | 0 | 0 | 0 |
| $17/2$ | −1 | 0 | −1 |
| $35/4$ | −1 | 0 | −1 |
| $9$ | 1 | 1 | 0 |

The reverse square labels between the first and last cuts have opposite
signs. Testing the outer range alone would miss both nonzero readings.
The input contains squares, so the finite-gap correction in L204 can
survive. This computation checks signs and labels on polygons. It does
not test the limit at contact cuts. The underlying solvers reject
unsupported coincidences and selected square hits on the relevant cuts.
