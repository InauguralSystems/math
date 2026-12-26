# L142 · Counting squares between two curves

Status: Proof draft

Depends on: L104, L140

## Statement

Fix a forward gap from the first to the second corner. On a continuous family of positive Jordan traversals count the squares with this gap by the degree of the two remaining signed distances, in family parameter then starting time. If neither end has such a square, the count is the first signed entry table minus the last. The identity retains four endpoint angle defects. Its projection gives L140.

The count from a regular traversal to a round circle at a gap other than a quarter is independent of the path, even after recording chronological order and all eight corner defects. Under global square exclusion this gives intrinsic integers. Increasing-radius exterior and interior conformal levels give opposite tables. Every type except positive cyclic order with all defects zero continues through the quarter.

## Argument

Orient the zero curve of the first distance and count the changes of sign of the second. For path independence deform a path between two circles to circles throughout, using continuously normalized interior maps. To obtain parity under square exclusion, cut the exterior family at a half-lap gap. On a sufficiently close smooth level the four times cluster. The positive cyclic type with zero defects then has a unique labelling with long first gap. Its unlabelled parity is one by continuation to an ellipse. Counting the long gaps in each order gives odd total independently of the odd winding used in L104.

## Scope

The comparison with the two counts of L104 uses its supported loop and triangle relations. If $S=0$, at least three labelled occurrences are forced across the exterior levels at each nonquarter gap, and likewise inside. At least two persist at the quarter. Neither the sign reversal nor the cyclic balances prove $S=D$.

[Full proof, A119](../../experiments/square-peg/lab/notes/levelgap.md) · [Exact band check](../../experiments/square-peg/lab/LEVELGAP.md)
