# Exterior sides through an interior point

Status: Proof draft

[Proof](notes/sight.md) · [L134](../../../lemmas/topology/L134-sight.md) · [Example](examples/sight.json) · [Prescribed diagonal comparison](SPLITPOLE.md)

From the lab directory run

```sh
python3 sight.py examples/sight.json --details
python3 -m unittest -v test_sight
python3 review.py --outside outside.pdf
```

Supply a simple counterclockwise `polygon` with rational coordinates and a strictly interior point `observer`. Use `-` for JSON on standard input. No support marks are needed. Exact quadratic irrational values in the output use `a+(b)*sqrt(d)`.

## Reading a contact

The checker compares the two faces in A111 §4. For each face $B,C$ are on the curve, $A=B+i(C-B)$, $H=C+i(C-B)$ and $O=B+t(A-B)$ with $0<t<1$.

* On face `A` the corner $A$ is on the curve and $H$ is inside. On face `H` the corner $H$ is on the curve and $A$ is outside. Thus the exterior order $U,P,Q,R$ is $B,C,H,A$.
* `times` lists the clocks of $B,C$ and the third boundary point in edge units from zero. `fraction` gives $t$.
* `labels` gives the tuple in A111 (4). `passes` tests its first and second pair for zero. On face `A` the field `jump` records how many whole turns the lift toward $O$ adds to the lift toward $A$ at base $B$.
* `odd_labels` lists the tuples of odd multiplicity, which the program requires to agree on both faces. The three pass counts refer to the exterior face. The output counts actual isolated hits before parity reduction.

## Method and limits

For each choice of three edges the boundary equations are linear in the three local clocks. Intersect the solution line with the unit cube. On this line $(O-B)\cdot(C-B)=0$ has degree at most two. Solve it in rational or real quadratic arithmetic, recover $t$ by projection and verify both vector equations exactly. Closed polygon paths compute the winding and angle lifts.

The checker returns `regular` set to false on a detected square with $O$ on the tested side, a selected vertex hit, or a multiple incidence root. It also stops conservatively on dependent edge constraints or an identically zero observer equation, even when further analysis might eliminate that triple. It tests the two faces alone. A polygon can have squares elsewhere, so the count for a particular observer need not continue to another one.

For the example at $(3,1)$ there are nine hits on each face. Four exterior hits pass both tests and five pass one. A single interior hit has nonzero `jump`. At $(2,0)$ there are four interior hits and six exterior hits. Every tuple has even degree in that case.
