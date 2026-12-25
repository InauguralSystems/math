# Which squares survive?

This is a proof draft and an experiment about inscribed squares on simple closed plane curves. It gives sufficient conditions for stable groups and necessary conditions for their failure. The general square peg problem remains open. No claim of priority or independent peer review is made.

## Start here

Open [Square_Peg_Diagonals.html](Square_Peg_Diagonals.html) locally in a browser with native MathML. The three demonstrations run locally. The seven expandable sections contain proofs, source links and limitations. The diagrams use floating point to display examples. The claims about all offsets come from the arguments in the text.

* [conformal-barrier.md](conformal-barrier.md) derives the two diagonal tests and the connectedness obstruction. Section 7 connects the smaller of the two diagonal gaps to the original maximum-separation statistic. Section 8 concerns a compact component invariant under interchanging opposite vertices. Its conclusions are conditional on the existence of that component.
* [controls.md](controls.md) gives the arithmetic for the pointed curve and the exact triangle example.
* [radial-criterion.md](radial-criterion.md) tests a different selection using an interior reference point. Its general count includes every traversal order.
* [rank-extension.md](rank-extension.md) examines families with singular configurations under extra regularity and rank hypotheses.
* [lens-proof.md](lens-proof.md), [spiral-extension.md](spiral-extension.md) and [analytic-tie.md](analytic-tie.md) give arguments for particular spiral families. Read the hypotheses of each before applying a criterion.

An isolated odd group guarantees a nondegenerate square and persists as a group under sufficiently small perturbations. An even count for one selection cannot exclude squares. A connected set of configurations reaching collapse is a necessary condition for failure of odd isolation in the specified deformations. Whether this condition can be used to resolve the general case is unknown.

## Replay the checks

Run the following with Python 3.10 or later and the standard library. Leave assertions enabled.

    python3 check.py

The checker verifies the sharp example's two endpoint brackets, slopes, width residuals, side and abscissa bounds. It also checks the three triangle readings and inequalities for the cusp and ellipse examples. The arithmetic uses enclosing intervals with integer endpoints and explicit Taylor remainder bounds. The continuity, transversality, parity and complex analysis arguments are mathematical proofs to review separately. The checker does not formally verify these arguments.

Run `node view.cjs` with Node.js 18 or later to exercise 3,003 slider states and the presets in a simulated document.

## Optional rebuild

The HTML is already included. To regenerate it from the seven Markdown files and the interface templates, run the following in this directory using a POSIX shell and Pandoc. The reference build used Pandoc 3.1.11.1.

    for i in conformal-barrier controls radial-criterion rank-extension lens-proof spiral-extension analytic-tie
    do
      pandoc -f markdown+tex_math_single_backslash -t html5 --mathml --wrap=none "$i.md" > "$i.part"
    done
    python3 ui.py

The generated .part files are temporary. The document needs no external scripts, fonts or images.
