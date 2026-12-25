# The interior observer test

## What the test certifies

For the polygon in Envelope_Map.png, take the region R = [0.85, 1.95] × [0.05, 1.15]. Every Jordan curve inside the closed 0.0005 neighborhood of the polygon boundary in the maximum coordinate norm, enclosing at least one point of R, has an inscribed square. This includes every Jordan parametrization within that tolerance in each coordinate of one traversal of the polygon. A curve may have arbitrarily small-scale detail. The result gives no specific side length.

## Why an interior observer works

Consider any two distinct points P and Q of a simple closed curve. Use the directed segment PQ as one side of a square, completing it on the left. Call the chord eligible if the two newly created vertices both lie strictly inside the curve. Only those vertices are tested. A segment may leave a nonconvex region.

The proof of Theorem 1 of [Cole Hugelmeyer, Inscribed Squares and Relation Avoiding Paths](https://arxiv.org/pdf/2301.01340), pages 3 and 6, constructs a continuous family of eligible chords if the curve has no inscribed square. We use the family before the final outward perturbation. In the space of ordered boundary pairs, the forward parameter gap u runs continuously between the ends 0 and 1.

For any fixed interior observer, take a continuous lift of the viewing angle along one positive traversal. The angle gained along the forward arc from P to Q varies continuously from 0 to one full turn, even if it sometimes runs backwards. Half a turn puts the observer on PQ. Consequently, a single observer missed by every eligible chord proves the curve contains a square. This argument uses no spiral conjecture. It does not prove that every Jordan curve admits a missed observer.

## How to reproduce

Run these commands from the unzipped directory with Python 3.10 or later, with assertions enabled.

    python3 Envelope_Check.py --csv
    python3 verify_envelope.py

The first script contains the rational polygon coordinates, enclosure proof, positive control and exact clipping calculation. The second intersects pairs of constraint lines, derives the supporting lines from polygon edges, and checks the CSV. It shares the input data and basic vector arithmetic. It checks the computation, not the topological theorem.

Each tolerance has 196 cases. The file Envelope_Boxes.csv lists the nonempty cases. The indices i and j select ordered polygon edges, starting at zero. The indices k and l select one of two convex regions for each completed vertex. A positive signed gap separates the box from R on at least one axis. An overlap of the relaxed box with R gives no conclusion about the actual chord.

The figure shows bounds at tolerance 0.0005 clipped to the original polygon. The orange chord through A is for the original polygon. The shaded boxes are overestimates. The observer rectangle was selected after inspecting the bounds at zero tolerance, then certified by exact arithmetic. No optimal tolerance or novelty is asserted.

The supplied image and SVG can be viewed directly. To redraw the SVG, run node envelope_figure.cjs after regenerating the CSV. Setting the environment variable RENDER=1 also produces the PNG if the optional sharp module is available.
