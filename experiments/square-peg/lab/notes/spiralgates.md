# Two paths of missing corners on a square-free spiral arc

Status: Proof draft

## 1. What the local conditions allow

There is a Jordan curve with an open arc about a point $p$ on which
all the following hold together.

* There is no square of positive side on the arc in any order.
* The local all-good rectangle count of [L207](spiraljump.md)
  is odd at every sufficiently small forward gap. There are smooth
  subarcs shrinking to $p$ with unbounded signed areas after closure
  by their chords.
* On **each** side of the curve there is a simple path of missing
  fourth corners converging to $p$, with the other three corners
  on the given arc. The three old corners can be chosen continuously
  along each path and converge to $p$ too.
* Even the two paths of missing points have subarcs shrinking to $p$
  with unbounded absolute signed areas after chord closure.

Thus the obstruction of [L214](twogates.md) is possible locally,
even with continuous choices of triples and with the winding
behavior of [L208](spiralgraft.md). The closure away from the
open arc contains a square. This is a test of a local implication.

## 2. Three vertices on one logarithmic spiral

Choose the square-free parameters with odd total in L207, arbitrarily
close to $(\pi/(4\log\sqrt2),\pi/2)$. In particular require
$$
                 2.266<\omega<2.267,\qquad 1.55<\Delta<1.60 .
$$
As there, put $P(s)=s\exp(i\omega\log s)$, with $s>0$. The outgoing
arm is $P(s)$ and the incoming arm is $e^{i\Delta}P(s)$, with
common tip $p=0$. Use $F(Z)=\arg Z-\omega\log|Z|$ modulo $2\pi$.

Let
$$
 Z=e^{(1+i\omega)t}=x+iy,\quad Y=1,\quad X=1+i(Z-1),\quad
 W=X+Z-1 .
$$
These points in the order $X,Y,Z,W$ form a square since
$Z-Y=i(Y-X)$. For $0.429\le t\le0.432$ the following rational
bounds hold over the whole rate interval.

| Quantity | Lower | Upper |
|---|---:|---:|
| $x$ | 0.85626 | 0.86807 |
| $y$ | 1.26862 | 1.27869 |
| $F(X)$ at the left endpoint | 0.04218 | 0.05064 |
| $F(X)$ at the right endpoint | −0.03823 | −0.03028 |
| $F(W)$ throughout | 1.47722 | 1.50272 |

Use the principal arguments. The [rational checker](../SPIRALGATES.md)
uses alternating sums for sine, cosine and arctangent, the exponential
series and a geometric tail for the logarithm. In particular
$X=(1-y)+i(x-1)$ stays in the third quadrant, and
$W=(x-y)+i(x+y-1)$ stays in the second. There is a root $F(X)=0$.
It is transverse since
$$
                \frac{d}{dt}F(X)=(1+\omega^2)
                                 \frac{x-y}{|X|^2}<0 .
$$
Fix this root. All of $X,Y,Z$ lie on the outgoing spiral.
Writing $a_U=|U|$ gives
$$
   0.29<a_X<0.32,\qquad a_Y=1,\qquad 1.53<a_Z<1.55 .
$$
The three radii are distinct even modulo multiplication by integral
powers of two. In particular $4<a_Z/a_X<8$.

Multiplying all corners by $P(s)$ gives a family with three vertices
at clocks $a_Xs,a_Ys,a_Zs$. The fourth has phase strictly between
$0$ and $\Delta$, hence lies inside. Indeed the outgoing arm is
traversed outward and increasing the angle at fixed radius crosses
it toward its left. Multiplying the family also by $e^{i\Delta}$
places the three vertices on the other arm and the fourth in the
exterior phase sector $(\Delta,2\pi)$. Both paths are simple and
tend to zero. These conclusions concern small $s$, far from the
closing arc.

## 3. Continuing a triple when one vertex changes

Fix one of the old vertices $U$ and vary it in a small open disk
around its reference position, requiring the two others to stay
on their original arm near their reference clocks. The residual
is
$$
                          iX-(1+i)Y+Z .
$$
Its three derivative columns in the logarithms of the clocks
are $1+i\omega$ times $iX,-(1+i)Y,Z$. Their sum is zero and
the last two are independent since $x\ne y$. Thus **any two**
are independent. The implicit function theorem gives a smooth
choice of the other two clocks and a smooth map $U\mapsto W$.

This last map is a local diffeomorphism. In the family of squares
the one-form $\lambda=(x\,dy-y\,dx)/2$ satisfies
$$
              X^*\lambda+Z^*\lambda=Y^*\lambda+W^*\lambda .   \tag{1}
$$
In fact $X,Z$ have positions $m\pm v$ and $Y,W$ have positions
$m\pm iv$. The two sums agree since rotation preserves determinants.
Differentiate (1). The two old vertices constrained to the spiral
pull the area form back to zero since they depend on one real
parameter each. The new map to $W$ therefore has Jacobian
determinant $+1$ if $U=X,Z$, and $-1$ if $U=Y$. Restrict its
disk so it is injective. These three charts apply at every
scale by similarity.

## 4. Inserting spirals on both arms

Perform the flattening and insertion of L208 §§2–4 on the outgoing
arm. Do the very same operations, rotated by $\Delta$, on the other
arm. Thus on the two sides the modified positive-radius maps are
$H(r)$ and $e^{i\Delta}H(r)$. The centers in radius are
$r_j=2^{-j-3}$, $j\ge1$. Changes are confined to
$|r-r_j|<2\epsilon r_j$. A module has scale
$\lambda_j=\kappa r_j$ and $N_j=\lceil j/\lambda_j^2\rceil+2$
turns. Choose $\epsilon$ sufficiently small, then choose $\kappa$
sufficiently small relative to $\epsilon$.

Here is why the arguments for one arm still apply. Flattening
perturbs the normalized positions by $O(\epsilon^2)$ and derivatives
by $O(\epsilon)$ on each arm. Thus the compactness and local
projection proof in L208 §2 still excludes all squares. The two
sets of centers have disjoint protected balls after reducing their
relative radius. At comparable radii the normalized distance of
either center to the other full arm is bounded below by a positive
constant by similarity and disjointness, and the other arm has
moved by a uniformly small relative amount. The same-arm estimates
are unchanged. Each module is alone with its two straight pieces
in a smaller protected ball, so a square confined there is impossible
by [L72](interleaved.md). Any other new square must have side
bounded below relative to the largest radius by L208 (2). Both
flattened arms have the stated dyadic similarity near the tip, so
the rescaling contradiction of L208 §4 applies unchanged. The
even smaller insertion scales during the homotopy satisfy the
same bounds.

The homotopy fixes the clock cuts near $-1,1$ and retains square
exclusion on the two arms. The local count thus persists by L208
§5. The unbounded signed areas in L208 §6 occur now on both arms.
The distant closing arc is unchanged.

## 5. A simple path of completions survives every insertion

First use just the outgoing triples of §2. The only $s$-windows
needing a change are centered at
$$
                             s_{j,U}=r_j/a_U .
$$
The logarithms of these centers have a positive minimum separation
by §2, since they lie in three different translates of the same
lattice. Fix $\eta>0$ so small that the intervals
$|\log(s/s_{j,U})|\le\eta$ are disjoint, also after doubling
their half-width. Reduce $\eta$ so the unmodified triples in each
such interval are in their chart from §3 after dividing by
$P(s_{j,U})$. Work on a tail $0<s\le s_0$, ending between
windows.

In the window for $U$, put that vertex at $H(a_U s)$ and solve
for the other two by §3 in the normalized chart. The changed point
remains in the chart by the uniform relative displacement bound,
after reducing $\epsilon,\kappa$ as necessary. The solved clocks are
uniformly close in relative error to $a_Vs$ for the other labels
$V$. Hence they avoid every modified clock interval for those
vertices by the separation just established. They are points
of the modified curve. When $U$ is unchanged the chart gives
the original triple by uniqueness. Use the original triple
outside the windows. This gives continuous choices on the
whole tail.

In every window $W(s)$ is injective by injectivity of $H$ and
of the chart to the fourth point. There is no collision between
windows. Indeed all changed values have
$|\log(s/s_{j,U})|<\eta/3$ for sufficiently small $\epsilon$,
and their radii are uniformly close in relative error to $a_Ws$.
Make the logarithmic error less than $\eta/3$. Since outside this
window unchanged positions have radius $a_Ws$ and the other
changed windows are separated, an equal position could occur only
in this same chart. Unchanged positions are mutually distinct.

The phase of $W(s)$ remains uniformly close to its original phase
by the same estimates. Both arms remain uniformly close in phase
to their own values. The phase margins in §2 therefore keep the
whole path inside, by winding stability through the homotopy.
Rotate the construction by $\Delta$ for the other arm. Its entire
path lies outside. Both paths converge to the common tip, with
the vertices of each triple.

## 6. Signed areas on the new paths

Take the $Y$-windows $s_{j,Y}=r_j$. Along a portion of the
returning spiral of the inserted module, use exactly the old
vertex $Y=H(s)$ from L208 §6 between parameters $2\pi$ and
$2\pi(N_j-1)$ of that spiral. Its signed area after chord
closure has magnitude at least $\pi j$. On this same interval
the other two old vertices run on the unchanged logarithmic
spiral at radii $O(r_j)$. Their separate primitive increments
are $O(r_j^2)$, even if they backtrack many times. Indeed on
that spiral $\lambda=(\omega/2)r\,dr$.

By (1), the primitive increment on $W$ is the negative of the
increment on $Y$ up to $O(r_j^2)$. The two chord corrections
are also $O(r_j^2)$. So these subarcs of $W$ have absolute
signed area at least $\pi j-O(r_j^2)$ while their diameters
tend to zero. Rotation gives the same bound on the other side.

The calculation also identifies what cancels. Along this exact
moving configuration the **alternating** sum of the four
primitive increments is identically zero, despite the arbitrarily
large individual increments. A condition involving the relative
phase against a separate test path would need a further argument.
This construction gives no counterexample to [L209](squarephase.md)
or to the square peg conjecture.
