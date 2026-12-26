# Stalk maps and exact rectangles for two groups of covectors

Status: Proof draft

Supplement to [the angle selection argument](splitangle.md).

Work with derived sheaves of vector spaces, allowing unbounded complexes. All sections, fibers and direct images below are derived. The arguments are local, so a sheaf in a local trivialization of a twist is allowed.

Let $U_i\subset\mathbb R^2_{s_i,t_i}$ be open convex boxes and let $I_i=[v_i^-,v_i^+]$ be finite nonempty intervals, possibly points. Use the order
$$
   x_i\preceq_i y_i
   \quad\Longleftrightarrow\quad
   t_i(y_i)-t_i(x_i)+v(s_i(y_i)-s_i(x_i))\ge0
                                 \quad(v\in I_i).
$$
For singleton intervals this is a preorder. Use the product order on $U=U_1\times U_2$. Write
$$
   C_i=\{\lambda(v,1):\lambda\ge0,\ v\in I_i\}.
$$

Let $W$ be a sheaf on $U$. If $\operatorname{SS}(W)$ has fiber directions in $C_1\times C_2$, there are canonical maps
$$
                        W_y\longrightarrow W_x
                           \qquad (x\preceq y),                  \tag{1}
$$
natural in $W$, composing along chains and giving commutative diagrams for the order. These are maps from higher to lower, consistent with $\mathbf k_{[a,b)}$ on the line. In the stronger situation
$$
       \operatorname{SS}(W)\subset
       \{(\xi_1,0):\xi_1\in C_1\}
            \ \cup\ \{(0,\xi_2):\xi_2\in C_2\},                 \tag{2}
$$
with base points suppressed, take $l_i\preceq_i h_i$. Then the square with arrows (1) is homotopy Cartesian, giving the exact triangle
$$
 W_{h_1,h_2}\longrightarrow
 W_{h_1,l_2}\oplus W_{l_1,h_2}\longrightarrow
 W_{l_1,l_2}\xrightarrow{+1}.                                    \tag{3}
$$
The first map is the pair of restrictions and the second their difference. Over $\mathbb F_2$ the difference is the sum. The proof specifies the coherent square underlying this derived diagram.

## 1. The estimates used

We use Kashiwara–Schapira, *Sheaves on Manifolds*, Corollaries 6.4.4 and 6.4.5, in the unbounded sheaf formulation of Kuo, [Wrapped sheaves, arXiv:2102.06791v3](https://arxiv.org/pdf/2102.06791v3), Definition 2.38 and Proposition 2.39(2)–(3), pp. 15–16. For an embedding $i$ and tensor product the bounds are
$$
   \operatorname{SS}(i^*F)\subset i^\#\operatorname{SS}(F),\qquad
   \operatorname{SS}(F\otimes G)
       \subset\operatorname{SS}(F)\widehat+\operatorname{SS}(G).
$$
These characteristic bounds matter when a whole group is held fixed. An ordinary noncharacteristic restriction need not be available.

In particular under an affine map $f$ the possible cotangent directions on the source are contained in the closure of the pullbacks by the linear differential of allowed directions on the target. To see this, pull back first along projection to the target, then along the graph of $f$. In coordinates flattening that graph the tangent component of each pulled-back covector is $df^*\xi$. The $i^\#$ estimate takes limits of precisely such components, even if normal components diverge. The same reasoning works for smooth $f$ when the stated directions are preserved at every nearby point. For a tensor product only limits of sums of the two allowed directions can occur. Kuo Proposition 2.37(2),(4) gives the external product and smooth projection bounds used here.

For the Morse step use Asano–Ike, [arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4), Proposition 2.2, citing KS Proposition 5.4.17 and Robalo–Schapira Theorem 4.1. If a sheaf has compact support and the differential of a linear function misses its microsupport, all its global sections vanish as a complex. Indeed the open sublevel restriction from above the entire support to below the entire support is an equivalence. A compactly supported sheaf inside an open box may be extended by zero first without any new covectors at the boundary.

## 2. Closed intervals and ordered simplices

On an open interval containing $[a,b]$ suppose $\operatorname{SS}(F)\subset\{\xi\ge0\}$. Then evaluation gives
$$
                            R\Gamma([a,b];F)\simeq F_b .          \tag{4}
$$
For $a<b$ the fiber is $R\Gamma(F\otimes\mathbf k_{[a,b)})$ by the open–closed triangle on $[a,b]$. The interval sheaf has only nonnegative covectors, including at its open right endpoint. The tensor estimate preserves this bound. Its support is compact, so apply the Morse step to the negative coordinate. The assertion for $a=b$ is immediate.

For $x\preceq y$ pull back $W$ by the straight segment from $x$ to $y$, defined on a neighborhood of $[0,1]$. All allowed covectors evaluate nonnegatively on its velocity. Define (1) by inverting evaluation at $1$ in (4) and evaluating at $0$.

Here is a verification of composition including the coherent restrictions. For an ordered chain $x_0\preceq\cdots\preceq x_m$ take its affine simplex
$$
  (u_1,\dots,u_m)\longmapsto
                x_0+\sum_{j=1}^m u_j(x_j-x_{j-1}),
       \qquad 1\ge u_1\ge\dots\ge u_m\ge0 .
$$
By convexity the map extends to a neighborhood of the closed simplex with image in $U$. The pulled-back sheaf has only nonnegative cotangent entries in all $u_j$. Its sections on the closed simplex evaluate isomorphically at the highest vertex $x_m$. Indeed project off $u_m$. The map from the direct image to restriction along the top section $u_m=u_{m-1}$ is an equivalence on stalks, by proper base change and (4) on the fibers $[0,u_{m-1}]$. The fiber restrictions preserve the sign by the characteristic estimate in §1. The sheaf on the top section again has only nonnegative entries by its affine parametrization, which adds the last two entries. Induct down to (4). For a repeated vertex the constant segment gives the identity.

Restrictions to ordered faces commute, and on each face evaluation at its own highest vertex is the same equivalence. In particular an ordered triangle identifies the direct map with the two successive maps, by restricting a common section complex to all its edges and vertices. All longer chains have the same compatible face diagrams. One can keep these diagrams throughout, using the complexes of sections on faces as representatives for their highest stalks. Repeated vertices give the compatible degeneracies by pullback. This provides the coherent comparisons used below.

An equivalent local description for nondegenerate $I_i$ uses coordinates $t_i+v_i^-s_i,t_i+v_i^+s_i$ in each factor. All covector entries are nonnegative. Sections on a closed coordinate box inside $U$ identify with its highest stalk by successively projecting off one coordinate, using the same proper base change proof. Restricting to a monotone segment or chain in that box gives the same maps. For singleton intervals use $t_i+v_i^-s_i$ and the passive coordinate $s_i$, whose covector entry is always zero. Hence one may choose either direction of the passive coordinate on a box. In particular subdividing an order-monotone path and composing the maps at subdivision points gives the endpoint map independently of the path, by the ordered simplex argument. For smooth paths monotone on a neighborhood of the parameter interval the same comparison follows directly by pulling back, applying (4) and restricting box sections on a finite subdivision into small boxes. A continuous monotone path needs no smoothness for the subdivision description.

## 3. The two lower edges

Write $f_i(x)=l_i+x(h_i-l_i)$ and pull $W$ back along $(x,y)\mapsto(f_1(x),f_2(y))$ on a neighborhood of the closed unit square. Call the result $F$. The pure condition (2) and the affine pullback estimate give
$$
       \operatorname{SS}(F)\subset
      \{(\xi,0):\xi\ge0\}\cup\{(0,\eta):\eta\ge0\}
$$
in cotangent directions. The union is closed, and a sequence of pure covectors cannot approach a covector with two strictly positive entries. This also covers constant segments and velocities on the boundary of the order cone.

Let $B=[0,1]^2$ and $L=([0,1]\times\{0\})\cup(\{0\}\times[0,1])$. The fiber of
$$
                    R\Gamma(B;F)\longrightarrow R\Gamma(L;F)
$$
is $R\Gamma(F\otimes\mathbf k_{(0,1]^2})$. The two interval factors of $\mathbf k_{(0,1]^2}$ have only nonpositive covectors, so its microsupport lies in the negative quadrant. The characteristic tensor estimate bounds the microsupport of this fiber's sheaf by directions in
$$
                   \{\xi\le0\}\ \cup\ \{\eta\le0\}.
$$
Indeed in each sum at least one coordinate is nonpositive, and this condition is closed. Thus $d(x+y)$ misses it. Compact support and the Morse step in §1 prove that the fiber vanishes.

By the closed-box argument $R\Gamma(B;F)\simeq F_{1,1}$. Closed Mayer–Vietoris for $L$ identifies its sections with the homotopy pullback
$$
             F_{1,0}\mathop{\times}^{h}_{F_{0,0}}F_{0,1},
$$
using (4) on both edges. For this Mayer–Vietoris statement one may tensor $F$ with the usual triangle of constant sheaves on the union of the two closed edges, their direct sum, and the intersection. Exactness is immediate on stalks. Evaluation at intermediate vertices agrees with (1) by restricting the square to its edges. The square can also be subdivided into the two ordered triangles along its increasing diagonal. Restriction to them and to their common edge preserves the highest vertex and therefore gives the same highest-stalk equivalence as in §2. This identifies the homotopy in the resulting Cartesian square with the one supplied by the ordered face diagrams. We obtain (3).

The sign in the last Morse test depends on using the **lower** edges as the relative boundary. Replacing pure directions in (2) with their convex hull would permit mixed positive covectors, and the last vanishing would then fail in general.
