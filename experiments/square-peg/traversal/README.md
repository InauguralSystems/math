# Which observations force a continuous chord family?

A chord can pass every local test and still belong to the wrong family. Start with [the two-observer demonstration](L12_bit.html). At the marked setting the green and orange bases point in different directions, but the first observer has the same coordinates in both squares. Switch to the second observer to see the families separate. The [construction](L12_bit.md) explains the exact match and the interval checks.

These are experiments and proof drafts for [L12](../../../lemmas/topology/L12-eligible-chord-sweep.md) and [L14–L23](../../../lemmas/README.md). Each counterexample targets a specific inference. The square peg question remains open in this project.

## New connector tests

[The comb polygon](Comb.md) gives a proposed counterexample to choosing one normalized connector shape for each curve and observer. [Move the observer and inspect both joins](Comb.html) to see how the physical endpoints change at identical readings. [The criterion and arrowhead control](Connector_criterion.md) give a positive example, the precise bit needed when the shape can vary, and a cusp where an additional diameter bound matters. [Prescribing the depth ratio](Depth_directions.md) restricts the observer test to one connected component under the square-free hypothesis. These arguments are proof drafts.

## Conventions

Start with two distinct boundary points $P,Q$ in that order. Complete the square to the left of $P\to Q$ with corners $R=P+i(Q-P)$ and $S=Q+i(Q-P)$. The gap $g$ measures the forward boundary arc in laps. A strict sweep is a continuous family whose gaps tend to 0 and 1 at opposite ends, with $R,S$ interior throughout. Weak chords allow both corners in the closed domain. A weak crossing is a connected set meeting both ends of the closed parameter cylinder. The precise distinction appears in [the boundary note](L12_boundary.md).

The arrowhead notes use $D,A,C,B$ for $P,Q,R,S$. Check each note's sign convention for distance. The separator and sampling scripts use positive depths inside. The supplied parity draft uses negative signed distance inside. Error bounds on redraws compare corresponding parameter values.

## Experiment guide

| Question and notes | Offline view | What fails or survives |
|---|---|---|
| [Can depth ratios detect a sweep?](Arrowhead_Review.md) | [Supplied wedge construction](supplied/Narrow_Arrowhead.md) | Complete local ratios can coexist with an excluded interval of directed gaps. |
| [Do gap and winding determine the family?](L12_Notes.md) | [Two spiral families](L12_spiral.html) | The families collectively attain every gap, with equal winding pairs. An angle barrier keeps the ends apart. |
| [Can one bit distinguish the ends?](L12_coupling.md) | [Adaptive separator](L12_explorer.html) | A gap threshold depending on the midpoint works on the spiral. A separate polygon defeats every choice of two boundary markers for the proposed test. |
| [Can a weak crossing always be made strict locally?](L12_boundary.md) | [Single contact and faster spiral](L12_contacts.html) | Two strict branches can meet at a compulsory weak contact. A faster spiral defeats the proposed endpoint test while retaining an exterior loop. |
| [What does a repeated 45° match imply?](L12_returns.md) | [Return and signed area](L12_match.html) | The same endpoint match permits positive, negative or zero area. Finite alternation alone cannot force double contact. The infinite examples have separate tails. |
| [Can a connector miss a point?](L12_joint.md) | [Polygon and spiral](L12_joint.html) | The straight bases cover the spiral interior. A bent connector misses an interior point. A polygon gives the appearance of a full turn at one observer. |
| [Does more history prevent a false join?](L12_bit.md) | [One or two observers](L12_bit.html) | The two bases agree in gap, length, frame position and full lifted angle at one observer. The change in the endpoint $Q$ exceeds one side length. |

## Replay

From the repository root, use Python 3.10+ with assertions enabled and Node.js 18+. This suite uses only their standard libraries.

```sh
python3 verification/check.py --suite traversal --verbose
```

To inspect individual cases, run any script below from this directory with `python3 -I`, or run the JavaScript checks with `node ui.cjs` and `node comb_ui.cjs`. Open the HTML files locally with JavaScript enabled. Each is self-contained.

| Script | Reference results and checks |
|---|---|
| [ray_replay.py](ray_replay.py) | [Ray counts and two triangle controls](Ray_replay.md). All 16,000 boundary checks and 19,200 observer checks passed. The replay also checks individual square orbits and open edge intervals. |
| [supplied/narrow_arrowhead.py](supplied/narrow_arrowhead.py) | Seed 1. All 6,000 and 2,000 sampled triples pass in the two angle ranges. The wider control had 635 failures out of 1,500. The script requires a positive control failure count. |
| [arrowhead_certificate.py](arrowhead_certificate.py) | Seven geometric squares. Of 64 cells, 48 are nonempty at coordinate errors 0 and 1/2000 and 52 at 1/50. The excluded gap intervals are respectively [1/2, 2/3] and [11/20, 13/20]. |
| [L12_check.py](L12_check.py) | The two eligible families overlap in gap. The angle and arm tests finish in 1,104 boxes including parents. |
| [Adaptive_separator.py](Adaptive_separator.py) | The adaptive graph uses 1,698 chord and 1,024 boundary samples with enclosures between them. Matched uniform error up to 1/200 is allowed. |
| [Spiral_markers.py](Spiral_markers.py) | Two marker intervals, six transition exclusions, 546 boxes including parents. |
| [Marker_counterexample.py](Marker_counterexample.py) | A separate polygon with 60 half-edges defeats the marker rule. Its constant gap 599/600 is blocked. |
| [L12_contacts.py](L12_contacts.py) | The polygon has a compulsory single contact. The faster spiral has a forbidden loop covered by 518 closed intervals. |
| [L12_returns.py](L12_returns.py) | Checks both orders of 2, 5, 12 and 32 contacts, four root brackets and 101 rational area comparisons. |
| [L12_joint.py](L12_joint.py) | Checks 0, 1, 2, 7, 16 and 32 polygon return pairs. For the bent connector, 1,549 boxes including parents give 462 terminal misses and 317 exterior-corner tests, with matched error up to 1/100. |
| [L12_bit.py](L12_bit.py) | The false join has gap about 0.329447 and side about 0.508794. An additional 1,024 boxes cover the near-tip parameter range when the length and gap equalities are dropped. Reuses the polygon and connector checks. |
| [ui.cjs](ui.cjs) | Exercises all six views with a simulated document, including 801 gap settings for each observer in the last view. Checks the calculations and control behavior only. |
| [arrowhead_connector.py](arrowhead_connector.py) | 64 cells and 3,466 terminal triangles. A circular connector misses a closed observer box of radius 1/1000 with matched curve error up to 1/2000 per coordinate. |
| [comb_check.py](comb_check.py) | Verifies simplicity of the 75-edge polygon and an inscribed square. Checks 4,008 sampled strict bases in 282 observer cases, including both reflections, exact joins, a sign bracket in the middle region and offsets down to $10^{-24}$. These are finite controls. |
| [comb_ui.cjs](comb_ui.cjs) | Checks both joins at 91 settings of the observer slider, including coordinates and strict interior tests. It also checks the [static figure](Comb_join.svg). Regenerate it from this directory with `node comb_ui.cjs --write`. |

The box totals describe the work of a particular subdivision. The bounds, including the coverage between samples, are the mathematical evidence. Read the corresponding notes for strict inequalities and hypotheses. The spiral scripts share some interval arithmetic. Repeated calculations using it do not constitute independent validation. The JavaScript and seeded arrowhead samples use floating point. The ray counts use rational arithmetic. The arguments about arbitrary continuous curves still require mathematical review.

## Sources

The traversal series records Jonathon McReynolds's observer investigation with AI assistance. The implication from a hypothetical square-free curve to a strict sweep uses [Hugelmeyer, proof of Theorem 1, page 6](https://arxiv.org/pdf/2301.01340#page=6), before the outward perturbation. The narrower conclusions in this directory have their own scope.

The supplied [arrowhead](supplied/Narrow_Arrowhead.md) and [ray-counting](supplied/Ray_Casting.md) drafts identify themselves as AI-written and unreviewed. The [illustration](supplied/narrow_arrowhead.png), [arrowhead sampler](supplied/narrow_arrowhead.py) and [ray-counting script](supplied/ray_casting.py) are included unchanged. The [four-seed replay](ray_replay.csv) reproduces section 5 of the ray-counting draft. The [arrowhead review](Arrowhead_Review.md) and rational checker address specific consequences separately.
