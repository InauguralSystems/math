# L16 · Winding through boundary contact

Status: Proof draft

Depends on: L14

Even when an added corner touches the curve, its winding can be read from the interior.

## Statement and proof

Use the forward loop $C$ and added corners $R,S$ of [L14](L14-complementary-winding.md). Allow **weak** chords with $P\ne Q$ and $R,S\in\overline\Omega$. For $X=R,S$ define $k_X$ by $\operatorname{wind}(C,X)$ at interior corners. If $X$ is on the curve, use $\operatorname{wind}(C,Y)$ for any sufficiently close $Y\in\Omega$.

For a fixed chord, $X$ is a full side length from the closed base. Choose an open neighborhood $U$ of $X$ missing the base with $U\cap\Omega$ connected. An interior disk works at interior points. At boundary points the [Jordan–Schönflies theorem](https://www.math.stonybrook.edu/~mlyubich/Archive/Topology/Jordan.pdf) supplies arbitrarily small such neighborhoods by transporting disks at points of the unit circle. All points in $U\cap\Omega$ miss $C$, so winding agrees throughout that set. Any two choices of $U$ contain a common interior point near $X$.

Choose $U$ small enough that its closure misses the base. For all nearby chords the base still misses $U$ and the corresponding corner still belongs to $U$. One fixed $Y\in U\cap\Omega$ now reads the same index as that corner on each nearby chord. The loops vary continuously while missing $Y$, proving local constancy. This works for both corners even at double contact. The complementary index is $1-k_X$ by L14 applied at $Y$.

## Scope and control

The argument requires positive side length. At a contact the winding at the boundary point itself may be undefined, and approaching from the exterior changes the convention. A [polygon with a compulsory single contact, §§3–4](../../experiments/square-peg/traversal/L12_boundary.md) has equal indices on both strict branches although a strict detour between them is impossible.
