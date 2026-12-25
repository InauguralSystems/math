# Narrow slabs at opposing height records

Status: Proof draft

[Full argument](notes/stagger.md) · [L96](../../../lemmas/geometry/L96-stagger.md) · [Example](examples/stagger.json)

Run from the lab directory with Python 3 and its standard library, using the local [polygon validator](COMPONENTS.md), [tip geometry](TIPS.md) and [first-hit utilities](TANDEM.md).

```sh
python3 stagger.py examples/stagger.json --witness
python3 stagger.py - < examples/stagger.json
python3 -m unittest -v test_stagger
```

## Input

Supply a simple closed `polygon` or `xy`, two distinct zero-based vertex indices under `tips`, and a nonempty list of closed level pairs `ranges`. Each range $[a,b]$ must satisfy $0<a\le b<1$. The checker covers every real level of the specified ranges. Use a singleton to test just one level. Either traversal orientation works, and the closing vertex may be repeated. Integers, decimals and rational strings are accepted.

The two open arms must lie strictly on opposite sides of the chord between the tips. At both endpoints the sector aperture may be at most $90^\circ$ and no equal-radius perpendicular contacts are allowed. These conditions are tested on the entire polygon. The ordered tips are normalized to $(0,0),(1,0)$ by a direct similarity. Heights are absolute distances from the chord line. Horizontal distances $r$ are measured from the tip under consideration. Both are in units of chord length, with arm names fixed in the input frame.

## Output

Read each arm away from a tip. At the first hits of $r=R$ let the heights on the upper and lower arms be $u,v$. A weak record means the hit height is at least every earlier height on that arm.

* `lower_record` lists levels where the lower arm makes a weak record and **no** point on the upper prefix has both $R-u-v\le r<R-u$ and height at least $u$.
* `upper_record` exchanges the roles, using $R-u-v\le r<R-v$ and height at least $v$ on the lower prefix.

The intervals include a `left_closed` and a `right_closed` flag. Either endpoint can be open. A single equality can also be an entire interval. The optional `sample` gives one violating level with the directed first-hit edges and fractions on the record and responding arms, their heights and prefix maxima, and the required slab. The right end of this slab is always excluded.

One failure suffices to exclude a tip. If `both_excluded` is true the proof draft gives a positive cyclic square. The two tips need not use the same range or the same arm. With `--witness` the program then searches for an exact ordered square in the input coordinates. If the tests are inconclusive, a possible response in a slab only meets necessary inequalities. It does not certify an entire contact family. Either result gives exit code 0. Invalid inputs give exit code 2.

## Exact calculation

An edge starting after a previously attained maximal distance $L$ and ending at a new record $H$ supplies precisely the first hits in $(L,H]$. On a common first-hit branch of the two arms both heights are affine in $R$. Compare the height on the record arm with its previous maximum and clip to the supplied band.

On each earlier response edge parametrize its point by $t\in[0,1]$. The slab and height inequalities are linear in $(t,R)$. This includes the current first-hit edge because a point past that hit has $r\ge R$ and cannot be in the slab. Eliminate $t$ by pairing each lower bound with each upper bound, keeping a strict inequality if either bound is strict. Rows independent of $t$ remain in force. The resulting interval gives all levels admitting a response on this edge. Subtract the union for all response edges from the record interval and merge the remaining failures.

## Example and controls

At either end of the example the range is $[6/25,13/50]$. The lower arm makes records with $v=.15R$ and the upper first hit has $u=.04R$. The earlier upper peak has height $1/40$, well above $u$. Yet the required slab $[.81R,.96R)$ lies entirely on a segment with upper height $.04r<u$. The slab test excludes both tips throughout the range. At $R=1/4$ the slab is $[81/400,6/25)$.

The horizontal and unit-tilt checks of [A70](notes/tandem.md) give no failure on this same range. Changing the narrow slab range to $[1/2,1/2]$ also leaves both tips undecided. The tests check vertical edges at the two different slab endpoints, isolated weak records and an open failure endpoint at $69/311$.
