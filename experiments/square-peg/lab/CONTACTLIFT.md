# A155 · Checking individual angle increments

Status: Proof draft

Run `python3 contactlift.py examples/contactlift.json --details` or `python3 -m unittest test_contactlift test_observerbase`. The standard-library checker compares the two sides of [A155 §6](notes/contactlift.md) over all integer translates of each supplied cut.

Use a counterclockwise polygon, strictly interior `observers` and nonempty `rays` of argument in $(0,2\pi)$. Coordinates are integers or quoted rational numbers. For example `[-1,-1]` means $5\pi/4$. The row `turn: -1` then means $-3\pi/4$. Each group reports signed degrees and the unsigned number of hits. Zero rows outside the displayed range are omitted.

## Direct count

The [A153](OBSERVERBASE.md) elimination now also permits $R$ on the initial edge before $V$. This case matters for angle tests. At reciprocal aspect $b$ let $v,r$ be the Cramer numerators with common denominator $D$. Form
$$
        P=\big((r-DO)\cdot(v-DO),\ \det(r-DO,v-DO)\big).
$$
Its direction is the final angle relative to the initial one. For requested ray $d$ solve the quartic $H=\det(d,P)=0$ and require $d\cdot P>0$. At these roots the angular derivative has the sign of $H'$. The change from $(p,t,g)$ to the two base clocks followed by $b$ preserves orientation, since switching the last variables and reversing aspect each change the sign. The resulting degree sign is $\operatorname{sgn}(DH')$.

To identify the lift, count crossings of the initial ray along the actual complementary arc. The lower half-plane is open, so departing clockwise from the initial ray immediately decrements the turn. Each predicate is evaluated at the isolated algebraic root by `rootcuts.py`.

## Square comparison

Enumerate the labeled rational squares separately by [A152](FOURGOOD.md). Combine the turn of each arc with the final ray order to test every strict inequality in (8). This requires no trigonometric evaluation. The square prediction has finite support in the integer turn. The displayed range covers that support and all direct contacts.

As in A153, the program can conservatively reject degenerate cells, vertex hits and singular roots. It also rejects coincidences of a selected square and a requested angular ray. This checks signs and actual lifts on examples with squares. It does not test the hypothetical odd arc count on a square-free curve.
