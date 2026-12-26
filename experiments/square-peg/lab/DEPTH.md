# A28 · Signed depth in nested excursions

Status: Proof draft

This tool checks the finite polygonal inequality in §5 of the [A28 note](notes/depth.md) for [L51](../../../lemmas/analysis/L51-depth.md). Run it from the lab directory with Python 3.10 or newer.

~~~sh
python3 -B depth.py examples/depth.json
python3 -B -m unittest -v test_depth
echo '{"arc":[[3,0],[4,1],[1,2],[3,3]],"epsilon":"1/2"}' | python3 -B depth.py -
~~~

## Input

Supply a JSON file or `-` for standard input. The `arc` is a simple open polygonal path given by its ordered vertices. Its distinct endpoints must have the same abscissa. The vertical line through them may cross the path or contain some edges. The area threshold `epsilon` must be positive. Coordinates and the threshold accept integers, decimals and quoted rationals. The report encodes rational quantities as strings.

The checker uses [variation.py](variation.py) and [endpoint.py](endpoint.py) to validate simplicity and split the path at all contacts with the full vertical line. A tangent vertex separates two excursions. A segment on the line contributes none. An excursion's `interval` gives times along the path, where $i+t$ means fraction $t$ along edge $i$ starting from index zero. Its `chord` lists the endpoint ordinates in increasing order.

## Reading the report

Close each excursion by its own vertical chord. The resulting domain $D$ has orientation $s_D=+1$ for a counterclockwise traversal and $-1$ otherwise. Its `signed_area` is $s_D |D|$ by the shoelace formula. On a given side, the chord intervals are nested or have disjoint interiors. Sorting by increasing lower endpoint, breaking ties by decreasing upper endpoint, lets a stack identify the smallest enclosing domain as `parent`. Both `parent` and `selected_ids` refer to zero-based indices in traversal order.

For each domain, `height` counts the ancestors and the domain itself. The field `signed_depth` gives the sum $k_D$ of their orientation signs. Subtracting the areas of the immediate children from $|D|$ gives the disjoint `layer_area` $a_D$. On this layer the winding of the full arc closed by its vertical chord is $k_D$ away from boundaries. The checker verifies on each side that
$$
\sum_D a_D k_D = \sum_D s_D |D|.
$$
Adding the two side integrals must give the full signed area $A=-\int y\,dx$. The `absolute_area_sum` counts the area of every domain separately, including overlaps.

Choose the side with larger absolute integral, breaking ties to the left. Let $b$ be its sign, taking $+1$ at zero. The stored depths retain their original signs. Set $m=\lfloor\epsilon/(4d^2)\rfloor$, using the largest squared vertex distance for the squared diameter $d^2$. The selected excursions satisfy $b s_D=1$ and $b k_D>m$. On a layer with $b k_D>m$, at least $b k_D-m$ ancestors including the domain itself made positive steps above level $m$. Thus their areas cover the positive excess with multiplicity. If $|A|>\epsilon$, the chosen side has absolute integral above $\epsilon/2$ and its layers fit in a box of area at most $d^2$. The checker verifies
$$
\underbrace{\sum_{D\ \mathrm{selected}}|D|}_{\text{selected area}}
\ \ge\ \underbrace{\sum_{D\ \mathrm{on\ chosen\ side}}a_D\max(0,b k_D-m)}_{\text{tail integral}}
\ >\ \underbrace{\epsilon/2 - m d^2}_{\text{lower bound}}\ \ge\ \epsilon/4.
$$

## Controls and limitations

The [example](examples/depth.json) has 40 counterclockwise excursions forming two chains of height 20. At $\epsilon=72{,}000{,}000$ its signed area is $76{,}881{,}860$ and $m=2$. The 18 selected left excursions have total area $34{,}490{,}130$, equal to the tail integral and above the lower bound $20{,}015{,}996$.

The [tests](test_depth.py) also build 40 nested rectangles of alternating orientation on one side. Their absolute areas sum to $76{,}921{,}080$, yet the signed depths only visit 0 and 1. The signed area is $78{,}440$, so the same threshold fails. Both controls compare every layer's signed depth with an independent ray-crossing winding count.

Exit code 0 means the strict hypothesis and all checks hold. Code 1 indicates a failed check or an unmet hypothesis. In the latter case `checks.lower_bound` is null. Code 2 indicates invalid input or a file error. The calculation takes quadratic time and linear storage apart from rational arithmetic costs. It tests one finite return. It cannot establish winding integrability on a rough curve, certify the approximation argument or detect an inscribed square.
