# Square peg experiments

[Run the checks](../../verification/README.md) · [Problem map](../../conjectures/square-peg/README.md) · [Counterexample index](../../counterexamples/README.md)

Each directory documents its own assumptions and replay commands. For an interactive, open the indicated HTML file from a local copy of the repository. The programs and diagrams run offline. Graphs may use rounded coordinates, while the linked scripts specify the arithmetic used for evidence.

| Study | What changes | What the check establishes | Interactive or figure |
|---|---|---|---|
| [Square peg lab](lab/README.md) · Proof draft | Polygonal paths, spiral profiles and based loops | Exact square search and independent checks of sufficient conditions | [Witness inspector](lab/README.md#inspect-squares) |
| [Conformal clocks](conformal/README.md) · Proof draft | Levels, observers and the physical scale of inscribed squares | Polygon obstruction, two spiral constructions, logarithmic endpoint, triangle speed and symbolic controls | [Reproduction](conformal/README.md#reproduction) |
| [Tracking](tracking/README.md) | Refinements and restart rules | 9,793 squares on 87 polygons across the original set and holdout | [Failure plot](tracking/Square_Peg_Failure.png) |
| [Clocks](clocks/README.md) | Clock and permissible refinements | 383 squares across 63 levels, nine continuation certificates and separate triangle controls | [Clock plot](clocks/Square_Peg_Clocks.png) |
| [Degree](degree/README.md) | A shrinking family and a stable witness | Six candidate roots checked numerically, with a separate local argument | [Degree](degree/Square_Peg_Degree.html) |
| [Parity](parity/README.md) | Which pairs of points are measured | Three loop certificates give odd, even and odd selected parity | [Parity](parity/Square_Peg_Parity.html) |
| [Diagonals](diagonals/README.md) | Interior and exterior clocks, symmetry and singular examples | Interval checks for the pointed example, triangle, cusp and ellipse | [Diagonals](diagonals/Square_Peg_Diagonals.html) |
| [Power spiral](spiral/README.md) | Turn window and branch | Rational bounds, numerical cells at four scales and rejection of displaced vertices | [Spiral](spiral/Spiral_Squares.html) |
| [History](history/README.md) | Turns, local sign and disk membership | Exact local counts and a continuous interval test, plus 48 numerical marks on a fixed curve | [One bit](history/One_Bit.html) |
| [Four crossings](crossings/README.md) | Prescribed strips and transverse offsets | 2,825,761 grid choices and a control just below the sufficient length | [Crossings](crossings/Four_Crossings.html) |
| [Circumdisk observer](observer/README.md) | Count all marked contacts or drop information | 500 exact comparisons and three controls, plus [early angle searches](observer/exploration/README.md) | [Observer](observer/Square_Observer.html) |
| [Eligible chords](envelope/README.md) | Polygon enclosure tolerance | 588 rational cases at three tolerances | [Region map](envelope/Envelope_Map.png) |
| [Filled-square observer](hull/README.md) | Use the square interior instead of the disk | 500 paired comparisons and 167 changes of parity | [Audit table](hull/hull_audit.csv) |
| [Chord traversal](traversal/README.md) | Vary the observer, connector, contacts and retained positions | Arrowhead and spiral bounds, polygon controls, false joins, a comb polygon and seven offline views | [Two observers](traversal/L12_bit.html) |

## Interpreting the records

- A replay of fixed data can check a claimed finite computation. A continuation certificate has extra force only within the hypotheses of its accompanying argument.
- The [tracking protocol](tracking/protocol.md), [clock protocol](clocks/protocol.md) and [observer protocol](observer/protocol.md) record what was fixed in those studies. The interactive examples and exploratory searches are not blind validation.
- [Reported fjord and descent experiments](../../conjectures/square-peg/reported-experiments.md) have no original data here. The [fjord audit](spiral/audit.md) is a separate analysis of their assumptions.
