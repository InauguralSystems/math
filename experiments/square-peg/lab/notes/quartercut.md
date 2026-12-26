# A127 · A parity test without an observer

Status: Proof draft

Let $\Gamma$ be a Jordan curve. Fix **any** $\ell>0$ without an inscribed square of side $\ell$. Write $G$ for the parity of all geometric inscribed squares of side greater than $\ell$, in any order, counted by local degree. This is the total parity on the free cyclic quotient, as in [L149](typetable.md). Two tests compute it without an interior reference point.

## 1. A quarter-turn and a boundary pair

Use positive geometric squares
$$
  (A,B,C,D)=(A,A+z,A+(1+i)z,A+iz),\qquad z=\ell e^{i\theta}.
$$
Fix an initial direction $\theta_0$ and write $\theta_1=\theta_0+\pi/2$. For each of the two open sides of the curve, $+$ inside and $-$ outside, count

* $T_\pm$ in the three variables $(\Re A,\Im A,\theta)$, with $\theta_0<\theta<\theta_1$, $A,B,C$ on $\Gamma$ and $D$ strictly on the chosen side,
* $P_\pm$ in the two coordinates of $A$ at $\theta=\theta_0$, with $B,C$ on $\Gamma$ and **both** $A,D$ strictly on the chosen side.

Use the signed distances at the specified boundary points as equations. The counts are mod-two degrees, with the common regularization below if there are triples on the angular faces. Then
$$
                  \boxed{T_++P_+=G=T_-+P_-\pmod2.}               \tag{1}
$$
The direction can be chosen freely. A nonzero answer forces a larger square. The two sides return the same bit. Neither side of (1) uses the angular defects of L149.

The pair term cannot just be dropped. A circle has no such triangle at a cut different from its unique square side, by the circumcircle of a right triangle. At a smaller cut the two intersections for the prescribed chord $BC$ give one completion with both remaining vertices inside and one with both outside. At a larger cut both pair parities vanish. This includes the case when $BC$ itself is too long.

## 2. Why the angular boundary contributes

In the formulas for the square let $\rho=|z|$ vary from $\ell$ to a bound above the diameter of $\Gamma$. Denote the four signed distances by $f_0,f_1,f_2,f_3$ in geometric order, positive inside. A cyclic shift of the labels takes $\theta$ to $\theta+\pi/2$ at the same center and cyclically permutes the outputs. Truncate the center to a disk large enough that no vertex contact occurs at its boundary.

First take transverse equations with no fourfold zero at the angular seam. In the closed quarter-turn count the ends of
$$
           f_0=f_1=f_2=0,\qquad \pm f_3\ge0 .
$$
The end at $f_3=0$ counts each larger square once. The lower length face contributes $T_\pm$. No end occurs at the upper length or remote spatial boundary. The two angular faces, read at the initial angle by relabeling, give the following two sets at lengths above $\ell$.
$$
 \begin{aligned}
          &f_0=f_1=f_2=0,\quad \pm f_3>0,\\
          &f_1=f_2=f_3=0,\quad \pm f_0>0 .
 \end{aligned}
$$
Their combined parity is $P_\pm$. Indeed at that initial angle count ends again, this time on
$$
             f_1=f_2=0,\qquad \pm f_0\ge0,\quad \pm f_3\ge0
$$
in the two center coordinates and $\rho$. Its two inequality faces are precisely the displayed sets. The only remaining contribution is the pair at the cut. The boundary of each compact one-manifold has even cardinality. This gives (1).

**Regularization.** Work in center coordinates and make one uniformly small perturbation of the four functions, equivariant under the cyclic shift. This is ordinary perturbation of a section on the free quotient, using local charts and lifting to the four sheets. Require transversality to all coordinate strata, including on each face and their intersections. There are then no square zeros on the seam and no triple zeros on the seam at the cut by dimension. Absence of fourfold zeros at the cut persists by compactness. The upper and remote faces retain their exclusions as well. The total larger parity is unchanged by degree stability.

When the two cut counts are separately isolated they therefore use the original data directly. Otherwise define their **sum** using the same perturbation for both, with the terminal and initial angles related by cyclic permutation. A small regularization on the cut alone extends across a collar, and relative transversality gives a regular extension over the band. By the argument just given the sum is independent of the choice. The individual terms at a degenerate seam need not be.

## 3. A second measurement using equal values

Let $f$ be continuous on the plane, positive inside, zero precisely on $\Gamma$ and negative outside. For the exterior calculation assume that near infinity
$$
                 f(x)=-a|x|^2+g(x),\qquad a>0,
$$
where $g$ is Lipschitz there. One example is signed squared distance $f=\delta|\delta|$. Indeed outside, $g(x)=\max_{y\in\Gamma}(2x\cdot y-|y|^2)$ for $a=1$.

At the same fixed length $\ell$ count geometric squares on which the four values $u_i=f(Z_i)$ coincide. Write $E_+$ and $E_-$ for the quotient parities with common value positive and negative, respectively. Use the three equations
$$
          u_0-u_2=0,\qquad u_1-u_3=0,\qquad
                       u_0-u_1+u_2-u_3=0 .                       \tag{2}
$$
Then
$$
                 \boxed{E_+=G,\qquad E_-=1+G\pmod2.}              \tag{3}
$$
Thus moving the four vertices together on an exterior level has a different boundary contribution from leaving three vertices on $\Gamma$ in (1).

**Positive values.** In the four-dimensional band of §2 use (2) and the inequality $\sum_i u_i\ge0$. The equations transform under one shift by $(v,w,t)\mapsto(w,-v,-t)$, so they define a section on the quotient. The boundary at common value zero is the larger-square count since the three equations and the sum are an invertible linear change of the four values. Replacing signed distance by $f$ preserves this count by straight interpolation with unchanged signs. The lower length face contributes $E_+$. The other faces are empty because the bounded closed Jordan disk has the same diameter as its boundary. This proves the first formula, using the same regular perturbation on the quotient. Only the signs of $f$ were needed.

**All values.** At fixed length write $Z_0=c+v$, $Z_1=c+iv$, $Z_2=c-v$, $Z_3=c-iv$, where $|v|=\ell/\sqrt2$. Near infinity the first two differences in (2) are
$$
       -4a\big(c\cdot v,c\cdot iv\big)+O(|v|).
$$
Thus there are no zeros for large $|c|$, uniformly over compact positive length bands and throughout straight interpolation to $-a|x|^2$. Count all zeros without a sign condition. In the radial model the first two equations cut out $c=0$ transversely and the last is identically zero. Add a small multiple of $\cos(2\theta)$ to the last output. It changes sign under a quarter-turn as required, and there is one simple zero modulo that shift. Hence the total parity is one. At the original $f$ no common zero value is possible by the cut hypothesis. Splitting by sign gives the second formula of (3).

This last total is an independent calculation. It uses neither a square theorem on $\Gamma$ nor a reference point. It does not decide how the odd total splits between the two sides.

## 4. A connected consequence under square exclusion

Suppose now that $\Gamma$ has no inscribed square at any length. For **every** function $f$ satisfying §3 there is a connected set of exterior equal-value squares whose side lengths cover **all** of $(0,\infty)$. In particular the four distances to $\Gamma$ can be made equal on the exterior at each prescribed length, by using signed squared distance.

Indeed $E_-=1$ at every length by (3). The exterior zero set on each compact positive length band is compact, by the estimate at infinity and exclusion of common value zero. Some connected component joins the ends of each band. Otherwise separate the two end sets by a partition into two compact parts, using equality of components and quasi-components in a compact Hausdorff space and finite subcovers. On an isolating neighborhood of the first part the degree would change from one to zero. The same argument works for the quotient section by regular perturbation. To pass to all lengths, take spanning continua on $[1/n,n]$. In each take nested spanning subcontinua over the smaller bands. These exist since a partition separating the ends in a smaller band would disconnect the continuum after attaching the portions below and above. Take a diagonal Hausdorff limit on each fixed band and then the union of the nested limits, as in [L77 §4](suffix.md). This gives connectedness without a continuous choice at each length.

There is a useful choice for which one connected set also meets **every exterior conformal level**. Let $\Psi$ map the exterior of $\Gamma$ conformally to $|w|>1$, fixing infinity. Use the continuous boundary extension and put
$$
             f(x)=1-|\Psi(x)|^2
$$
outside, extending by interior distance inside. The Laurent expansion $\Psi(x)=a_1x+a_0+O(1/x)$ with $a_1\ne0$ gives the hypothesis at infinity with $a=|a_1|^2$. The remainder after subtracting the quadratic term has bounded gradient there and is Lipschitz on a sufficiently remote exterior region.

Write $R$ for the common modulus $|\Psi|$ on a solution. Along the connected set just constructed,
$$
    R\longrightarrow1\quad(\ell\downarrow0),\qquad
    R\longrightarrow\infty,\quad \ell/R\longrightarrow\sqrt2/|a_1|
                                        \quad(\ell\to\infty).
$$
For the first assertion the estimate in §3 bounds the centers even as $\ell\downarrow0$, since after division by $|v|$ the error is bounded uniformly. A limit strictly outside would be critical for $f$, by the first two differences divided by $|v|$ along limiting perpendicular directions. There is no such critical point since $\Psi'\ne0$ and $\Psi\ne0$. Thus the limit points lie on $\Gamma$. For large $\ell$ the levels must go to infinity by boundedness of the preimages of closed annuli including the unit circle. Rescale by $R$. The levels converge to the circle of radius $1/|a_1|$ in $C^1$ by the inverse Laurent expansion. Perpendicular secants prevent collapse on this regular limiting circle, proving the side ratio. Connectedness now gives all levels.

In fact along this family the squares are positive cyclic and all eight interior angle defects **relative to their own level** are zero. These discrete data are locally constant on the family by the smoothly varying level parametrizations. They have the asserted values on sufficiently large levels by convergence to the circle, or by strict convexity from the same expansion in $C^2$.

This consequence leaves a specific difficulty. The exterior count can stay odd as the common level approaches the original curve and the side goes to zero. No independent argument here forces $E_+$ to be odd at some cut, or forces the connected family to reach $\Gamma$ at positive length.

## 5. Numerical checks of the quarter-turn formula

Use the [same polygon](../QUARTERCUT.md) as L149. At $\ell=90$ the chosen observer in that example no longer meets the clearance condition. The two tests in (1) still apply. Here are the numbers of individual transverse contacts before reduction modulo two.

$$
\begin{array}{c|rr|rr|c}
  e^{i\theta_0}&T_+&P_+&T_-&P_-&G\\ \hline
 (1,0)&3&2&3&2&1\\
 (3,4)/5&2&1&2&1&1\\
 (-3,4)/5&1&0&5&4&1\\
 (5,12)/13&2&1&1&0&1\\
 (7,24)/25&2&1&1&0&1
\end{array}
$$

Independent enumeration finds eleven larger squares. At $\ell=60$ there are twelve. In the initial direction $(1,0)$ that cut gives $(3,1)$ inside and $(4,2)$ outside. Both totals are even, while the two triangle counts alone have opposite parity.

```
python3 quartercut.py examples/quartercut.json --compare --details
python3 quartercut.py examples/quartercut.json --length 60 --compare
python3 -m unittest -v test_quartercut
```
