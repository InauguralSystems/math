# Check the signed exterior count at a heading

Status: Proof draft

[Proof, A148](notes/raysweep.md) · [Six-vertex example](examples/raysweep.json)

Run from the lab directory.

```sh
python3 raysweep.py examples/raysweep.json --details
python3 -B -m unittest test_raysweep
python3 review.py --raysweeps raysweeps.pdf
```

Supply a counterclockwise simple polygon and one whole hull gap by its vertex indices as in [A147](LIDJUMP.md). Use a nonempty list `rays` of nonzero integer or quoted rational vectors in the closed angular interval from zero to $270^\circ$. The chord from the initial to final endpoint is the positive horizontal direction. The computation uses a direct similarity taking the endpoints to zero and one, and starts the polygon clock at the initial endpoint.

* The predicted count uses the two endpoint degrees and every inscribed square on the complementary arc with pole in the open gap and nonzero pair. Each square carries its lifted heading from $B$ and the signed Jacobian of A134.
* The direct count solves for three edge clocks with $R=Q+i(Q-S)$ and $S-Q$ a positive multiple of the supplied vector. It checks the exterior region of A148. Continue the direction of $P-R$ as the pole moves from the chord midpoint to $B$ and backwards along the gap. Retain the indicated turn. Compute the sign in coordinates ordered by positive gap clock and positive radial parameter, since the polar change to radius and angle preserves orientation.

The tool rejects cases requiring perturbation, including nonisolated solutions of the auxiliary systems, certain vertex contacts and a prescribed heading at a selected inscribed square. The polygon can have other inscribed squares. This checks the signed calculation at each input heading. It does not infer a continuum of hits from a finite set of samples.
