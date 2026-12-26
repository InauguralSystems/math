# Linear action for disks with interval slices

Status: Proof draft

## 1. A formula along one direction

Let $K$ be the closed Jordan disk
$$
 K=\{(x,z):l\le z\le h,\quad L(z)\le x\le R(z)\}
$$
for continuous $L,R$ with $L<R$ in the interior, allowing
horizontal end faces. The boundary is null by Fubini. Write
$w=R-L$, $A=|K|$ and let $\mu$ be the linear action of
[L322](sidetranslate.md). For $s\ge0$,
$$
  \boxed{\displaystyle
   A-\mu((s,0))
        =\max_{l\le a\le b\le h}\int_a^b(w(z)-s)\,dz .}          \tag{1}
$$
Thus $\mu$ along this ray is concave and nondecreasing even
when $w$ has many peaks. The graph positions enter only through
their difference. The maximizing interval can run across gaps in
the overlap, paying the deficit there. For $w$ concave (1)
reduces to the ordinary overlap area of [L323](convexaction.md).

This yields a lower bound for $\lambda(k)$ from any such direction.
Subtract from $A$ the minimum over $s\ge0$ of the right side of
(1) plus $s^2/(2k)$, by L322. The minimizing $s$ is unique by
strict convexity of this objective. Uniqueness of the maximizing
interval is not needed.

## 2. The lower bound by cutting across the disk

For any $a<b$ the portion $P$ of $K$ between these heights
is a closed Jordan disk of area $\int_a^b w$. By L322 (2),
$\mu_P((s,0))\le s(b-a)$, since the perpendicular spread of
any intersection along the translation path is at most $b-a$.
By inclusion [L324 (1)](sidenested.md),
$$
                 A-\mu_K((s,0))\ge |P|-\mu_P((s,0)).
$$
This proves the lower bound in (1), including the zero choice
by nonnegativity.

## 3. The upper bound on a smooth model

Suppose first the graphs are smooth in the interior and meet
in smooth elliptical caps at both ends, with no end faces.
For $s>0$ and $0<\mu((s,0))<A$, take a pair of matched chords
at the threshold as in L322 §4. The input is the output
translated by $(s,0)$. Its two endpoints must therefore be on
the right graph, those of the output on the left, at two
distinct heights $a<b$ where $w(a)=w(b)=s$.

Use $\delta$ for the forward arc integral of $\det(X,dX)/2$.
Consider first the common direction from low to high. The
right graph runs up and the left graph down in positive
orientation. On a graph $x=X(z)$ the integral up the graph is
$\int_a^b X(z)\,dz-[zX(z)]_a^b/2$. Thus
$$
            \delta_i-\delta_o
                    =\int_a^b w(z)\,dz-s(b-a)/2-A .
$$
The endpoint determinant correction in the difference of
the two chord actions is $s(b-a)/2$ and the shear value is
$-s(b-a)$ by the common displacement. Hence the tested level
would be
$$
                   \int_a^b(w(z)-s)\,dz-A<0 .
$$
Reversing both chords negates the value, as both forward arcs
are replaced by their complements. This is the only remaining
order. Therefore at an interior level,
$$
                    A-\mu((s,0))=\int_a^b(w(z)-s)\,dz ,
$$
proving the desired upper bound.

The endpoint $A$ for $\mu$ gives the upper bound immediately.
To exclude $\mu=0$ at a positive $s$, denote the maximum in (1)
by $m(s)$. It is continuous and strictly below $A$ for $s>0$,
by compactness and the strict loss on any nontrivial interval.
Thus whenever $\mu((s,0))>0$ it is at least $A-m(s)>0$.
The positive set is both open and closed in $(0,\infty)$ by
continuity. It contains all sufficiently large $s$ by displacement.
At zero (1) holds directly.

## 4. End faces and limits

Approximate the two graphs on $[l,h]$ by smooth uniformly
close ones with a strict gap throughout and constant values near
either end. For example smooth the center and width after making
both constant on short end intervals, and add a small positive
constant to the width. Close each end by a cap of vanishing
height. In more detail, extend the center constantly and taper
the width over this height by a factor one near the join and
$\sqrt{1-t^2}$ near the tip, for normalized height $0\le t\le1$.
Use a smooth nonincreasing interpolation positive before the tip,
for example a smooth nondecreasing cutoff blending the two
formulas. This is an elliptical cap near the tip. The cap
traversal goes across the entire end width with monotone
horizontal coordinate. It converges after parametrization to
the end face when present, and otherwise has vanishing diameter.
For the monotone parametrization one may add a vanishing positive
multiple of the traversal parameter to the horizontal progress
before rescaling, removing constant stretches. Thus the smooth
boundaries converge as positive traversals, assigning shrinking
clock intervals to collapsing caps.

The added heights tend to zero and widths stay bounded. The
maxima in (1) converge by uniform convergence on the original
interval and clipping either end of any candidate interval
there, with at most the integral of the positive part on the
caps lost. Areas converge too. The left side converges by
[L308](sidecharts.md) with the area rescaling in L324 §3.
This proves (1).

## 5. Two separated bulges

Take $L=0$ and
$$
 w(z)=\tfrac12+(1-|z-1|)_+ +(1-|z-5|)_+,\qquad 0\le z\le6.
$$
At $s=1$ the open overlap has two components, each of area
$1/4$. Their total is $1/2$. Any interval meeting both
positive parts of $w-1$ includes $[2,4]$, contributing $-1$.
Hence (1) gives $A-\mu((1,0))=1/4$. Even the sum of just
two component areas can exceed the quantity in L324 (2).
