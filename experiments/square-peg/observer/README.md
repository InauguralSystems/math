# Where the square survives

Open Square_Observer.html locally in a modern browser with JavaScript and MathML. All inputs and figures are embedded. The proof drafts are also available as Markdown files. This work does not settle the general square peg problem or establish priority for any lemma.

## Reproduce the mathematics

Use Python 3.10 or newer in the extracted folder, without optimization flags. Only the standard library is needed. Run the following commands separately.

```sh
python3 run.py
python3 tent.py
python3 folded.py
python3 circle.py
```

* run.py reads curves.json and writes observers.csv and models.json. Its text output is recorded in results.txt. The frozen 500-comparison design is in protocol.md. The 20 polygons were already available or specified when the comparison began. This is a deterministic check, with no random-sample or external preregistration claim.
* reader.py calculates the observer bit without calling the square oracle. For each ordered triple of polygon edges containing A, D, C, membership of C imposes a linear equation on the first two parameters. The 135-degree angle at O gives a quadratic on that line. The determinant must be positive to select the correct orientation. The sign of an affine expression at a quadratic root reduces to integer operations by comparing squares when the signs conflict. Every contact counts by location. Nearest-hit visibility is calculated only for a separate control.
* direct.py independently enumerates the two possible diagonal contacts and the sides containing the other two vertices. Linear equations and rational interval checks include endpoint cases. The direct solver checks singular systems by intersecting their feasible polygons and rejects continuous families of positive squares. This is a check for these regular inputs, not a general-purpose solver for singular polygons.
* tent.py compares every exact contact from the direct search with a closed formula on six polygons. Its text output is recorded in tents.txt. folded.py tests the rough two-arc condition. circle.py checks the integer matrices and 16 extremal transverse choices. These are exploratory checks outside protocol.md.
* The articles family.md, cross.md, parity.md and local.md develop the respective arguments. The counts provide finite checks. They cannot prove a degree argument for continuous curves.

In observers.csv, probe is zero-based. The page uses one-based point numbers. The exact squared distance to the boundary is distance2. The number of disks covering O is cover, with truth its parity. Each of contacts, marked and visible counts placements. visible requires the mark and nearest visibility for both A and D. predicted is the inside bit XOR the parity W of marked. The columns drop, unmarked and nearest contain the three control predictions. Curves have different physical scales.

## Optional document rebuild

```sh
python3 build.py
node ui.cjs
node figure.cjs
```

The HTML build requires Pandoc on the executable path. The Node check uses a minimal document interface for the SVG and controls. It exercises all 500 grid selections and both endpoints of the slider for each polygon size. It does not test a real browser layout. The separate figure script produces Observer_Pair.svg. Setting RENDER=1 with Sharp installed allows PNG rendering. Rounded display coordinates have no role in the proofs. The diagrams use the same horizontal and vertical scale. Large polygons have additional magnified views.

