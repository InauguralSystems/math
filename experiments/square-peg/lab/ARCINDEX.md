# Where the square meets the marked arcs

Status: Proof draft

[Full argument](notes/arcindex.md) · [L107](../../../lemmas/topology/L107-arcindex.md) · [Example](examples/arcindex.json)

```sh
python3 arcindex.py examples/arcindex.json
python3 -m unittest -v test_arcindex
```

Use the [split contact input](SPLIT.md), including its optional marks in edge times. An arc label is the index of its first mark, numbering from zero and wrapping around at the end. The tool runs the split test and independently enumerates exact square cells with the [component algorithm](COMPONENTS.md). Enumeration can cost up to the fourth power of the edge count.

For each square, read the four arc labels in positive geometric order. Sum the four least absolute signed changes modulo the odd number of marks, then divide by the number of marks. The result is the winding of the walk around the origin. At a marked vertex the tool checks both assignments. The winding is independent of all choices if there are no split squares. If the split checker finds a split square, the report contains a positive-size witness with a choice giving nonzero winding. If perpendicular diameters already give a square the program returns that square before assigning marks.

The output keeps one representative per cyclic orbit among all solution cell vertices. Only samples with nonzero winding are listed. With no split squares, winding is locally constant and therefore constant on each connected square cell. On a continuum, the displayed samples need not include all possible arc patterns. The tool compares orbit parity only for isolated solutions in open edges with no split square. In that case each affine system has full rank, since an interior solution of a singular system would give a segment of solutions. A zero winding for a given square only says that the square fails this particular location test.

The example uses the same marks as the split test. Five of fifteen orbits wind. The unit tests also compare the criterion using one side to the integer winding formula on all four-label words of lengths four over 3, 5, 7 and 9 arc labels.
