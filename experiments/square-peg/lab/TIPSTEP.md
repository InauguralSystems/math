# Two slope intervals at a graph tip

Status: Proof draft

~~~sh
python3 tipstep.py examples/tipstep.json
python3 -m unittest test_tipstep
~~~

The checker solves [L202 (4)](notes/tipstep.md) for the two unknown
slopes independently at each given pair of cuts. Use rational strings
or integers. Each row under **banks** gives $[x,f(x),b(x)]$ in increasing
order, starting at $[0,0,0]$. Each row under **cuts** gives the upper
and lower abscissae, in that order.

With **repeat** false or omitted the banks interpolate linearly on
the given interval. A passing row concerns just one pair of cuts.
With **repeat** true use the part from the first positive abscissa $l$
to the last $r$ as a template. Concatenate the template and all
copies scaled about zero by $(l/r)^j$ for integers $j\ge1$. The
endpoint values must agree at each join. The first row specifies
the common tip and there is no straight segment from the tip to $l$.
A passing pair in $[l,r]$ works at all scaled copies by homogeneity.

For each slope the output is a closed interval. A missing bound means
that side is unbounded. A null interval means no slope works.
The tests are affine along each input edge. It suffices to impose them
at the clipped template vertices, the entire first smaller copy and
the tip. Every point in any remaining copy lies on a segment from
zero to a first-copy point. Leaving out that first smaller copy would
miss constraints beyond a cut in the original template.

In the [example](examples/tipstep.json) the cuts $(2/3,1)$ allow
$m\in[1/3,2]$ and require $n=1/3$. All four **closed** inequalities
matter. A zero-slope record test fails since the lower bank is positive
away from the origin. Perturbations between knots are allowed by the
mathematical criterion whenever the same supporting inequalities and
strict graph separation are preserved. The checker only certifies the
specified interpolated banks.

A successful repeating test excludes such a tip as the point in L183
under the draft hypotheses. A failed row does not imply a nonzero arc
integer or exclude other cuts.
