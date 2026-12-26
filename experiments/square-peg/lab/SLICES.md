# Variation of heights on parallel lines

Status: Proof draft

The [A26 argument](notes/slices.md) uses the total variation of the heights encountered on each vertical line, in time order. This checker evaluates the integral of that variation on an open polygonal arc and compares it with its signed integral of $y\,dx$.

~~~sh
python3 slices.py examples/slices.json
python3 -B -m unittest test_slices
~~~

Give a JSON filename or `-` for standard input. The field `arc` lists at least two vertices of a simple open polygonal arc in order. Use integers, decimal numbers or quoted fractions. An optional `interval` selects part of the arc. Parameter $i+t$ is a fraction $t$ of the way along edge $i$, counting from zero. The optional `offset` replaces $y$ by $y-\mathrm{offset}$ in the final inequality. This translation leaves the variation unchanged.

## Exact calculation

Cut the horizontal range at all vertex abscissas. In the interior of each resulting cell the same edges are visited in the same time order. Heights vary affinely and two distinct heights cannot coincide by simplicity. Every absolute difference is therefore affine throughout the cell. Its integral is the width times its value at the midpoint. Vertical edges and tangent vertices occur only at the finitely many cutting levels, of zero measure.

The output gives the midpoint heights, edge indices, horizontal directions, integral of variation and signed contribution for each cell. The directions alternate. Adding the signed contributions gives `integral_by_slices`, independently compared with the exact trapezoidal rule on the edges. The reported `bound` adds the integrated variation to the maximum absolute adjusted height times the absolute endpoint displacement in $x$. The latter term vanishes for a return to one vertical line.

In the [example](examples/slices.json) the cell from 2 to 3 has midpoint heights $0,4,1,3$. The sum of their successive absolute changes is 9. The four cells contribute $0,7,9,4$ to the variation integral, totaling 20. The signed integral is $-13$. For a sharp return bound try

~~~sh
echo '{"arc":[[0,0],[3,3],[0,6]],"interval":["1/3","5/3"]}' | python3 slices.py -
~~~

This gives signed integral $-4$ and bound 4. The exit code is 0 for agreement, 1 for a failed check and 2 for invalid input. These finite tests do not establish convergence for any infinite arc.
