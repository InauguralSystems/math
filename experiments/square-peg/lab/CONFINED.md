# A83 · Testing both projections of a single charged component

Status: Proof draft

[Argument](notes/confined.md) · [L106](../../../lemmas/topology/L106-confined.md) · [Example](examples/confined.json)

On a contact with two bad vertices, the two vertices cannot be supported. This checker asks whether one charged observer component can fit both prescribed nonsupport arcs and whether the good vertex can approach each extreme point of the hull. The underlying implication assumes a square-free Jordan curve.

Run from the lab directory with Python 3.10 or newer.

```sh
python3 -B confined.py examples/confined.json
python3 -B confined.py - < examples/confined.json
python3 -B -m unittest -v test_confined
```

## Data and result

Supply a simple `polygon` or `xy`. A repeated closing vertex is optional. Use integers, decimals or quoted fractions. The checker reports the original orientation and computes in counterclockwise order starting at vertex zero. Times use one unit per edge. The optional interior `observer` is passed to [A79](CHARGED.md), which can adjust it to avoid exceptional lines. All three multipliers are fixed. Rational results may appear as strings.

Use geometric order $U,P,Q,R$ as in [A81](ROUTE.md). Each case assigns the two bad vertices to $B,X$ and the remaining boundary point to $V$. In all three cases $V=B+\lambda(X-B)$.

| Observer | B | X | V | $\lambda$ |
| --- | --- | --- | --- | --- |
| T+ | U | Q | P | $(1-i)/2$ |
| B+ | P | U | Q | $-i$ |
| B− | P | Q | U | $i$ |

* `arcs` lists the maximal open runs off the hull, each with start and end vertex indices, in forward clock order. The `large` flag tests whether the arc diameter is **strictly** greater than $(\sqrt2-1)$ times the polygon diameter.
* In each case the two entries of `arcs` index the runs prescribed for $B,X$ respectively. Only identical or adjacent runs can share a collapse point, so the other pairs are omitted.
* `first` and `second` give indices of charged components with the respective projection confined to its run. `common` is the intersection of these lists. The numbering agrees with A79 for this observer.
* `size_possible` requires the strict test on at least one arc and the weighted inequality A83 (2) applied to the two arc diameters. The strict inequality uses the fourth corner of a limiting contact. It is applied to the nonsupport arcs, not imposed on an arbitrary charged component.
* For a surviving pair, `probes` checks every extreme vertex of the convex hull as a possible limit of $V$. A common endpoint of the two closed arcs allows a collapsed limit. At every other probe a noncollapsed solution needs both bad vertices in their **open** arcs and the fourth corner $R$ strictly inside. A successful noncollapsed probe lists times for $B,X$ and coordinates for $R$.
* `possible` means the case passes these necessary tests. A true `two_bad_excluded` means no such case survives. Under the hypotheses of A83 this would eliminate the two-bad contributions. It does not eliminate a class with one bad vertex or the zero-defect side count. Success at individual probes does not supply a connected family. The checker does not decide whether a square exists. Input and file errors exit with code 2.

## Why the checks are exact

Combine the maximal runs from [A78](LOCALIZE.md) with the connected open endpoint projections computed by A79. If a projection misses all supports, a single sample point determines the unique maximal run containing it. For distinct adjacent arcs check the angular sheet against their order at the common endpoint. Compute squared arc diameters from the vertices of the closed polygonal subpath. Compare radicals by squaring only after checking signs.

For each probe solve the two affine equations on every pair of arc edges by determinants. At rank one, parameterize the solution interval by the first edge time. The fourth corner varies affinely. Cut at each boundary line crossing, also using endpoint coordinates for overlaps. Check all cuts and intervening midpoints. On each open interval where the fourth corner is interior, the two angular tests are constant. For each candidate base, join each of the other two boundary vertices to $R$ through the polygon interior and close by the straight chord. Following [A79](CHARGED.md), count winding around the base using these paths through trapezoid means and seams. The base is bad exactly when at least one winding is nonzero. Indeed with both windings zero the lifted differences from the ray to $R$ are the principal ones, placing the three rays within the geometric right angle.

## Controls

In the pentagon example the runs go from vertex 0 to 2 and from 2 to 4. For B− with those runs in that order, the first projection test allows components 0 and 1. The second allows only component 0. This common charge survives the diameter tests, but probes at vertices 0 and 4 fail because the fourth corner cannot be interior. Vertex 2 allows a common collapse. The tests also include a separate two-slit polygon with an actual noncollapsed probe having both prescribed vertices bad, and an edge pair with a full interval of solutions.
