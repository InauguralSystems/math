# A158 · A disk contact on the middle arc

Status: Proof draft

Run `python3 midarc.py examples/midarc.json --details` and `python3 -m unittest test_midarc` in this directory. Only the standard library is required.

Give a positive Jordan polygon and a nonempty `observers` list of strictly interior points, with integers or quoted rational coordinates. At each observer project to every closed edge and take all minimizing clocks, counting a polygon vertex once. Each minimizing point is a contact of the same interior disk.

For each such clock $x$ the program checks the signed formula of [A158 §5](notes/midarc.md) at three actual angle changes from $R$ to $V$. The rays $(-1,1),(-1,0),(-1,-1)$ select $135,180,225$ degrees respectively. Retain only hits with $x$ strictly on the forward arc from $S$ to $Q$.

* For rectangles use the four-edge polynomial elimination and the turn counter of [A155](CONTACTLIFT.md). Compare $x$ with each middle clock using the lifted edge indices. If the two clocks share an edge, take the dot product of the position difference with the oriented edge and correct for the common algebraic scale. This avoids rounding near an endpoint.
* For squares use the independent rational enumeration of [A152](FOURGOOD.md). Keep labelings with the prescribed middle arc whose actual angle increment exceeds the requested cut. Sum their signs.

Every row reports the squared disk radius, contact clock and both degree computations. Details include square signs and polynomial certificates for the rectangle hits. Degenerate inputs can be rejected as in A155. In particular the program rejects a selected square on a test ray even if its actual turn would otherwise be excluded.

These polygon examples allow squares. The comparison checks the signed correction and supplies no square-free example.
