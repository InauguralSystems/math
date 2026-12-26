# Checking the sharp angle construction

Status: Proof draft

[Proof A138](notes/turnbarrier.md) · [L161](../../../lemmas/topology/L161-turnbarrier.md)

```
python3 turnbarrier.py examples/turnbarrier.json --details
python3 -m unittest -v test_turnbarrier
python3 review.py --turnbarriers turnbarriers.pdf
```

Give `k` as a rational string strictly between $.99$ and 1. The largest exterior turn has tangent $1/k$. The [example](examples/turnbarrier.json) uses $999/1000$. Output square coordinates use $y$ increasing **downward**, as in A138, and refer to the curve before the optional last displacement.

The checker evaluates 50 sufficient strict inequalities with rational arithmetic, grouped by step in the proof. Positive values are margins in the units of each particular inequality. For the initial bend the length $S$ need only satisfy $2<S<3$. Hence `width_upper` bounds $w=.55\epsilon\delta S^2$ from above. Inequalities involving $w$ use this bound or zero in the adverse direction. The tangent lag checks use the phase derivative and bounds on $h'$ over the whole initial piece. The long bend uses alternating Taylor bounds for sine and cosine at $1/5$ radian.

The checks cover numerical comparisons at the specified $k$. The continuous path, the triangle comparisons, the topological crossing and stability under a small displacement are arguments in A138. No finite polygon or finite list of chord samples would establish the obstruction at every scale.
