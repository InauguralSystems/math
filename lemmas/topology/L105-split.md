# L105 · Three fixed right angles and a diameter

Status: Proof draft

Depends on: L83, L104

## Statement

On a square-free Jordan curve choose any three marks such that each chord between two marks, used as a side in either direction, puts at least one further corner strictly outside the closed Jordan disk. Such marks can always be chosen using a diameter and a third point on its line or perpendicular bisector.

Count right isosceles triangles with right angle at a mark, one other vertex on the open arc opposite that mark and the remaining vertex on its open complement. Require the fourth square vertex strictly inside the Jordan domain. The sum of these contact degrees over the three marks is odd.

## Argument

The six segments in L104 work with the chosen marks. When the first endpoint is fixed, interchange the corner being tested by counting crossings of the smaller signed distance. The endpoint signs are negative. The two counts at each pivot now agree on triangles having both moving vertices on its opposite arc. Removing them modulo two leaves the stated count.

## Scope

The parity argument extends to an odd number of marks under the corresponding pair conditions. It does not establish that every curve admits marks with even sum.

[Full argument, A82](../../experiments/square-peg/lab/notes/split.md) · [Exact checker](../../experiments/square-peg/lab/SPLIT.md)
