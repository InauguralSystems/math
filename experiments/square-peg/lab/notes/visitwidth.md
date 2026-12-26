# How much of an annulus must the crowded circles cover?

Status: Proof draft

## 1. A quantitative test

Use the hypotheses of [L218 §§1–2](tipvisits.md). The curve is
locally a graph off finitely many tips. At each tip the trace
approaches a rotated pair of rays or logarithmic spirals $M$ on
fixed annuli as in that note, subject to its noncoincidences (4).
This includes the case of a single line. Fix the rotations at each
scale in the approximation hypothesis.

At a tip take $\mathcal R,c,C,D,m$ as in L218, with
$c=\min\mathcal R/2$ and $C=2\max\mathcal R$. Put the tip at
the origin. Measure the error at scale $s$ by
$$
 \epsilon_s=\sup_{z\in\Gamma,\ c\le |z|/s\le 2C}
     \operatorname{dist}(z/s,R_s M),\qquad
 h_s=\begin{cases}
       \epsilon_s&\omega=0,\\
       \sqrt{\epsilon_s}&\omega\ne0,
     \end{cases}
$$
where $R_s$ is the chosen rotation. These are dimensionless and
tend to zero. Use $E^{[a]}$ for the closed $a$-neighborhood of
a set of radii in $\mathbb R$, including its closure when $a=0$.
The empty set has empty neighborhoods.

**Claim.** If the curve has no square, at one tip there is a
constant $K<\infty$ such that for every sufficiently small $s>0$
the heavily visited radii
$$
 E_s=\{\rho\in[cs,2Cs]:
       m(\rho)D(2Cs)^2\ge\tau/(16\pi)\}
$$
satisfy
$$
    [s,2s]\ \subset\ \bigcup_{b\in\mathcal R} b^{-1} E_s^{[K s h_s]},
 \qquad
    |E_s^{[K s h_s]}|\ \ge\ \frac{s}{\sum_{b\in\mathcal R}1/b}.    \tag{1}
$$
Here $\tau>0$ is from L217 and bars mean one-dimensional Lebesgue
measure. The dilation of the neighborhoods by $b^{-1}$ accounts
for an old vertex and the missing corner having different radii.

In particular the following suffices for a square. At **every**
tip find scales $s_j\downarrow0$ and numbers $k_j$ with
$k_j D(2Cs_j)^2\to0$. Suppose
$$
      \{\rho\in[cs_j,2Cs_j]:m(\rho)>k_j\}
$$
can be covered by $n_j$ intervals of total length $o(s_j)$ with
$n_j h_{s_j}\to0$. The intervals can move with the scale and
become dense in normalized coordinates. Indeed at the tip in
(1) these intervals would eventually cover $E_{s_j}$. Closing
and enlarging them costs at most $2K s_j h_{s_j} n_j=o(s_j)$
in additional length, contradicting (1).

## 2. Error in the radial ratios

Write $r=|Q|\in[s,2s]$ for the missing radius in the proof
of L218 §3. In fact uniformly for all such triples as $s\downarrow0$,
each old radius $u$ satisfies
$$
                \min_{b\in\mathcal R}|u-br|\le K s h_s .        \tag{2}
$$
The qualitative normalization argument of L218 §3 first places
all the old radii in $[cs,2Cs]$, with room at the ends. Divide
coordinates by $s$ and undo the rotation at scale $s$. Replace
each old vertex by a nearest model point. These three new points
$X,Y,Z$ are within $\epsilon_s$ of the scaled originals. Their
radii lie in a fixed compact positive interval. Their residual
$iX-(1+i)Y+Z$ has magnitude $O(\epsilon_s)$ and their missing
point $X+Z-Y$ is within $3\epsilon_s$ of the scaled missing point.

For rays use the real linear equations in the three radii from
L218 §2. The rank is two for each of the finitely many assignments.
Orthogonal projection to the kernel changes the radii by
$O(\epsilon_s)$, preserving positivity for small $s$. This gives
an exact model triple at that error.

For $\omega\ne0$ apply the model similarity that puts $|Y|=1$.
It and its inverse have bounded linear norms. Continue to denote
the transformed model points by the same letters. Write
$$
 Z(t)=e^{i\theta_Z}\exp((1+i\omega)t),\qquad
 X_*(t)=(1-i)Y+iZ(t).
$$
At the actual log radius $t$ in this normalization,
$|X-X_*(t)|=O(\epsilon_s)$. The assigned arm of $X$ has phase
$\theta_X$. On a fixed slightly enlarged compact interval of $t$
the point $X_*(t)$ stays away from zero by the noncoincidences.
Choose a smooth argument and put
$$
 F(t)=\arg X_*(t)-\omega\log|X_*(t)|-\theta_X.
$$
The actual parameter satisfies
$\operatorname{dist}(F(t),2\pi\mathbb Z)=O(\epsilon_s)$.
Differentiation gives
$$
 F'(t)=(1+\omega^2)\operatorname{Re}\frac{Z(t)}{X_*(t)}
      =(1+\omega^2)
        \frac{\operatorname{Re}(Z(t)\overline{(1-i)Y})}{|X_*(t)|^2}.
$$
The numerator in the fraction is a positive constant times
$e^t\cos(\omega t+\theta)$ for a fixed $\theta$. Its zeros are
simple because $\omega\ne0$. Thus every zero of $F-2\pi k$ has
order at most two. There are finitely many relevant integers and
zeros on the compact interval. Near a zero $t_0$ the absolute
error is bounded below by a positive constant times $|t-t_0|^2$,
and away from the zeros it has a positive lower bound. Consequently
a parameter giving an exact model triple is within
$O(\sqrt{\epsilon_s})$ of the actual one. The same estimate holds
for all three positions after undoing the normalization. If all
the relevant roots are simple the linear error suffices here too.

In each case the new missing radius stays bounded away from zero
in scaled coordinates. The old-to-missing ratios of the corrected
triple belong to $\mathcal R$. Undoing the scaling proves (2).
There are only finitely many arm assignments, so a common constant
works for all triples and all small scales.

## 3. Coverage and application

At the tip selected by L217 the proof of L218 §3 gives for **each**
$r\in[s,2s]$ either that radius or the radius of one of the three
old corners with visit count times $D(Cr)^2$ at least $\tau/(16\pi)$.
This radius belongs to $E_s$ by monotonicity of $D$. In the first
case use $b=1$. In the second use (2). This gives the inclusion
in (1), and subadditivity and scaling of length give the inequality.

For instance, take the local arms of [L219](crowdedwedge.md).
For them $\epsilon_s=O(s^2)$, since the module centers in the
enlarged annulus have indices comparable to $1/s$ and the modules
have diameters $O(s^3)$. More than two visits can occur only on
the radial projections of these modules. There are $O(1/s)$ such
intervals in the enlarged annulus with total length $O(s^2)$.
Thus $n_j h_{s_j}=O(s_j)$ and $k_j=2$ works. Any Jordan curve
locally a graph except at finitely many tips of this form has
a square. In contrast the visit lower bound of L218 (5) by
itself holds on those local arms.

The enlargement in (1) matters. The estimate gives no lower bound
on the length of $E_s$ alone. It also leaves open tips without
a model satisfying the noncoincidences, and curves with no open
graph patch.
