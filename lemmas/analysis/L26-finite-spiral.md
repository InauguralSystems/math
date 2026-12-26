# L26 · A finite spiral test with angular reversals

Status: Proof draft

Depends on: L1

A long stretch of almost constant squared radius between two drops can force many squares even if the angular lift reverses.

## Statement

Take $Z(t)=\sqrt{R(t)}e^{2\pi i(t+\psi(t))}$ on $[a,v]$ with $R>0$ and both functions continuous. Let $k$ be a positive integer multiple of eight, $N=(v-a)/k$, and $F$ a continuous positive nonincreasing reference profile. Suppose

- $F(a+300k)\le0.9F(a)$ and some $b\ge a+300k$ has $b+9000k<v$.
- $F(b+9000k)\ge0.9999F(b)$ and $F(v)=0.9F(b)$.
- $|R/F-1|\le1/(1000N)$ everywhere and $|\psi(t)-\psi(s)|\le k/8$ whenever $|t-s|\le605k$.

Then there is a square with side greater than $1.2\sqrt{F(b)}$. Injectivity gives at least $(k/2)^3$ distinct such squares.

## Argument and control

After rescaling time by $k$, sum finite differences of $F$ on the two sides of the long plateau. Cancellation gives placements with opposite signs of the alternating sum of four squared radii. The error bound leaves these signs strict for $R$. The model square from the diagonal equations has continuous relative phases throughout the resulting box. Matching three phases modulo integers and the alternating sum gives a zero by Poincaré–Miranda. The ordered time ranges and injectivity recover the three integer choices from the square.

The [example and perturbation tests](../../experiments/square-peg/lab/SPIRAL.md) check the finite inequalities. Failure to find a sufficiently long plateau leaves the test inconclusive. The full argument identifies the angular construction from Jandhyala and gives the estimates used here.

[Full argument and scope, A3](../../experiments/square-peg/lab/notes/spiral.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
