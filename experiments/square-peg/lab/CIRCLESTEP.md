# Count three equal steps on an extreme-point loop

Status: Proof draft

~~~sh
python3 circlestep.py examples/circlestep.json --details
python3 -m unittest test_circlestep
~~~

Supply a positive simple polygon and three increasing zero-based indices of
extreme vertices. A subdivision point on a hull edge does not qualify.
The checker follows the six moves in [L104](notes/route.md).
On each move one base endpoint is fixed at a marked vertex, and the other
moves forward along the curve. It checks [L200](notes/circlestep.md)
on a polygon that **does have squares**.

## Three ways to compute the same number

* Count the all-good circular progressions, with signs.
* Count the all-good extended rectangles over the same loop, with signs.
* Enumerate squares separately. Sum the signs of the all-good labelings
  whose forward span from $V$ to $R$ contains at most one of the marks.

For the third calculation the staircase of the six moves bounds, on its
short-gap side, exactly the spans containing at most one mark away from
the cuts. For a first clock strictly between consecutive marks the upper
boundary is the second following mark. The vertical segments have the
first clock at a mark. No square uses a marked vertex on accepted inputs.
Thus the rectangle boundary sum of [L175 §5](notes/fourgood.md) applies
with this staircase replacing the constant upper gap. The short-gap end
is empty by the local graph property of polygons. The loop deformation in
L200 §2 then identifies the first two counts since its square boundary is
clear throughout.

For circular steps the interval in each detailed record isolates a root
in $X=\tan((\theta-\pi/2)/2)$, with $\delta=\pi-\theta$. After clearing
$1+X^2$ the leg multipliers are $(-2X,X^2-1)$ and $(2X,X^2-1)$.
For rectangles use $X=t/(1+t)$ with relative extension $t$.
The [edge solver](rhombfan.py) eliminates the free base clock, checks
order and all four angular tests and reports the negative local sign.
Coefficients are in increasing order. The fixed vertex is intentional.
Degeneracies such as hits at another vertex, dependent lines and
multiple selected roots stop the computation.

The [sample](examples/circlestep.json) has five circle hits and one
rectangle hit, with signed totals $+1$ in both cases. The tests include a
zero total with two circle hits and a negative total. Neither an unsigned
count nor the parity on a polygon with squares is prescribed by the
square-free hypothesis.
