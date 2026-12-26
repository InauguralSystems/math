# The 16-gon obstruction to a uniform square size

[Claim L192](../../../../lemmas/analysis/L192-hub.md) · Proof draft

The largest square in this family stays fixed while the radius of a disk inside the polygon grows without bound. The same obstruction holds on smooth inner conformal levels arbitrarily near each polygon.

Olli Paloviita supplied the [family, integer threshold and exact maximum](https://github.com/ollipal/small-inscribed-squares/tree/e8e9a04dcba9a978d3e21f02bdb0f468d1412f54). The vertex table in [verify_hub.py](verify_hub.py) reproduces [hub16.txt](https://github.com/ollipal/small-inscribed-squares/blob/e8e9a04dcba9a978d3e21f02bdb0f468d1412f54/data/hub16.txt) under the [MIT license](HUB_LICENSE.txt). The verifier constructs its own equations and checks the full integer tail. It uses no external code or data files.

## 1. What the certificate proves

A row $(x,y,a,b)$ gives the vertex $(mx+a,my+b)$. Connect consecutive rows and close the polygon. For every integer $m\ge135$ the polygon is simple, contains the closed disk of radius $2m$ about $O_m=(-3m,-3m)$, and has exactly seven distinct sets of four vertices forming squares. Their corners may lie anywhere on the polygon edges. The count imposes neither cyclic order on the polygon nor containment of the square.

The maximum side is
$$
             L=\frac{\sqrt{3988088116}}{1551}=40.71651275\ldots .
$$
The maximizing square has the same four corners for all these $m$. At $m=134$, a separate exact check gives nine squares and a larger maximum. This is a control on the lower endpoint of the assertion.

## 2. From finitely many values to the whole tail

For each integer polynomial $P$ of degree at most $d$, calculate $P(135)$ through $P(135+d)$. Newton's forward formula gives
$$
 P(135+k)=\sum_{j=0}^{d}\binom{k}{j}\Delta^jP(135),\qquad k=0,1,2,\ldots .
$$
The checker certifies strict positivity when every coefficient is nonnegative and the constant is positive. It also tests the reversed signs and the identically zero case. A mixed or unresolved sign cannot justify an exclusion. This argument uses integer $k$.

The orientation of three vertices and the determinant of any two edge vectors have degree at most two. The checker proves every pair of distinct edges nonparallel. For nonadjacent edges it finds a supporting line of one segment with both ends of the other strictly on the same side. This proves simplicity.

For each edge both endpoints lie strictly beyond a common wall of the axis-aligned square with center $O_m$ and half-width $2m$. The relevant linear inequality holds at 135 and has nonnegative slope, so it holds along the whole **real** path $m\ge135$. The center therefore avoids the moving polygon. Its winding number, computed as $+1$ by signed ray crossings at 135, stays constant. At each integer the entire connected inner square lies inside the simple polygon, and so does the stated disk.

## 3. Complete enumeration

Label each geometric square counterclockwise. In complex coordinates the [L1 equations](../../../../lemmas/geometry/L01-square-completion.md) are
$$
 A+C-B-D=0,\qquad D-A-i(B-A)=0 .
$$
Write each point as the start of its assigned edge plus a fraction $t_j\in[0,1]$ of that edge vector. These are four real linear equations in four unknowns.

A line can hold at most two distinct square corners. Two edges carrying two corners each would either be parallel opposite sides or contain the crossing diagonals in their relative interiors. Both possibilities are excluded. With at least three distinct edge labels, each orbit of cyclic relabelings has size four. Keep its lexicographically least tuple, allowing repeated edges. This leaves 15,960 tuples.

Let $D_0$ be the coefficient determinant and $N_j$ the determinant replacing column $j$ by the right side. They have degree at most four. Even for a singular system, multilinearity gives $N_j=D_0t_j$ at a solution. All eight quantities $N_j,D_0-N_j$ must have the weak sign of $D_0$ or all vanish when $D_0=0$.

| Decision on the entire integer tail | Tuples |
|---|---:|
| Strict sign opposite to $D_0$ | 15,912 |
| Two opposite strict signs among the eight quantities, after the first test | 41 |
| Nonsingular with every fraction strictly between 0 and 1 | 7 |

All seven solutions are noncollapsed, since no three distinct edges meet at a point. All four corners of each are in edge interiors, so duplicate assignments at polygon vertices cannot change the count.

Each coordinate of $D_0 A$ and $D_0 B$ has degree at most five. The sign test on
$$
   3988088116 D_0^2 - 1551^2 |D_0 B-D_0 A|^2
$$
therefore needs at most eleven values. It gives equality only for tuple $(0,6,11,11)$ in zero-based edge numbering. For this tuple, equality of each corner to its value at $135$ follows by clearing the denominator and checking more than five roots of the resulting polynomial of degree at most five.

## 4. Transfer to analytic levels

Choose a Riemann map $f_m$ onto the interior with $f_m(0)=O_m$. Put $\rho_m=|f_m'(0)|$. Applying Schwarz's lemma to $z\mapsto f_m^{-1}(O_m+2mz)$ gives $\rho_m\ge2m$. Let $M_m(r)$ denote the largest square side on $f_m(r\mathbb S^1)$, or zero if empty.

For each fixed $m$, Carathéodory's extension theorem gives uniform convergence of the levels to the boundary. If a sequence $r\uparrow1$ admitted sides at least $L+\epsilon$ for some $\epsilon>0$, [L2](../../../../lemmas/analysis/L02-physical-limit.md) would give such a boundary square. Hence $\limsup M_m(r)\le L$.

For the reverse inequality choose four disjoint small boundary clock intervals around the maximizing labeled corners, including separate intervals for the two on edge 11. In the edge fractions as local coordinates the equations are affine with invertible matrix and a zero in the interior of the box. The boundary of the box has positive residual margin. Uniformly replacing the four boundary images by level images preserves the nonzero local degree by [L5](../../../../lemmas/topology/L05-isolated-parity.md). Taking arbitrarily small boxes gives $\liminf M_m(r)\ge L$.

It follows that
$$
 \lim_{r\uparrow1}\frac{M_m(r)}{\sqrt2\,r\rho_m}
 =\frac{L}{\sqrt2\,\rho_m}\le\frac{L}{2\sqrt2\,m}.
$$
For any proposed universal fraction $c>0$, first choose $m$ with the right side below $c$. Every sufficiently near-boundary level then violates the proposed lower bound, including analytic levels $r<1$. This uses only the upper-limit argument. The lower-limit argument shows why no fixed member of the family is a counterexample to a positive curve-dependent limit.

## 5. Reproduction

Run from the repository root with Python 3.10+ and assertions enabled.

```sh
python3 experiments/square-peg/conformal/hub/verify_hub.py
python3 -m unittest discover -s experiments/square-peg/conformal/hub -v
```

The [regressions](test_hub.py) also run [the lab diagonal solver](../../lab/search.py) at $m=135,1000,10000,1000000$. On each input it accounts for all $16^4=65536$ assignments by interval rejection or exact elimination. The sixteen singular systems it encounters place all four corners on a single edge and give only collapse. The tests compare all seven sets of rational coordinates with the determinant calculation, check their six pairwise squared distances and verify the exact maximum. The diagonal solver also supplies the separate $m=134$ control. The full integer assertion comes from the polynomial certificate in §§2–3.
