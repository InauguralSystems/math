# Counting visits to circles around a vertex

Status: Experimental

~~~sh
python3 tipvisits.py examples/tipvisits.json
python3 -m unittest test_tipvisits
~~~

Give a simple counterclockwise `polygon`, a zero-based `vertex` index
for the center, a positive interval `radii_squared` and an integer
`threshold`. Use integers or rational strings. All intervals in the
output refer to **squared** radii.

The counter splits each edge at any interior foot of the perpendicular
from the center. On every resulting open segment the squared distance
is strictly monotone. An open segment contributes once strictly between
its endpoint values. Count each separating vertex or foot just once at
its own value. Sweeping these events gives the full count function with
exact endpoint conventions and no square roots.

In the [example](examples/tipvisits.json) the count changes from two
to four through a single three-visit level at $144/25$. At the upper
limit $16$ there is only one visit. The intervals with fewer than
three visits are $[1,144/25)$ and $(9,16]$. Their largest ratio of upper
to lower endpoint is $144/25$. The field `largest_squared_ratio_sup`
uses the supremum, including for open ends. A singleton contributes
one and an empty list gives null.

For the [annular argument](notes/tipvisits.md) a fixed width in
radius ratio corresponds to a fixed width in squared-radius ratio by
squaring. An interval here describes only the supplied polygon. It
does not bound visits on a limiting curve or verify the hypotheses on
the exceptional tips.
