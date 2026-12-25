# A77 · Packing opposing falls across an entire interval

Status: Proof draft

Use the separated arms of [A75](secant.md). A chord of a Jordan curve has the two open arms strictly on opposite sides. Both tips have supporting sectors of aperture at most a right angle and admit no equal-radius perpendicular pair. Assume there is no positive cyclic square. Use the common tip of A66 and normalize the chord length to one. On both arms measure horizontal distance $r$ from this tip and absolute height above or below the chord. Read the arms away from the tip. The conclusions work at the **same tip** for every probe and threshold, on interchanging the arms as well.

## 1. Two interval bounds

Choose any upper point at distance $R$ and height $h$. Put $H$ equal to the largest height on its closed prefix restricted to $r\le R$. Then $h\le H<R$ by A66. Fix $0<a<h$ and $\lambda\ge0$. A lower secant consists of $Z,B$ in that order on the open lower arm. Write
$$
 w=r_B-r_Z,\qquad d=v_Z-v_B,\qquad c=w-v_B.
$$
Use only the secants satisfying
$$
 0<r_Z<r_B<1,\quad w<R,\quad a<c\le H,\quad d>0,\quad
                 r_B<R+\min(c,d).                               \tag{1}
$$
Here $w$ is the width, $d$ the depth drop and $c$ a possible upper height. One may relax (1) by retaining only $0<r_Z<r_B<R+H$, $a<w\le R$ and $d>0$.

If $h-a-\lambda R\ge0$, there is a **finite family of pairwise disjoint closed horizontal intervals** $[r_Z,r_B]$ of such secants with
$$
                 \sum(d-\lambda w)_+>(h-a-\lambda R)/2.            \tag{2}
$$
Each secant is ordered on the arm. No ordering of different secants in parameter time is asserted.

There are also bounds on two envelopes. Define the excess slope $p=(d/w-\lambda)_+$. Take a bounded nonnegative nondecreasing weight $f$ on $[a,R]$, and put
$$
 F(t)=\sup_{r_Z<t<r_B} f(w)p,\qquad
 G(t)=\sup_{r_Z-d<t<r_B} f(w)p,
$$
over (1), with empty supremum zero. Both functions are bounded and lower semicontinuous. Neither arm needs to be a graph and there is no regularity assumption on its oscillations. Put
$$
 W=\min(R,H+\max v),\qquad
 T=\int_a^h f(y)\,dy-\lambda R f(W),
$$
where the maximum uses the closed lower arm. For $T>0$ we must have
$$
 2\int_0^{R+H} F(t)\,dt>T,\qquad
 \int_0^R G(t)\,dt>T.                                           \tag{3}
$$
For $f=1$ these are slope bounds. The weight $f(w)=w$ uses the largest drop after subtracting $\lambda w$. Its threshold is $(h^2-a^2)/2-\lambda RW$. The [checker](../PACKING.md) computes both integrals exactly for this weight on a polygon.

## 2. The two layers of secants

Start with the probe, indexed 0, and repeatedly replace an upper contact by the earlier upper point from A75 (1). Write $r_i,u_i$ for these points, $Z_i,B_i$ for the corresponding ordered lower points and $v_i=v(B_i)$. Then
$$
 w_i=u_i+v_i=r_i-r_{i+1},\quad k_i=u_i-u_{i+1},\quad
 I_i=[r_{i+1}+k_i,r_i+k_i]=[r(Z_i),r(B_i)] .
$$
The lower depth drop $d_i$ across $I_i$ strictly exceeds $k_i$. The distances $r_i$ decrease to zero. Otherwise all the upper points stay in a compact portion away from the tips with heights bounded below, impossible since $w_i>u_i$. In particular $u_i\to0$.

Set $L_i=\max_{j\ge i}u_j$. Retain the finite set of indices with $L_i>L_{i+1}$ and $L_i>a$. At these indices
$$
 u_i=L_i,\qquad 0<L_i-L_{i+1}\le k_i<u_i<w_i,\qquad
 r(B_i)=r_i+k_i<R+\min(u_i,d_i).
$$
Thus (1) holds with $c_i=u_i$ and $w_i\le W$. Summing over the retained set gives
$$
 \sum(d_i-\lambda w_i)_+>
 \sum(L_i-L_{i+1})-\lambda\sum w_i\ge h-a-\lambda R,             \tag{4}
$$
since the upper steps have disjoint interiors and total width at most $R$. The retained losses of $L$ run from at least $h$ down to at most $a$, skipping only equalities.

For **any three retained indices** $i<j<l$,
$$
 r_l+k_l < r_{j+1}+u_j < r_j\le r_{i+1}<r_{i+1}+k_i .
$$
Indeed $r_l\le r_{j+1}$ and $k_l<u_l\le u_j$. Hence $I_i,I_l$ are disjoint even at the endpoints. Split the list by taking alternate retained indices. Both resulting families have disjoint horizontal intervals, proving (2) by (4).

For the weighted assertion multiply each summand in (4) by $f(w_i)$. Since $w_i>u_i=L_i$, each $f(w_i)(L_i-L_{i+1})$ dominates the integral of $f$ over $[\max(a,L_{i+1}),L_i]$. At least one weight is positive when $T>0$, preserving strictness. Hence
$$
                       \sum w_i f(w_i)p_i>T.
$$
At most two retained intervals cover a point, which gives the first estimate in (3). For the second, every original upper step $[r_{i+1},r_i]$ on the retained list lies strictly within $(r(Z_i)-d_i,r(B_i))$, since $0<k_i<d_i$. Thus $G$ bounds the weighted excess slope over the entire upper step. Integrate over these disjoint interiors.

## 3. A probe with an isolated matching step

Use chord length 2000 for convenience, scaling all lengths including $a$ accordingly. Use an upper tent of slope $1/10$ on each half, with peak at distance 1000 of height 100. The lower depth increases linearly from zero to 10 on the first 100 units from either tip. Between these initial portions it is 10 except on two triangular bumps of half-width 10 centered at distances 901 and 1099 from the left tip. Both bump peaks have depth 22. The sector hypotheses hold at both tips.

At the upper peak the A75 equations pass from either tip with
$$
 R=1000,\quad h=100,\quad w=110,\quad k=11,\quad
 r_D=890,\quad r_B=1011,\quad r_Z=901.
$$
The two upper heights are 100 and 89, and the lower depths at $B,Z$ are 10 and 22, so the strict excess is 1. Yet (2) fails for $a=40,\lambda=0$. We have $H=100$ and throughout $[0,1100]$ the total downward variation of the lower depth is at most 24, while (2) requires more than 30. Here the graph makes the ordinary variation bound immediate.

The second estimate in (3) also fails for $f(w)=w$. Indeed a positive fall must start at $r_Z>891$ and is at most 12, since the entire later part out to 1100 has depth at least 10. Hence $G$ on $[0,1000]$ is supported in $[879,1000]$ and its integral is at most $12\cdot121<4200=T$. This excludes both tips. The example distinguishes tests at this one probe. The packing argument uses A75 repeatedly, beyond the initial match.
