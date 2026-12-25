# Switching between two limiting primitives

Status: Proof draft

[A39 §4](notes/primitives.md) · [L62](../../../lemmas/analysis/L62-primitives.md)

This exact rational checker models the measure calculation in A39. It takes two step densities on one period and constructs an approximation by switching between the increments of two extreme functions. It checks the period, the values at every mesh node and the true uniform error over the full period.

**Scope.** The densities and the inner function are synthetic inputs. The program makes no geometric inference about a rough boundary, Liouville regularity or the existence of a curve with the supplied data. A finite polygonal trace has planar area zero even when it encloses a region of positive area.

~~~sh
python3 -B primitives.py examples/primitives.json
python3 -B primitives.py - < examples/primitives.json
python3 -B -m unittest -v test_primitives
~~~

## Input

The [example](examples/primitives.json) uses three mesh intervals.

~~~json
{
  "mesh": [0, "1/2", "5/6", 1],
  "area": [[0,4], ["1/8",0], ["1/4",2], ["1/2",3]],
  "target": [[0,2], ["1/8",0], ["1/4",1], ["1/2",0], ["2/3",2]],
  "inner": [[0,0], ["1/5",1], ["3/4","-1/2"], [1,-2]]
}
~~~

Use integers, decimal numbers or quoted fractions. Each sequence of times begins at zero and increases strictly.

| Field | Meaning |
| --- | --- |
| `mesh` | All mesh nodes, including both endpoints $0,T$. A39 uses $T=1$. The model allows any positive rational period. |
| `area` | Pairs $[t,p]$ giving a nonnegative density $p$ of $\mu$ from $t$ up to the next start or $T$. |
| `target` | Pairs $[t,q]$ giving the requested density $q$ of $\nu$ in the same format. |
| `inner` | Optional pairs $[t,f_+(t)]$ with affine interpolation. Include $[0,0]$ and a value at $T$. The default is zero, useful when only differences matter. |

The two densities may change at different times. Their starts must precede $T$. Mesh nodes may lie anywhere, including inside an interval of zero area density. The model accepts a single mesh interval for examining the estimate. The geometric gluing proof in A39 takes a fine partition so each piece is a proper subarc.

## Domination and the two extreme functions

Write $A(t)=\mu([0,t))$ and $N(t)=\nu([0,t))$. The outer function and desired function are
$$
 f_-(t)=f_+(t)-A(t),\qquad f(t)=f_+(t)-N(t).
$$
The program checks $0\le q\le p$ on the common refinement of both density partitions. Equivalently both differences $f_+-f$ and $f-f_-$ must be nondecreasing. The individual functions may increase and decrease. Pointwise ordering and a period increment between those of the two extremes are weaker tests. The [tests](test_primitives.py) include a target passing both weaker tests while violating both monotonicity conditions.

| Exit | Meaning |
| --- | --- |
| 0 | `verified` is true. Domination and all switching checks pass. |
| 1 | The supplied target violates domination. `density_violations` gives offending intervals and both densities. The program still reports the target and extreme functions, with no switches or error estimate. |
| 2 | Invalid input or file error, including a negative area density. |

## Solving for the switch

On a mesh interval $[a,b]$ write $M=A(b)-A(a)$ and $n=N(b)-N(a)$. Solve for $c$ with
$$
 A(c)-A(a)=n .
$$
The `switch_interval` field gives the full set of solutions by exact inversion of the cumulative area. An interior point of a strictly increasing piece is found by linear interpolation. If there is a plateau at the requested level, the checker chooses its earliest point in the cell as `switch`. When $M=0$ the entire cell is a solution.

Starting with $g(0)=0$, accumulate the increments of $f_-$ from $a$ to $c$ and of $f_+$ from $c$ to $b$. The joined function $g$ is `switched`. Its deficit from the inner function grows by exactly $n$ on the cell, so $g$ agrees with the target $f$ at every mesh node. Their common period increment is $f_+(T)-N(T)$.

## Exact maximum and sharp bounds

On the cell the difference is
$$
 f(t)-g(t)=\min(A(t)-A(a),n)-(N(t)-N(a)).
$$
It starts and ends at zero. It is nondecreasing up to $c$ because $\mu-\nu$ is nonnegative, and nonincreasing afterward because $\nu$ is nonnegative. Its maximum is therefore
$$
 E=n-(N(c)-N(a))
   =\nu([c,b))\le\min(n,M-n)\le M/2.
$$
The second bound in the minimum follows from $\nu([c,b))\le\mu([c,b))=M-n$. The calculation also works for nonatomic measures without step densities.

The fixed-mass bound $\min(n,M-n)$ is attained by taking the last $n$ units of area in each cell. The checker solves $A(d)-A(a)=M-n$ and reports $d$ as `late_target_start`. The auxiliary `late_target` uses density zero before $d$ and density $p$ afterward. Its mass on the cell is $n$. Its accumulated mass by $c$ is $\max(0,2n-M)$, so its difference from $g$ at $c$ is exactly $\min(n,M-n)$. Taking $n=M/2$ also attains the uniform half-mass bound.

## Reading the result

The `cells` records give both masses, switch locations, actual maximum error and sharp fixed-mass bound. The `knots` table includes all density changes, mesh nodes, baseline knots and auxiliary switches. The functions are affine between these times, so their extrema occur at knots. The checker separately integrates the switched and late allocations and checks their errors against the cell formulas. The `extrema` and `error` summaries give the earliest maximizing times in a tie.

For the sample the first cell admits every switch in $[1/8,1/4]$. Its error is $1/4$. The other switches are $11/18$ and $17/18$. The period increments of the inner, target and outer functions are $-2$, $-19/6$ and $-9/2$, respectively. The true uniform error is $1/3$ at $11/18$, below the sharp fixed-mass bound $1/2$ and the largest cell mass $1$.
