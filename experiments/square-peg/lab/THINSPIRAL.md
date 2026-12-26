# Calculating the blocks of a thin spiral

Status: Proof draft

[The construction in A24](notes/thinspiral.md) uses more turns than would be practical to sample. This tool computes their signed area exactly as a rational multiple of $\pi$. It also checks the first two turns against the thin case of [A21](notes/elliptic.md).

~~~sh
python3 thinspiral.py examples/thinspiral.json
python3 -B -m unittest test_thinspiral
~~~

## Input

Supply a JSON file or use `-` for standard input. An array of $N+1$ positive `cutoffs` specifies $N$ consecutive blocks, starting at $n=1$. Entry $n$ gives the value of $h$ at $2^{-n-2}$. Entries must be nonincreasing and at most the corresponding radii. Optional `targets` give $N$ lower bounds for the signed areas, each at least its block number. They default to the block numbers. Use integers, decimals or quoted fractions.

The optional `turns` array supplies an integer at least two per block, or `null` to let the tool choose. By default the tool chooses
$$
 M_n=\max\left(20002,\left\lceil\frac{A_n}{a_{n+1}b_{n+1}}\right\rceil\right)
$$
for target $A_n$. Here $a_n=2^{-n}$ and $b_n=a_n h(a_n/4)/16$. The minor axes decrease even on a plateau of $h$. The cutoff bound gives $a_n/b_n\ge128$.

## Output and controls

The [example](examples/thinspiral.json) samples $h(R)=\min(R,R^2)$. Its first block has 65,536 turns and signed area $22\pi/3$. The two relative drops in the first two turns are $1/65535$ and $7/262137$. Both are below $10^{-4}$. The final block has 1,677,721,600 turns.

The output includes `area_over_pi`, the squared starting radius times the turn count in `weighted_turns`, and the minimum semiaxes and relative changes over the first two turns. `A21_test` checks the two-turn hypotheses. The full construction also requires the turn count to meet the stated lower bound. For example, replacing the first count by 20,002 still passes the two-turn check but misses the prescribed count.

The tests integrate the quadratic product independently by Simpson's rule and include cutoff values as small as $2^{-800}$. Exit 0 means all supplied blocks pass, 1 means inconclusive and 2 means invalid input. These finite computations cannot certify the infinite curve, the conclusion for every observer or the failure of Liouville regularity.
