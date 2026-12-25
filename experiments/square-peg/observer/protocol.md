# Blind check using exact arithmetic

Frozen before running the two counts together. Use all 18 inputs up to 32 edges in the two previous polygon suites, plus two concave polygons with deep inlets. For each use the same 5 by 5 grid, x = 15971 i + 1787 and y = 13741 j − 997 for i,j from −2 to 2. Keep the original integer units. No tuning or selection by predicted answer.

* Primary comparison. Count oriented 135-degree contacts at A and D whose completed C lies on the curve and B is in its interior. XOR the count parity with the interior bit of O. Compare to the parity of a complete, independent enumeration of geometric square circumdisks covering O. Predict zero disagreements in regular cases. Also check the lower bound on every individual covering square.
* Controls. Drop all triple contacts. Keep all contacts without classifying B. Also try restricting A and D to the nearest intersections on their rays from O while keeping the original tests at B and C. These controls test information loss. The last control gives no alternative theorem for a modified region.
* Degeneracies. Halt or flag on endpoint hits, nonisolated solutions, actual boundary squares, an observer on the curve or a contact of uncertain multiplicity. No random resampling to repair inconclusive placements.
* Orientation. Count each square once, including squares out of the traversal order. The physical units vary between polygons. The test checks a mathematical identity, with no timing claim or population estimate.
