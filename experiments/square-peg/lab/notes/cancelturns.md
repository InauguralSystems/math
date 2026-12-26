# Unequal spiral radii cancel the turns but keep the area

Status: Proof draft

## 1. Which tests survive

The particular reflected spirals of [L246](spiralpairs.md) fail the corrected turn test in [L248](gradedangles.md). We give a new square-free open arc satisfying all the local conclusions of L246 and the following additional conditions on the **same** designated rectangles.

* They are cyclically inscribed, with the four points in counterclockwise order both geometrically and along the arc up to cyclic shift.
* They satisfy the turn bound in L248 with $k=0$. On every sufficiently close simple polygonal approximation of the arc one can keep that bound together with the real phase tolerance, even at the exact angle and with small prescribed errors. The same holds for smooth regular approximations.
* On the original patches the match is transverse of degree **one** for sufficiently steep smooth increasing angle profiles through that contact, using the real action with $k=0$ and the index convention of [L247](graded.md). At a fixed rotation angle its degree is two.

This still makes no claim about the global selector. The curve has a square away from the patch. As in L246, a local test on **approximating squares** rules out the example.

## 2. The limiting shapes

Use two modules from [L72](interleaved.md) along the real axis, each with terminal spiral time $4\pi N$. The left module has radius one and center zero. The right one has radius $\rho=99/100$ and center $20$ and is reflected across the **horizontal** axis. Traverse both from left to right. As in L246 their separation precludes any square using both modules and all axis segments are permitted on their exterior rays.

We first compute with limiting circles. For $3/10\le u\le9/20$ put
$$
 h=\sqrt{1-u^2},\qquad v=\sqrt{u^2+\rho^2-1},
 \qquad d=(20-u-v)/2,
$$
$$
       W=(u,h),\quad X=(u,-h),\quad Y=(20-v,-h),\quad Z=(20-v,h).
$$
Write
$$
 a_1=\arcsin u,\quad b_1=\arcsin(v/\rho),\quad
 J=d^2+h^2,\quad \beta=2\arctan(h/d),\quad \delta=\beta/2.
$$
The clockwise rotation through $\beta$ takes $(X,Z)$ to $(W,Y)$. Here $J',\beta'<0$ in $u$. Indeed $d'=-(1+u/v)/2$, $h'=-u/h$, $1\le |d'|<1.08$, and $d>9.5$ gives $dh'-hd'<0$. In particular $1/10<\beta<1/4$.

Choose the following turns on the first spiral $U(t)=(1+g(t))e^{it}$ of each module before the right reflection and scaling, with $g(t)=\exp(-100e^t)$. Write $\theta=\pi/2-a_1,\ \psi=\pi/2-b_1$. Use patches at the indicated times, allowing a small extra interval at both ends of each parameter range.
$$
 \begin{array}{c|cc}
           &\text{earlier}&\text{later}\\ \hline
 \text{left}& W:\ 2\pi N+\theta & X:\ 4\pi N-\theta\\
 \text{right}&Y:\ 2\pi N+\pi-\psi & Z:\ 4\pi N-\pi+\psi
 \end{array}                                                     \tag{1}
$$
The traversal order is $W,X,Y,Z$. The four parameterized patches converge in $C^2$ to the specified circular patches since $g,g',g''$ tend to zero. There is no need for a uniform spatial collar separating these many turns.

## 3. Transversality and the actual rectangles

On the limiting circles take the positive input and output tangent frames as complex matrices
$$
             U_0=\operatorname{diag}(e^{ia_1},e^{ib_1}),
                         \qquad V_0=-\overline{U_0}.
$$
Indeed reflection negates the oriented angle on the right. The rotation matrix $R_\beta$ on the two factors has diagonal entries $e^{-i\delta}\cos\delta$ and off-diagonal entries $ie^{-i\delta}\sin\delta$. Thus
$$
 \begin{split}
 D&=\det\operatorname{Im}(V_0^*R_\beta U_0)\\
  &=\cos^2\delta\sin(2a_1-\delta)\sin(2b_1-\delta)
                      -\sin^2\delta\cos^2(a_1+b_1-\delta)>0 .
 \end{split}                                                     \tag{2}
$$
For instance $0.26<b_1<a_1<0.48$, $a_1\ge0.30$ and $0<\delta<0.11$ give both sine factors above $0.39$. The determinant is nonzero precisely when the four-clock derivative of the fixed-angle equations is invertible, by projection along the output tangents.

For large $N$ keep the prescribed angle $\beta(u)$ and solve the four equations on the four actual patches. In time coordinates translated by the multiples of $2\pi$ in (1), the implicit function theorem on this compact parameter interval gives a nearby smooth solution converging in $C^1$ to the displayed family. One can use finitely many parameter neighborhoods and uniqueness inside a common small moving ball about the limiting solution. The corrected times differ from (1) by $o(1)$ uniformly. Consequently the actual squared half-diagonal $J_N$ has $J_N'<0$, and (2) remains positive. All the corrected points still lie on the indicated turns.

## 4. Cancellation and joining the scale intervals

Take the real tangents and primitives along the finite pair. The alternating tangent sum on these rectangles satisfies
$$
 \mathcal T_N=(\alpha_W-\alpha_X)+(\alpha_Y-\alpha_Z)
       =(-2\pi N+2\theta)+(2\pi N-2\pi+2\psi)+o(1)
       =-2(a_1+b_1)+o(1).
$$
Indeed the tangent angle on $U$ is $t+\pi/2+o(1)$ and reverses sign under reflection. Thus for all large $N$
$$
                  -2.1<\mathcal T_N<-1,\qquad
                        0<-\beta-\mathcal T_N<\pi.              \tag{3}
$$
For the real primitive the two differences instead give
$$
 B_N=(-\pi N+O(1))+(\rho^2\pi N+O(1))
      =-\kappa N+O(1),\qquad \kappa=\pi(1-\rho^2)>0.            \tag{4}
$$
In centered coordinates the integrand is $(1+g)^2\,dt/2$, multiplied on the right by $-\rho^2$. The excess is integrable and translating the center contributes only a bounded endpoint term. These formulas are uniform in $u$.

As in L246 put $C_N=-B_N-J_N\beta$ and $R_N=C_N/J_N$. The exact rectangle identity $B_N'=-J_N\beta'$ gives $C_N'=-J_N'\beta$ and $R_N'=B_N J_N'/J_N^2>0$. Choose $N_0$ sufficiently large and set
$$
               N_j=\lceil 51N_{j-1}/50\rceil,\qquad
                     q_j=\kappa N_j/93
$$
with the same formula for $q_0$. In the $j$th piece use the portion from $R_{N_j}=q_{j-1}$ to $R_{N_j}=q_j$. Both cuts exist and are unique. Indeed $J(3/10)>95$, $J(9/20)<92.5$ directly from §2. At a target $\kappa M/93$ the equation is $J_N=93N/M+O(1/M)$ by (4) and bounded $J_N\beta$. The two target right sides tend uniformly in the tail to $94.86$ and $93$, strictly inside the endpoint range. The same estimates on $C_N$ at the endpoints give the strict brackets before taking the roots. For large $N_0$ we therefore have
$$
       94.5<J_j^{\rm hi}<95.5,\qquad
       92.5<J_j^{\rm lo}<93.5 .
$$

Use exactly the scaling and padding of [L246 §§4–5](spiralpairs.md). In detail set $\lambda_j^2=r_{j-1}/J_j^{\rm hi}$ and $r_j=\lambda_j^2J_j^{\rm lo}$. Assign the values $C(r)=\lambda_j^2 C_{N_j}$ at $r=\lambda_j^2J_{N_j}$. Both values at the join are $q_j r_j$. In each open band $C'=-\beta$, so $C$ decreases strictly with slopes between $-1/4$ and $-1/10$ and $q_0r_0<C(0)\le(q_0+1/4)r_0$. Scale to set $C(0)$ to any desired value in $(0,\pi/2]$. Each designated rectangle satisfies
$$
                          B=-C(r)-r\beta
$$
as a real equality. At a join use either one-sided angle. The scale ratio is bounded away from one, and $r_0$ tends to zero with increasing $N_0$, so the sum of padded widths $40\sum\lambda_j$ can be made arbitrarily small.

Replacing successive intervals of the lower horizontal arc by these pairs therefore gives the same square-free open arc conclusion as in L246. A largest used module scale $\lambda$ gives vertical span at most $4\lambda$ and horizontal span at least $8\lambda$ if any other module participates. A single module with its rays is square-free by L72. The completion to area $\pi$ in L246 §5 works without change, and truncating the tail defeats the test on approximating squares as in L246 §6.

## 5. The fixed-angle and moving-angle tests

At fixed angle the sign (2) gives even $m$ in L247. By (3) and $0<A<2\pi$ the only possibility is $m=0$. Thus the degree at $k=0$ is two. The independent essential loops test follows by [L245 §6](transversephase.md). By [L249](gradedpatch.md) the actual polygonal and smooth approximations admit solutions at the same angle with arbitrary real phase tolerance, small independent errors, and
$$
                        0\le-\beta-\mathcal T\le2\pi .
$$
In particular this gives the corrected turn condition of L248 with $k=0$, inside the wider interval there. L249 applies at each fixed positive scale on its own finite pair. On each compact parameter band the neighborhood and tolerance formulation is uniform by taking subsequences and using the limiting contact in that band.

Now use a smooth angle law $b(J)$ through one of the designated contacts. Let $p_J=d\beta/dJ>0$ along the local family on the scaled piece. Its derivative exists also on a continuation past each retained endpoint. The determinant for the linearized rotation with variable angle is
$$
                      D_{\rm fixed}(1-b'(J)/p_J),               \tag{5}
$$
where $D_{\rm fixed}$ uses the actual four unit tangents. Indeed the derivative gains a rank-one term proportional to $b'(J)$, so this determinant is affine in that slope. At slope $p_J$ the nonzero family velocity gives a kernel by differentiation. This proves (5).

For $b'(J)>p_J$ the determinant is negative. By L247 §4 the lifted determinant change $\rho_{\rm rot}$ of the input plane obeys $-\beta-\pi<\rho_{\rm rot}\le-\beta$. Hence (3) gives $-\pi<\rho_{\rm rot}-\mathcal T<\pi$. The integer $m=(\rho_{\rm rot}-\mathcal T-A)/\pi$ is odd and must be $-1$. So the degree at $k=0$ is one. This calculation can be made on a smooth Jordan completion agreeing with the finite intervening pieces except for small roundings at the joins. Use the positive traversal and round without extra turns. The action then uses the actual primitive and the actual profile increment, with $k=0$. The degree is unchanged as the roundings shrink. The area of the completion can be set to $\pi$ by varying the remote upper edge.

For example take the smooth steps of L238 (3) with an interior positive density profile scaled to shrinking widths. Place the center so the angle at this fixed $J=r$ is exactly $\beta$. Then the slope tends to infinity and the symmetric contact increment tends to $-r\beta$. In the rounding and width limit the real match level tends to $-B-r\beta=C(r)$. The level at finite width need not equal $C(r)$. Degree one at a match does not identify a threshold witness. In particular the argument has not produced a single global class followed between the different modules.
