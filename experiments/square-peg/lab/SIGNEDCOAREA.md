# Signed coarea on polar profiles

Run this finite check for [L233 §2](notes/signedcoarea.md) from the lab directory with Python 3.10 or newer.

~~~sh
python3 signedcoarea.py examples/signedcoarea.json
python3 -B -m unittest -v test_signedcoarea
~~~

Use the [return profile format](RADIAL.md#allowing-the-radius-to-reverse) with `knots` given as time-ordered pairs of squared radius $r$ and unwrapped turns $\phi$. Both vary affinely over one time unit per segment. Start at squared radius zero and stay positive at every later knot. The radius may reverse or remain constant. Supply integers, JSON decimals or quoted fractions. A dash reads JSON from standard input.

An optional nonempty `prefixes` list gives rational times from zero to the final knot index. The default checks the whole profile. Each requested prefix ends at its interpolated point. All arithmetic uses exact fractions.

## What the checker verifies

The direct integral sums $(\phi_i+\phi_{i+1})(r_{i+1}-r_i)/2$ over the clipped segments. Separately, the tool splits the level axis at the distinct knot radii of that prefix. On each open band the visits occur in a fixed segment order and their lifts are affine functions of the level. Their signs alternate, with $+1$ on outward and $-1$ on inward crossings. Integrating this signed sum gives `signed_coarea`.

For odd counts leave the first visit unpaired. Pair the rest consecutively. The program integrates $g$, the lift at the first hit, independently along segments reaching new record radii, stopping at level $r(t)$. It checks the identities
$$
 \underbrace{\int_0^t \phi\,dr}_{\text{direct}}
 =\text{signed coarea}
 =\underbrace{\int_0^{r(t)} g(v)\,dv}_{\text{first hit}}
  +\text{paired}.
$$
Here `paired` is the signed contribution of the chosen pairs. The field `paired_cost` integrates their absolute differences individually, splitting each affine difference exactly at any interior zero. Integrating the number of pairs gives
$$
 P=\text{pair mass}=\tfrac12(\operatorname{Var}_{[0,t]}r-r(t)).
$$

The tool computes the supremum $D$ of the absolute differences between **all** consecutive visits, including neighbors outside the chosen pairs. It tests the endpoint limits in every band. A nonzero supremum has a witness giving a band, two zero-based segment indices and a limiting level. The limit may be unattained. Two visits at a knot level with no intervening visit bound an excursion strictly to one side of that level. On this finite profile, nearby levels on that side have consecutive visits approaching the two endpoints. Thus the limits cover such excursions too. A flat segment contributes zero to the integral and contains no consecutive pair of distinct times.

The check verifies $|\text{paired}|\le\text{paired cost}\le DP$, where `observed_bound` is $DP$. When $D\le3/2$, the cost is at most $3P/2\le3\operatorname{Var}r/4$. The primary test `unit_bound_ok` checks $D\le1$, which gives cost at most $P$.

For a Jordan arc the unit bound follows by closing the intervening excursion with each of the two complementary arcs of the level circle. Both closures are Jordan. The difference $d$ in turns between the two visits is nonintegral because the endpoints are distinct. The winding numbers of the closures are $\lfloor d\rfloor$ and $\lceil d\rceil$, each of absolute value at most one. Thus $|d|<1$ for each pair.

## Cancellation example

The [example](examples/signedcoarea.json) travels from squared radius 0 to 3, returns to 1 and goes out to 4. At time $7/3$ the terminal squared radius is 2. The two bands $(1,2)$ and $(2,3)$ contribute $+1/16$ and $-1/16$ to the paired integral. The direct and first-hit integrals both equal 200, while the paired cost is $1/8$. At the earlier and later requested times the signed corrections are $-1/4$ and $+1/4$.

The unit constant is sharp. Take the simple arc with knots
$[(0,0),(2,0),(2,1-\epsilon),(1,1-\epsilon)]$
for $0<\epsilon<1$. It goes out along a ray, almost all the way
around a circle for small $\epsilon$, then in along a second
ray. The pair mass is one and both the absolute correction and
the consecutive supremum equal $1-\epsilon$. The tests use
$\epsilon=10^{-12}$ in both orientations.

Exit 0 (`certified`) means the identities and the $D\le1$ comparison hold on every requested prefix. The older $3/2$ comparison is reported separately in `consecutive_bound_ok`. Exit 1 (`inconclusive`) means a comparison failed. The exact integrals are still reported. Exit 2 denotes invalid input. This checker does not test simplicity, an infinite tail or existence of a square.
