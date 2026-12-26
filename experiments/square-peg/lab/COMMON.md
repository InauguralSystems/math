# Common winding indices from angular charges

**Proof draft** · [A65](notes/common.md) · [L88](../../../lemmas/topology/L88-common.md)

[common.py](common.py) checks the finite parity argument for two completed corners of a directed chord. It takes the odd positive and negative square charges as input. It checks the support and rotation hypotheses, partitions the two distinguished lines of tuples, then independently finds every odd cut on those lines. The geometric derivation of the charges and the existence of spanning families are separate steps in A65.

~~~sh
python3 -B common.py examples/common.json
python3 -B common.py - < examples/common.json
python3 -B common.py --chain -2
python3 -B -m unittest -v test_common
~~~

## Worked example

The [sample](examples/common.json) has five odd positive charges and six odd negative charges. Five occur in both lists and cancel. The surviving tuple is $(0,0,3,3,3)$. Its two winding indices are both 3 and the selected single contacts have $L\le -7$.

Use `--chain K` to generate and check formal data with exactly one surviving tuple, of any integer common index $K$. The generated lists appear under `generated_input`. For $m=|K|>0$ the negative list consists of the pairs $(U_{j-1},V_j)$ for $1\le j\le m$. The positive list starts with the origin and includes $(V_j,U_j)$ for $1\le j<m$. For $K<0$ include the last positive pair at $j=m$ as well. Cancellation leaves $V_m$ for positive $K$ and $U_m$ for negative $K$. For $K=0$ only the positive origin is present. Thus the parity hypotheses alone impose **no bound on the common index**. Geometric realizability of these lists is unknown.

## Sparse input

Provide a JSON object with arrays `positive` and `negative` for the chronological types $ABCD$ and $ADCB$. Each entry is a tuple $w=(r,u,p,v,q)$ of five integers in A65's order. List a tuple once exactly when its charge is odd. Every unlisted charge is zero modulo two. The same tuple can occur in both arrays. The only optional field is `status`, with value `Proof draft`.

For example the following data have just the origin as an odd cut.

~~~json
{"positive":[[0,0,0,0,0]],"negative":[]}
~~~

| Exit | Meaning |
| --- | --- |
| 0 | `verified` for the formal parity argument |
| 1 | `inconsistent` with details in `issues` |
| 2 | Invalid input or file error |

## What gets checked

For the positive and negative lists respectively set $e=0,1$. The rotation taking $B,C,D,A$ as the new geometric names acts by
$$
 R_e(w)=(-p,v-p,q-p+e,u-p+e,r-p+e).
$$
The positive origin must occur. Every listed tuple must have $(r,u)=(0,0)$ or $(p,v)=(0,0)$. For each rotation orbit meeting either list the checker adds the **four** bits of that list along the orbit and requires even parity. A fixed point contributes four identical bits. A period-two orbit contributes each bit twice. The field `active_orbits_by_period` counts each orbit meeting that list once. Checks also apply away from the two distinguished lines.

Write
$$
 V_j=(0,0,j,j,j),\qquad U_j=(j,j,0,0,j),\qquad
 S=\{V_j,U_j:j\in\mathbb Z\}.
$$
The `reduction` block verifies the orbit formulas for **all integer** $j$. Each rotated coordinate of $V_j$ is affine in $j$, so values at 0 and 1 specify its intercept and slope. The checker verifies $R_e^3(V_j)=U_{j-e}$ and solves the two support alternatives exactly for each middle term. The resulting `middle_support_j` sets are $\{0\},\{0\}$ for positive rotation and $\{0\},\{1\}$ for negative rotation.

The `groups` field shows the exceptional group first, followed by every pair with at least one listed tuple. The positive exception consists of the origin. The negative exception contains $U_{-1},0,V_1$ in one orbit. The origin counts once in each sum over $S$. Every remaining group consists of $V_j,U_{j-e}$ with equal charges. The checker visits pairs from either end even when the partner falls outside the entire input range.

Finally `odd_cuts` lists the symmetric difference of the two inputs restricted to $S$. This gives an independent check of the odd total parity. Each row gives its source list, $k_D=v-r$, $k_C=p-u$ and the inclusive threshold `L_max` $=-1-2q$. Other equal-index tuples can lie outside $S$.

## Checking angle conventions

For a contact in the model disk, `turn_index(theta_pi, corner, arc)` accepts an integer or Python `Fraction` giving the lifted angle of $c-d$ in units of $\pi$. Use `D` or `C` for the boundary target and `AB` or `BA` for its semicircle. The function returns the integer $L$ with
$$
 L-1/2 < \theta/\pi < L+3/2
$$
of the required parity. It raises `ValueError` at an excluded vertical direction. The [tests](test_common.py) cover all six chronological orders and independently reconstruct the rotations from boundary angle lifts in eighth turns.
