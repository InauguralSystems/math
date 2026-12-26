# C36 · Checking the boxes for the two oscillating graphs

Status: Proof draft

~~~sh
python3 steppeaks.py
python3 -m unittest test_steppeaks
~~~

The [proof](notes/steppeaks.md) gives all-good circular progressions for each upper and lower point separately. A joint cut through the two banks fails at every peak. The example also has squares.

[The checker](steppeaks.py) uses rational arithmetic throughout. It bounds both continuous ranges of the prescribed normalized height $B$, including their common endpoint. It checks the coordinate and height margins on the whole cube about each prescribed center. At the centers it encloses the sine in $[9/10,1]$ and uses the corner bounds for expressions affine in each variable separately. The error estimates then cover the entire cube. The last geometric checks verify the signs used to exclude the vertical direction cuts at all four corners.

For the default radius $1/10000$ and frequency $10^7$, the target heights lie strictly between $3/2$ and $15/2$. The trough is at most $251/250$ and the peak at least $988/125$. The minimum certified phase change on each coordinate interval is $500/251$ turns of the triangular wave. The width of a full trough-to-peak interval is half a turn. A span of $3/2$ suffices for every starting phase.

The options `--frequency` and `--radius` change the positive integer frequency and positive rational cube radius. For the default radius the phase estimate passes at frequency 7,530,000 and fails one below it. Failure only means the chosen estimates do not certify those parameters. The [tests](test_steppeaks.py) also cover excessive radius and use rational points on the unit circle to check the inverse formulas independently.

The script checks inequalities, including the phase drop used to exhibit squares. The fixed point argument for an arbitrary graph point, the interpretation of the direction lifts and the obstruction at joint cuts require the mathematical argument in the note.
