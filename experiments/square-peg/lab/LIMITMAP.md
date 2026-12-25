# Exact fibers at the 45-degree limit

Status: Proof draft · [A93](notes/limitmap.md) · [L116](../../../lemmas/geometry/L116-limitmap.md)

The checker studies the two maps in A93 for a V with vertex $(h,k)$ and graph
$$
             f(x)=k+c|x-h|,\qquad c=\sqrt2-1.
$$
It computes entire inverse fibers and checks the directed comparison in A93 §4. This is a local model on the full real line. The program does not test the two marks or the remaining Jordan curve hypotheses.

```sh
python3 limitmap.py examples/limitmap.json
python3 limitmap.py - < examples/limitmap.json
python3 -m unittest test_limitmap
```

## Input and output

Each coordinate can be an integer, a decimal, a rational string or a pair `[a,b]` representing $a+b\sqrt2$. For example, `[-1,1]` is $c$. The output writes every such scalar as a pair of rational strings. Arithmetic and ordering use only rational operations.

* `vertex` defaults to `[0,0]`. Give at least one of the following three arrays.
* `forward` takes points $Q$ and solves $F(x,X)=Q$. Each endpoint lists the graph abscissas $(x,X)$ as `parameters` and the resulting $G(x,X)$ as `other`.
* `inverse` takes points $C$ and solves $G(x,X)=C$, exchanging the roles of the two maps.
* `steps` takes objects with `base` equal to a parameter pair $z_*$, a positive `d` and an `e` in $[-c,c]$. The target is $G(z_*)+d(e,1)$. For every listed preimage $z$ of that target, `delta` is $F(z)-F(z_*)$ and `passes` tests $\Delta_1\ge0$, $\Delta_2\ge c\Delta_1$. Endpoints are sorted by first parameter.
* Optional `n` lists positive integers. At each $n$ use slope $s=(1-1/n)c$ about the same vertex. For a segment fiber, `fixed_input` keeps the original target and `moving_inputs` instead keep each of the two endpoint parameters. Each perturbed input is inverted again to check the result. For a step, the approximation uses $G_s(z_*)+d((1-1/n)e,1)$ and tests the stronger slope $(1-s)/(1+s)$ with strictly positive first increment.

## Where a segment appears

In coordinates centered at the vertex, put $u=x-h$, $v=X-h$, $y=s|u|$, $Y=s|v|$. Subtract $(h,k)$ from outputs. The maps become
$$
       F_s=(u+Y-y,y+u-v),\qquad G_s=(v+Y-y,Y+u-v).
$$
On each closed quadrant both determinants are $-(1-a+b+ab)$ for the respective graph slopes $a,b$ at $u,v$. The checker inverts every nonsingular matrix, checks quadrant membership and merges shared boundaries. Only $s=c$, $u\ge0$, $v\le0$ gives a singular matrix. There
$$
       F_c=(c,1)(\sqrt2\,u-v),\qquad G_c=(-c,1)(u-\sqrt2\,v).
$$
Thus for $t>0$ the entire $F_c$ fiber at $(ct,t)$ is the segment from $(0,-t)$ to $(t/\sqrt2,0)$. The $G_c$ fiber at $(-ct,t)$ goes from $(0,-t/\sqrt2)$ to $(t,0)$. The maps are affine along each of these segments, so the endpoint data specify all intermediate values as well. At $t=0$ the two endpoints agree.

Holding that singular input fixed and using $s<c$, put $w=t/(2+c+s)$. Substitution gives the unique parameters $(w,-\sqrt2 w)$ for $F_s$ and $(\sqrt2 w,-w)$ for $G_s$. Their limits are the respective midpoints, reported as `fixed_input_limit`.

## Why the approximation moves the target

In the example $z_*=(1,0)$, $d=1/4$ and $e=-c$. The target is $(-5c/4,5/4)$. The first endpoint and even the midpoint **fail** the comparison. At the midpoint the second increment is $-\sqrt2/16$. By contrast the target $(-5s/4,5/4)$ at the approximating slope always gives the parameters $(5/4,0)$, the passing endpoint in the limit. This isolates the algebra of the comparison.

There is also a direct bound for the endpoint with largest first parameter. On a fixed second level of $G$, the first output is nondecreasing in $x$ by A93 §2. Starting at $z_*$, keep $x$ fixed and decrease $X$ until the second output increases by $d$. For secant slope $b$ of this change the first output decreases by $d(1+b)/(1-b)\ge cd$. Thus the first output is at most the target, and the rightmost solution has parameter change $(p,r)$ with $p\ge0$.

Use $a,b$ now for the secant slopes from $z_*$ to that solution. Write $\Delta$ for the corresponding change of $F$. Then
$$
  d=p-(1-b)r,\qquad (1+c)\Delta_2-(1-c)\Delta_1=d(c-e)+(c+a)p\ge0.
$$
If $r\le0$, then $d\le(1+c)(p-r)$ and
$$
           \Delta_1=de+p-r\ge (1/(1+c)-c)d>0.
$$
If $r\ge0$, then $\Delta_1=(1-a)d+(1-a+ab)r\ge(1-c)d$ since $1-a+ab\ge 1-c-c^2=c$. This proves the positive `horizontal_floor` used for the rightmost endpoint. The argument only needs the monotone levels with attained endpoints from A93 and the secant bounds.
