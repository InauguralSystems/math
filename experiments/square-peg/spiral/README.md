# Two squares on the same turns

Open Spiral_Squares.html in a recent browser with MathML support. It is self-contained. JavaScript is used only for the drawing and turn controls. Each drawing is scaled separately. Use its numerical side value for comparisons. The three sections below the controls can be expanded independently.

* spiral.md contains the proof draft for the two branches on a specified spiral arm, the stability estimates and the numerical test. All offsets are relative to the first vertex, measured in turns. The analytical count is restricted to those boxes. The proof of stability allows a different choice of phase boxes.
* audit.md checks the compactness argument, descent and the proposed noisy fjords, including a counterexample to guaranteed simplicity with arbitrary mouth motion. No original polygon seeds, base coordinates or descent code were available to reproduce the reported counts.
* annulus.md gives a separate order argument for compact separating components and lists the sources. Half-turn invariance is still a separate question.

These are unrefereed arguments. They leave the general square peg question open. The cited phase construction is credited in the notes. No priority claim is made.

## Reproduce the checks

From the extracted folder, run the following without Python optimization flags.

```sh
python3 bounds.py
python3 test_cells.py
```

The first uses only the Python standard library. It tests rational inequalities and sufficient conditions used in the arguments. In particular it checks an upper bound for the displacement needed to superimpose the two specified polygon children. It does not build a polygon with exponentially many segments.

The second requires NumPy (tested with 2.3.5). It iterates the two phase maps at scales 50, 100, 500 and 1000. It recomputes the complex vertices directly from their times and evaluates both original square equations. It also checks the integer offsets, branch, time ranges and scale bounds. It moves one vertex by 0.001 turn in the last batch for each scale and sign and requires rejection. The expected output in results.txt can vary slightly with floating-point implementations. Run `python3 test_cells.py 50` for a quick check.

To probe how far the bounds extend, run the following separately. It is expected to fail the face-sign assertion.

```sh
python3 -c 'import bounds; bounds.spiral(bounds.F(1,100))'
```

At a 1% allowance in squared radius the upper estimate on the high face becomes positive. The proof uses 0.5%. A failed sufficient bound does not show that such a perturbation actually removes squares.

## Rebuild the document

```sh
python3 build.py
```

This uses Pandoc on the command path (tested with 3.1.11.1). It embeds the three Markdown sections as HTML with MathML in layout.html. The resulting document is Spiral_Squares.html. The HTML runs its own JavaScript version of the numerical map. The numerical checker and exact arithmetic tests do not need Pandoc or a browser.

With Node.js installed, `python3 check_cross.py` compares the embedded JavaScript with Python at 72 combinations of scale, branch and offsets, using a minimal simulated document. This tests the calculation without reproducing a browser layout.
