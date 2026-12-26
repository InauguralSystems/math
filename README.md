# Math

A working collection of mathematical arguments, experiments and counterexamples maintained by Inaugural Systems.

## Square peg problem

**Does every simple closed plane curve contain the four vertices of a square of positive side length?** This repository does not resolve the question.

[Read the problem map](conjectures/square-peg/README.md) · [Browse the 248 lemma records](lemmas/README.md) · [Find a failed argument](counterexamples/README.md) · [Replay the experiments](verification/README.md)

The [current proof drafts](conjectures/square-peg/README.md#follow-rectangles-across-a-fixed-interval-of-diameters) lead to a local test. On a curve without a square, [L244](experiments/square-peg/lab/notes/pointangles.md) predicts one point whose every neighborhood contains genuine rectangles at a positive measure of arbitrarily small scales. For each selected scale, every sufficiently close polygonal approximation of that arc must have a nearby rectangle with a prescribed signed area modulo the enclosed area. [L243](experiments/square-peg/lab/notes/samecomponent.md) explains how the same component of rectangles survives different tests. The missing step is to show that these requirements force a square.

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

No entry currently carries the last two labels. Running a program checks the particular computation described in its documentation. It cannot promote a proof draft.

## Working in this repository

- Use the [definitions](definitions/README.md) to translate between historical conventions.
- Give each claim a stable ID, a plain-language reading, hypotheses, dependencies, proof or missing step, and a failure case where available. Cite the source of borrowed results. The IDs make no claim of priority.
- Keep the inputs, code, expected outputs, controls and known limitations together in the [experiment index](experiments/square-peg/README.md). Record revisions to a test separately from the original observations.
- When a claim fails, keep the example and name exactly which inference it defeats. Link the replacement argument back to the example.
- Use `python3 verification/check.py --index-only` for a short consistency check. Use `python3 verification/check.py` for all fourteen replay suites.

The organization draws on [OpenAI's public math collection](https://github.com/openai/math), especially its distinction between manuscript records and formal proof artifacts. The records here belong to this project. Source links in each note identify the applicable mathematical literature.
