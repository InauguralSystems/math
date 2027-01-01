# Math

A working collection of mathematical arguments, experiments and counterexamples maintained by Inaugural Systems.

[Contact: contact@inauguralsystems.com](mailto:contact@inauguralsystems.com) · [inauguralsystems.com](https://inauguralsystems.com)

**DOI for all versions** [10.5281/zenodo.25703219](https://doi.org/10.5281/zenodo.25703219) · [Citation metadata](CITATION.cff)

[Prescribed side (PDF)](conjectures/square-peg/Prescribed_Side.pdf) · [Radial arms (PDF)](conjectures/square-peg/Radial_Arms.pdf)

[**Math 1.3.0 release notes**](releases/1.3.0.md)

## [What stays deterministic when both measurements vary?](notes/paired-observations.md)

Two observers can report the same distribution of times and the same distribution of distances, yet disagree completely about which distance goes with each time. [Paired observations](notes/paired-observations.md) gives a criterion for what a report can certify, a four-outcome example and an exact check on 62 primes. [Vary the pairing offline](experiments/paired-observations/pairing.html) · [Replay the checks](notes/paired-observations.md#replay)

## [L292 · Inscribed rectangles with a prescribed side](conjectures/square-peg/Prescribed_Side.md)

On **any simple closed plane curve of finite length**, every length strictly between zero and the diameter is a side of a rectangle with four distinct vertices on the curve. The side length can be chosen in advance. The other side is free, so the theorem gives no prescribed aspect ratio.

[**L292 is Formalized.**](lemmas/analysis/L292-chordaction.md) Lean 4 checks [the whole theorem](lean/L292.lean), including [the local domain lemma](lean/README.md#the-local-domain-lemma). Sections 4–7 of the [paper](conjectures/square-peg/Prescribed_Side.pdf) follow the proof through grid squares, continuous logarithms and a count of chords at the chosen length.

The [Lean proofs](lean/README.md) also include independent arguments for regular $C^2$ curves, including critical lengths, and for [almost every length on finite-length curves](lean/README.md#finite-length-and-almost-every-side-length).

Jonathon McReynolds steered the work. OpenAI Codex, an AI agent, wrote the papers and the Lean proofs. No mathematician has reviewed the papers.

For arbitrary Jordan curves, [L282](conjectures/square-peg/README.md#prescribing-one-side-exactly) gives every sufficiently small positive length. The [switch test](conjectures/square-peg/README.md#can-the-selected-action-switch-between-side-orders) asks how the two side orders can exchange at a common action.

## Square peg problem

**Does every simple closed plane curve contain the four vertices of a square of positive side length?** The general square peg problem remains open.

[Read the problem map](conjectures/square-peg/README.md) · [Standard terminology](definitions/README.md#standard-terminology) · [Browse the 366 lemma records](lemmas/README.md) · [Find a failed argument](counterexamples/README.md) · [Replay the experiments](verification/README.md)

**When do approximate measurements force a square?** The [Lean criterion](conjectures/square-peg/Paired_Cuts_Lean.md) applies to any nonempty compact plane set. If the average error tends to zero and the average size repeatedly stays above a fixed positive threshold, a square of at least that size exists. Each candidate supplies both readings, and both averages use the same weights. The [conditional spiral argument](conjectures/square-peg/Paired_Cuts.md) ([PDF](conjectures/square-peg/Paired_Cuts.pdf)) explains which geometric estimates remain open. [Replay the proofs](verification/README.md#paired-cuts-in-lean-4).

**When does a chord length force a square?** The [L290 proof draft](conjectures/square-peg/README.md#testing-the-invariant-chord-length) gives a square when the invariant length is at least the diameter divided by $\sqrt2$. The [winding walk](experiments/square-peg/lab/HULLWALK.md) tests whole neighborhoods of parametrized curves using the positions of the two added corners.

**How rough can an edge replacement be?** [L291](conjectures/square-peg/README.md#allowing-backtracking-near-a-polygon) gives an explicit tolerance for replacing every edge of a simple polygon by an arc that can double back arbitrarily. The marks stay near the vertices. The bound also gives a minimum size for a square on the new Jordan curve.

**What would a square-free curve have to contain?** Two geometrically distinct rectangles of the **same diameter** on the original Jordan curve, for a set of diameters of positive measure in every $(0,d)$. This is the [L268 proof draft](experiments/square-peg/lab/notes/pairmeasure.md). [L260](experiments/square-peg/lab/notes/densepair.md) also gives density near zero. Their shapes may agree. [L257](experiments/square-peg/lab/notes/twoangles.md) gives different shapes on a set of positive measure wherever the gap between the two selected areas varies.

**Where do the thin rectangles occur?** [L262](experiments/square-peg/lab/notes/tipreturns.md) brings the radial argument back into play. Near each point without a Liouville regular arc neighborhood, a square-free curve would have to contain rectangles of arbitrarily small opening at a positive measure of small diameters. The [distance checker](experiments/square-peg/lab/PEAKRETURN.md) tests one way these arise on a pair of arcs, allowing uniform error in the positions.

**How does the proof handle a rough crossing?** [L266](experiments/square-peg/lab/notes/slicemean.md) rules out small closed curves of possible midpoints around certain point components by comparing two disk averages. [L267](experiments/square-peg/lab/notes/gatecross.md) moves a crossing into arcs where short boundary pieces have small area. [L263](experiments/square-peg/lab/notes/mixsteps.md) keeps the selected angles positive at the exact input diameter during this change. The remaining problem is to force a right angle between diagonals of positive length.

**Can a square keep its selected area and turning as it shrinks?** The [L247 proof draft](experiments/square-peg/lab/notes/graded.md) puts both conditions on the same square on each sufficiently close smooth or polygonal approximation. The integer used to lift the area also corrects the turns of the four tangents. [L248](experiments/square-peg/lab/notes/gradedangles.md) gives a weaker bound for rectangles at a prescribed limiting angle. The missing step is to control cancellation between large individual turns on shrinking squares.

The [local rectangle tests](conjectures/square-peg/README.md#follow-rectangles-across-a-fixed-interval-of-diameters) alone have a counterexample. In [L246](experiments/square-peg/lab/notes/spiralpairs.md) reflected spirals on one square-free open arc realize the required angles and areas at every small scale. The completed curve contains a square. Those particular rectangles accumulate too many turns to pass the new bound. But [L250](experiments/square-peg/lab/notes/cancelturns.md) uses unequal radii to cancel the turns while keeping the area. The stronger local rectangle test still passes. The test on approximating squares fails.

A useful place to begin is the [tracking experiment](experiments/square-peg/tracking/README.md). Following four boundary positions found a square just 1.80% as large as the biggest one on the same polygon. An argument about the square we happen to follow can miss what the curve still contains.

![Tracking the selected square against other solutions on the same curve](experiments/square-peg/tracking/Square_Peg_Failure.png)

The [chord traversal study](experiments/square-peg/traversal/README.md) asks how much history an observer needs to recognize a continuous sweep. L14–L23 cover winding, contact, separation and reconstruction. The counterexamples test the information lost when different chord families give the same reading.

[Inscribed squares and repeated visits to circles](conjectures/square-peg/Radial_Arms.md) presents L37 as the main theorem, with the single-visit case L33 and a separate extension L233. The [PDF builder](experiments/square-peg/lab/README.md#build-the-review-pdf) typesets the proof and diagrams the pairing of crossings.

The [square peg lab](experiments/square-peg/lab/README.md) contains the new **Proof draft** records and their developer tools. It searches polygonal paths for exact squares, displays the witnesses offline and checks sufficient conditions on winding arcs. It also tests [continuous redraws](experiments/square-peg/lab/notes/persistence.md). Read the [radial arm argument](experiments/square-peg/lab/notes/radial.md), the [equal-radius extension](experiments/square-peg/lab/notes/fibres.md) and the [boundary angle test](experiments/square-peg/lab/notes/endpoint.md).

The [conformal clock study](experiments/square-peg/conformal/README.md) tests whether square size can be read from an interior observer. Its two spiral examples separate collapse of one square, survival of another and divergence of hyperbolic distance. The polygon certificate rules out a size bound shared by all curves.

## Reading the evidence

| Label | Meaning |
|---|---|
| Standard | An established tool or direct application with its hypotheses stated. |
| Elementary | A short derivation supplied here. |
| Proposed | A question or strategy awaiting an argument. |
| Proof draft | An argument awaiting independent review. |
| Experimental | A finite observation with a stated scope. An external report without original data is labeled separately. |
| Refuted | An example contradicts the specific claim as stated. |
| Verified | An independent mathematical review is recorded against a specific revision. |
| Formalized | A proof checks in a named proof assistant with a recorded toolchain, assumptions and command. |

Lean 4 formalizes both parts of L292, covering [regular smooth curves](lean/L292/Smooth.lean) and [every length strictly between zero and the diameter for curves of finite length](lean/L292.lean). No entry currently carries the Verified label. Running a program checks the particular computation described in its documentation. It cannot promote a proof draft.

## Working in this repository

- Use the [definitions](definitions/README.md) to translate between historical conventions.
- Give each claim a stable ID, a plain-language reading, hypotheses, dependencies, proof or missing step, and a failure case where available. Cite the source of borrowed results. The IDs make no claim of priority.
- Keep the inputs, code, expected outputs, controls and known limitations together in the [experiment index](experiments/square-peg/README.md). Record revisions to a test separately from the original observations.
- When a claim fails, keep the example and name exactly which inference it defeats. Link the replacement argument back to the example.
- Use `python3 verification/check.py --index-only` for a short consistency check. Use `python3 verification/check.py` for all fourteen replay suites.

The organization draws on [OpenAI's public math collection](https://github.com/openai/math), especially its distinction between manuscript records and formal proof artifacts. The records here belong to this project. Source links in each note identify the applicable mathematical literature.

## Licenses

The code is available under the [MIT License](LICENSES/MIT.txt). The papers and their original figures are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [license details and third-party notices](LICENSE.md).
