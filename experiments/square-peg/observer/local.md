### The circle and four independent directions

For complex points let $\Phi(A,B,C,D)=(A+C-B-D,i(B-A)-(D-A))$, with each component split into real and imaginary parts. Its zeros are oriented squares or complete collapses. A crossing for corner $j$ runs inside a box of the form $p_j+u_j(t_j+i v_j)$ from $t_j=-L_j$ to $t_j=L_j$ with $|v_j|\le\delta_j$. Take disjoint boxes and nonzero complex direction vectors $u_j$. Define real matrices by $\Phi=\Phi(p)+Tt+Nv$.

If $T$ is invertible, a sufficient condition, with entrywise absolute values and componentwise comparison, is

$$
|T^{-1}\Phi(p)|+|T^{-1}N|\delta\le L.
$$

Indeed on the product of the four path intervals each coordinate of $T^{-1}\Phi$ has opposite weak signs at its two ends. The Poincaré–Miranda theorem gives a zero. Conversely if a row bound fails, constant transverse offsets at extreme values can force that row to miss zero for all longitudinal parameters. This sharpness concerns the prescribed four contacts.

For the circle of radius $\sqrt{10}$ put $q_j=i^j$, $s_j=(-1)^j$, $p_j=3q_j$ and $u_j=q_j(-s_j+3i)$ for $j=0,1,2,3$. Set all $L_j=3/10$ and $\delta_j=1/10$. The four boxes lie in radius-one disks, so the resulting square has side at least $3\sqrt2-2$. The integer check in circle.py gives $\det T=-96$ and every absolute row sum of $T^{-1}N$ is 3. The test passes at equality.

The four arcs $q_j(x+iy)$, $x=\sqrt{10-y^2}$, $-1\le y\le1$, have $t=(3y-s_j(x-3))/10$ and $v=(-3(x-3)-s_j y)/10$. Since $|dx/dy|\le1/3$, both coordinates stay between their endpoint values. Thus these are genuine crossings. The equality matters. For four individual circular arcs a strict face inequality would forbid endpoint zeros, but an inscribed square can rotate continuously until a vertex reaches the first endpoint. The earlier obstruction was tied to fixed directions.
