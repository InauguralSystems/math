# Can one bit keep a square from shrinking?

Open One_Bit.html in a browser. All data, equations and controls are embedded. The diagrams use rounded coordinates. Set the adjustment to +0.000002 and move the scale slider to the right. The local view increases its magnification until the last step, where the limiting curve has a straight diameter. Change the adjustment at any positive scale to see where the two local squares switch groups.

The interactive page contains the three proof drafts in pair.md, history.md and fixed.md. The earlier spiral estimates used for the sign calculation are in original_bounds.md. The general deformation argument applies to one marked square. It gives no conclusion about the survival of all other squares.

## Reproduce the checks

Work in an extracted copy of the archive. Run Python with assertions enabled. The first three scripts need only the Python standard library. The numerical tests use NumPy. The last test uses Node with a minimal document interface. It checks the control logic and generated SVG markup, without simulating browser layout.

```sh
python3 local.py
python3 slab.py
python3 crossing.py
python3 shrink.py
python3 branches.py
python3 original_bounds.py
node ui.cjs
```

Compare stdout with results.txt. The build used Python 3.12.16, NumPy 2.3.5 and Node 24.24.0. Floating-point residuals and finite-difference errors may vary across systems.

* local.py enumerates ordered squares on the four modified diameters by exact arithmetic and rewrites ordered.csv. The cap adds one large square by the argument in pair.md. The edge numbers in the CSV start at zero. Each row describes one geometric square. Side lengths are stored as exact squared fractions.
* slab.py checks the entire continuous crossing interval with integer bounds. The unit of arcs.json is one millionth, and the marked x displacement is twice the integer interval amplitude in those units. Any undecided system fails the check.
* crossing.py checks seven individual settings. The two extremes are wider than the interval certified by slab.py.
* shrink.py checks 48 designated squares on the one fixed twisted diameter and rewrites contacts.csv. The infinite sequence is justified by the construction in fixed.md. This test does not enumerate all squares.
* branches.py compares both branches in specified spiral cells using original.py. This part is numerical. The largest batch has 216,000 pairs. The batches overlap. Run python3 original.py separately for side ranges and a displaced-vertex control.
* original_bounds.py checks rational inequalities used in the earlier proof draft. It does not check the logical deductions.
* ui.cjs exercises 84 interface states and reset.

## Optional regeneration

The exact tests use the integer fixtures in arcs.json as given. To regenerate them from the design, run python3 mesh.py in a separate copy and compare the integer file. The generation step uses floating-point interpolation and seeded perturbations.

Run python3 build.py with Pandoc 3.1.11.1 on PATH to rebuild One_Bit.html from layout.html, html_data.py, the frozen fixtures and the three Markdown drafts. The page uses native MathML. No remote resources are required to view it.

