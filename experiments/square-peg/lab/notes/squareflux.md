# A113 · The same disk at four corners

Status: Proof draft

**An independent area identity.** Put the same bounded measurable set at the four corners of a moving square. There are two signed fluxes, one with a distinguished corner in the set and one with it in the complement. At scale zero both recover exactly the area of the original set. At positive scales their difference measures the area of translations with precisely one missing corner. The proof uses translation invariance, differentiation and integration by parts. There is no square-peg hypothesis or input from a square-peg theorem.

## 1. The two readings

Use a fixed unit direction $u$ in the complex plane and set
$$
          (v_0,v_1,v_2,v_3)=(0,u,(1+i)u,iu).
$$
Indices are cyclic. The square has vertices $p+t v_j$ and side length $t$. For $0\le f\le1$ of bounded support and a set of indices $T$ define
$$
   A_T(r)=\int_{\mathbb R^2}\prod_{j\in T} f(p+r v_j)\,dp,
   \qquad A_4=A_{\{0,1,2,3\}},\qquad
   A_3=\frac14\sum_i A_{\{0,1,2,3\}\setminus\{i\}} .
$$
With $f=\mathbf1_E$, these are ordinary overlap areas for four copies of $E$ and the mean for three copies. In particular $4(A_3-A_4)$ is the area of translations with exactly three occupied corners.

First take smooth $f$. Write $f_j=f(p+t v_j)$ and let $\nabla f_j$ mean the gradient in $p$. For the distinguished corner $i$, called the pivot, put
$$
 B_i(g;r)=\int_r^\infty\int_{\mathbb R^2}
 g(p+t v_i)\sum_{j\ne i}(v_{i+2}-v_j)\cdot\nabla f_j
                      \prod_{k\ne i,j} f_k\,dp\,dt .
$$
This moves the other three points toward the corner opposite the pivot. Use $g=f$ for the inside reading and $g=1-f$ for the complement. The normalization in the next formula is half the **sum** over all four pivots.
$$
 \boxed{\quad \frac12\sum_i B_i(f;r)=A_4(r),\qquad
       \frac12\sum_i B_i(1-f;r)=2A_3(r)-A_4(r).\quad}               \tag{1}
$$
It holds separately in every direction and for every $r\ge0$.

## 2. Proof and the rough limit

For any constant vector $w$ and any $T$ of size at least two, translation invariance gives
$$
 \int_{\mathbb R^2}\sum_{j\in T}(w-v_j)\cdot\nabla f_j
                     \prod_{k\in T\setminus\{j\}} f_k\,dp
       =-\frac{d}{dt}A_T(t).
$$
The $w$ term integrates a total derivative. Integration in $t$ gives $A_T(r)$ since large translations separate the supports. With $w=v_{i+2}$ and $T$ omitting $i$ this evaluates $B_i(1;r)$.

For the inside sum, each differentiated corner sees
$$
             \sum_{i\ne j}(v_{i+2}-v_j)=2(\bar v-v_j),
             \qquad \bar v=\tfrac14\sum_i v_i .
$$
Apply the same calculation with all four indices and $w=\bar v$. This proves the first equality. Subtract it from half the sum for $g=1$ to obtain the second.

Now let smooth $f$ converge in $L^1$ to $\mathbf1_E$ with a common bounded support and values in $[0,1]$. The change in $A_T$ between any two such functions is at most $|T|$ times their $L^1$ distance, by telescoping the product. Thus the two sums in (1) converge uniformly in direction and cutoff, independently of the smoothing. These limits define the fluxes for a rough set. Individual derivative terms need not have limits. In particular we have not assumed a normal or a finite length on a rough Jordan curve.

For a polygon and generic direction there is an ordinary boundary interpretation. In $B_i$ set $z=p+t v_j$ and replace $\nabla f_j\,dp$ by $-n(z)\,ds_z$ on the boundary, where $n$ is outward. Indeed away from finitely many edge alignments in $t$, the translated boundaries meet in sets of edge length zero. Mollifying the indicator thus gives the formula by dominated convergence on each edge, with the perimeter bounding the derivative mass. This computation is implemented independently of the overlap calculation.

## 3. The common value and strict separation

For an indicator, $A_4(0)=A_3(0)=|E|$. Both fluxes in (1) therefore equal $|E|$ at zero, and approach it uniformly in direction by translation continuity in $L^1$. For a Jordan domain one can take either the open domain or the closed disk as $E$. The latter uses the strict exterior as its complement. These are separate conventions when the trace has positive area.

Suppose the open domain contains a disk of radius $b$ tangent to the boundary. For $0<r<\sqrt2 b$ the fourfold overlap is positive in every direction by centering the square in that disk. The **angular mean** of the complement flux is strictly larger than the mean inside flux. Indeed place one corner at the tangency and aim the opposite diagonal toward the disk center. The adjacent corners have squared distance $b^2-\sqrt2 br+r^2<b^2$ from that center. The opposite one has distance $|b-\sqrt2 r|<b$. Move the first corner slightly into the open exterior. This gives open sets of directions and translations with precisely that one corner outside and the others strictly inside, proving strictness for both conventions.

## 4. A field defined by the disk itself

Use $v\in\mathbb C$ for the full side vector and write $f_j=f(p+c_jv)$ with $(c_0,c_1,c_2,c_3)=(0,1,1+i,i)$. For smooth $f$ form the vector field
$$
 M_r(p)=\int_{|v|>r}\frac{(1+i)v}{|v|^2}\,f_1 f_2 f_3\,dv .
$$
It uses the three other corners in the same function whose derivative it will be paired with. Write $A_k(r,\theta)$ for the overlap at $u=e^{i\theta}$. Then
$$
        \int\nabla f(p)\cdot M_r(p)\,dp
               =\frac12\int_0^{2\pi} A_4(r,\theta)\,d\theta .        \tag{2}
$$
Indeed in polar coordinates the left side uses velocity $v_2-v_0$ in the notation of §1 at the differentiated corner. By cyclic relabeling and translating $p$, all four choices of that corner give the same angular integral. Their velocities $v_{j+2}-v_j=2(\bar v-v_j)$ sum in the differentiated product to twice the translation calculation of §2. This proves (2). With a common smoothing and $r=0$ the limit is $\pi|E|$.

There is also a formula involving **two differentiated corners**. For $r>0$ put $h(v)=\max(0,\log(|v|^2/r^2))$, setting $h(0)=0$, and $[j,k]=\det(\nabla_v f_j,\nabla_v f_k)$. Then
$$
 W_g=\frac12\int g(p)h(v)
       \big(f_3[1,2]+f_1[2,3]+2f_2[1,3]\big)\,dp\,dv
$$
satisfies
$$
 \begin{aligned}
 W_f&=\tfrac12\int_0^{2\pi} A_4(r,\theta)\,d\theta,\\
 W_{1-f}&=\tfrac12\int_0^{2\pi}(2A_3(r,\theta)-A_4(r,\theta))\,d\theta.
 \end{aligned}                                                    \tag{3}
$$
To prove it, integrate $B_0(g;r)$ over directions. In the $v$ plane the part multiplying $g(p)$ is the integral of the two-form
$$
       \tfrac12 dh\wedge(f_2 f_3\,df_1-f_1 f_2\,df_3).
$$
Here $d$ acts on $v$ only. The two nonzero velocities are $iu,u$ in the physical plane, giving opposite angular derivatives in the $v$ plane because $c_1=1,c_3=i$. Integrating by parts gives $W_g$, with the two equal contributions to $[1,3]$. The cutoff is zero at the inner circle and the product has bounded support. The four pivot integrals agree after angular integration, so (1) gives (3).

The paired limits of (2) and (3) are fixed even for an irregular boundary. This is a conservation law for the same set used at every corner. The determinant terms detect two boundary contacts in a smooth transition layer. They do not yet separate the three-boundary angle classes of [A81](route.md). In particular the common area at zero is compatible with concentration at arbitrarily small scales.
