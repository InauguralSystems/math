# Signed counts at both collapsed ends

Status: Proof draft

[A132 / L155](notes/reflection.md) compares interior and exterior triangle signs and recovers the side table from two exterior readings. Run from the lab directory.

```sh
python3 reflection.py examples/reflection.json --compare --details
python3 reflection.py examples/reflection.json --length 70
python3 -m unittest -v test_reflection test_mixedpath
```

## Fixed-length geometry

Use [the diagonal interval input](MIXEDPATH.md) with a positive simple polygon, rational observer coordinates and a positive rational length. A dash reads standard input. The checker uses the exact triangle determinants in [A118](SMALLTURN.md), reversing their signs to put all three outputs in positive convention. The signed switch numbers in `signed_hits` use **determinant** signs. A131's `visits` use traversal directions.

It checks cancellation on every active portion and on every mixed interval. Where the diagonal arc winding is binary it checks both signed reflections on each circuit. For a binary cut, the three tables `direct`, `recovered` and `outside` list rows `[m,h,j,count]`, omitting zero counts. The first is the signed interior sum, the second uses just the first active sides and A132 (4), the third is the exterior sum with opposite sign to the first. Each `active` row lists the active integer, first pair, second pair and signed count. A singular input can return `regular=false`. The checker skips the reflections when the binary hypothesis fails.

Repeating the [seeded test](SIDELOOPS.md) with `check` from `reflection`, counting only results with a nonempty `catalog`, gives 65 direct comparisons. All 65 had binary labels and 15 had nonempty reconstructed tables.

## Formal loop algebra

An optional `formal` list gives rows `[[a1,a2],[b1,b2],count]` of an integer side table subject to the support restriction. The two pairs are the successive angle defects at the first and second prescribed poles. For this part one may also import `project` and `invert` to work without any polygon. The expected inputs are mappings from ordered pairs of pole pairs to integer counts for `project`, and two mappings from triples `(m,h,j)` to counts for `invert`.

The projection checks the signed difference equation, reflection and the formula for the good side, then recovers every entry using both exterior tables. The supplied formal data exhibit cancellation at the short end. These data are independent of the polygon. Only the geometric test at the cut applies to that polygon, which has inscribed squares.
