# Signed crossings of two lines

Status: Proof draft

[Proof, A142](notes/legcross.md) · [Record L165](../../../lemmas/topology/L165-legcross.md)

Run in the lab with Python 3.10 or later.

```sh
python3 legcross.py examples/legcross.json --details
python3 -m unittest test_legcross
python3 review.py --legcrossings legcrossings.pdf
```

Use a counterclockwise simple polygon. Give the two original vertex indices of a hull gap in `gap`. Choose `pivot` as `A` for the initial vertex or `B` for the final one. The rational clocks in `clocks` specify $S,Q$, counted from the initial vertex in units of one edge. Both must be on the open gap. They must give a positive square $V,S,Q,R$ with $R$ in the open pocket.

The checker measures the turns in the original disk and the pocket separately, using a path to $R$ through the pocket. It also intersects each specified subarc with the directed line $C+t(R-C)$. A negative-to-positive crossing of $\det(R-C,Z-C)$ counts $+1$. A collinear run counts once according to its two outside signs. A touch that returns to the original side contributes zero.

* `S on VR` and `Q on VR` use the subarc from the named point to the other end of the gap.
* `S on QR` uses the subarc from $S$ back to $A$ when $V=A$ and $S$ precedes $Q$ on the gap.

The output compares the signed sums for `near` ($0<t<1$) and `far` ($t>1$) with A142 (1), and compares the near sum with the pocket turn in (2). The field `inside_at` gives a strict interior sample on the near segment if one exists. With `--details` each crossing includes its interval of line parameters.

In the [example](examples/legcross.json) the near and far counts vanish for both readings on $VR$. On $QR$ the counts are $-1,+1$ with crossings at $1/2,8/5$. This tests a supplied triangle. Use [A140](GAPRETURN.md) to search for returns on a polygon.
