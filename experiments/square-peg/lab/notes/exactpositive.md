# Keeping a positive angle at the exact selected diameter

Status: Proof draft

## 1. What is new at a single scale

Assume $\Gamma$ is square-free with enclosed area $\pi$ and use the sharp levels $L,U$ of [L257](twoangles.md). At $0<r<r_0$ assume there is a **unique geometric rectangle** on $\Gamma$ with squared half-diagonal $r$. Write $p$ for its clockwise acute opening and suppose
$$
                       L'(r)=U'(r)=-p<0 .
$$
Then on **every** sequence of normalized simple positive polygons tending to $\Gamma$ as traversals, each $C=L,U$ has rectangles on the late terms with
$$
       J=r,\qquad \beta\longrightarrow p,\qquad
                   -B-r\beta\longrightarrow C(r)\pmod\pi.       \tag{1}
$$
Here $J=|X-Z|^2/4$ and $B=f(W)+f(Y)-f(X)-f(Z)$ with the clockwise labeling of [L252](tworectangles.md). We may replace $J=r$ by **any prescribed sequence** $J=r_n\to r$. In particular an unnormalized approximation of area $A_n\to\pi$ can be tested at exactly the original diameter by using $r_n=\pi r/A_n$ after rescaling. The limits in (1) are distinct by [L256](sharpcompare.md).

L257 allows the angle and size to approach the selected values together. L252 fixes the diameter but allows the angle to approach zero. To obtain both requirements we mark the output diagonal and move the size with the mark. At first order the two effects cancel at the unique genuine rectangle. At a repeated pair both effects vanish.

## 2. The marker

Choose a smooth compactly supported function $V$ on the physical pair space with values in $[0,1]$, identically one near both orders of the output diagonal of the unique rectangle and zero near both orders of its input. Use the smooth rotation $S_s$ of [L237 §2](angleinterval.md) with variable squared scale $s$ and transition half-width $w$. On the working ball its opening is $P=\beta_s(J)\in[0,\Theta]$ where $\Theta=\pi/2$. Use the conjugate
$$
                \varphi_V^b\circ S_s\circ\varphi_V^{-b}.
$$
Apply the corresponding composed quantization to a smooth approximating product $E$, calling the resulting intermediate object $G$. All inputs stay in the comparison neighborhoods of [L251](twosided.md) for sufficiently small changes. Indeed the marker flow and its inverse have cost at most $|b|$ from the identity and the smoothed perturbation of the quarter turn has cost at most $\Theta(s+w)$. Common translations of the two slots are taken as usual.

Write $C_E(s,b)$ for either $c(E,G)$ or $\pi-d(G,R^2E)$. These functions are locally Lipschitz with uniform bounds by estimating the three factors separately. When $b=0$, on smooth approximants converging to $\Gamma$ and with $w\to0$, they converge uniformly to $C(s)$ by L251. For a spatial match write $i$ for the pair before the inverse marker flow and $o$ for the pair after the forward flow. Along a differentiable branch of matches the level has derivative
$$
             -P\,\dot s+[V(o)-V(i)]\dot b .                   \tag{2}
$$
Indeed the contribution from the scale is $\partial_s h_s=-P$. The endpoint terms cancel at a matched lift by the contact condition as in [L247 §2](graded.md). The autonomous marker contributes its value times the change of time at each end, with opposite signs. For the second selector the raw level of the reverse comparison has the opposite derivative, and subtracting it from $\pi$ gives (2) again.

### From spatial matches to bounds on changes

We will use (2) to bound the change of either selector on a straight parameter segment. Bounds on (2) at all matches realizing the selected level, including nontransverse ones, suffice. Here is the justification at fixed smooth input and width.

Perturb by a tiny constant output translation with a Hamiltonian cutoff on the working ball, independent of the segment parameter. For almost every translation, at almost every segment parameter all matches are transverse, by Sard on the difference of the two parametrized products and Fubini. The spatial maps are smooth and the products compact. Near any such parameter the matches are a finite list of smooth branches by the inverse function theorem and compactness. Each selector is continuous, is attained at a match by L251 and the endpoint argument of L252, and is locally a selection among finitely many lifted levels. Wherever differentiable it has the derivative of a recurring branch. This uses (2) with the marker evaluated just before the extra translation. The translation contributes no parameter derivative.

The selectors converge uniformly to the original ones as the extra translation tends to zero by the comparison estimates. Closed bounds on the right of (2) at the original selected matches therefore hold up to arbitrarily small enlargement at all selected matches of sufficiently small perturbations. Otherwise take limits at a converging sequence of parameters on the segment, using continuity of the lifted level modulo $\pi$ at this fixed smooth input and width. Integrating the bounds and removing the translation proves the assertion. No regularity of the corresponding limiting Jordan matches is needed.

## 3. Two directions in parameter space

In the simultaneous limit of smooth inputs approaching $\Gamma$, $w\to0$, $s\to r$ and $b\to0$, every sequence of spatial matches has a subsequence of one of two types.

* $P\to0$ and $|o-i|\to0$.
* $P\to p$ and $V(o)=1,\ V(i)=0$ eventually, with both points in the open constant regions.

Indeed an angle strictly between the two endpoints forces $J\to r$ for the pair after the first flow. The limiting pair and its image determine the unique rectangle if the limiting angle is positive and acute. Angles tending to $\Theta$ would give a square with $J\ge r$. Below the band the conjugate is the identity. The working ball can be fixed large enough that the spatial cutoff never intervenes.

In particular along the segment
$$
           b\longmapsto\big(r_n+(b-h)/p,\ b\big),\qquad 0\le b\le h,
$$
(2) has absolute value below $1/8$ for all sufficiently small $h>0$, sufficiently late inputs, $r_n$ close to $r$ and sufficiently small $w$, by the two alternatives. The change along the segment is at most $h/8$. For the segment $b\mapsto(r_n,b)$ the first type gives absolute derivative tending to zero, while the second gives derivative one. In that second case the two marker flows are spatially stationary and the raw corrected action on the smooth input is
$$
                   -B+h_{r_n}(J)-J h_{r_n}'(J)+b
                         \pmod\pi ,                              \tag{3}
$$
with $h_{r_n}$ the smoothed step. Its middle correction is $-r_n P+O(\Theta w)$ by L236 (3).

## 4. Fixing the diameter before passing to polygons

If (1) fails for some prescribed $r_n\to r$, take a subsequence with a fixed tolerance $\epsilon>0$ missed at **exactly** $J=r_n$ on each polygon, either in angle or in corrected residue, for one choice of $C$. For each fixed polygon take smoothings normalized to area $\pi$ with uniform convergence of traversals and primitives on a common clock as in L236 §4. For sufficiently fine smoothing and small enough transition width, that polygon's failure precludes a rectangle on the smoothing with
$$
 |J-r_n|\le w,\quad |P-p|\le\epsilon/2,\quad
 d_\pi(-B-r_nP,C(r))\le\epsilon/2 .
$$
Here $P$ is the actual opening and $d_\pi$ is circular distance. Shrink $\epsilon$ first to keep the angle interval inside $(0,\Theta)$. Otherwise extract a converging sequence of the four clocks at **fixed polygon** as $w\to0$ and smoothing error tends to zero. It gives a rectangle violating the original failure.

Choose such smoothings $E_n$ and widths $w_n\to0$, with approximation errors tending to zero too. Write $C_n=C_{E_n}$. At zero marker the convergence $C_n(\cdot,0)\to C$ is uniform on a compact interval around $r$. Choose $h_n\downarrow0$ slowly enough that this error and $|r_n-r|$ are $o(h_n)$. By differentiability and the tilted segment estimate,
$$
 \begin{split}
  C_n(r_n,h_n)-C_n(r_n,0)
   &\ge C_n(r_n-h_n/p,0)-C_n(r_n,0)-h_n/8\\
   &=7h_n/8+o(h_n).
 \end{split}
$$
Thus on the fixed-scale segment $0\le b\le h_n$ some **selected** match must have $|V(o)-V(i)|\ge1/2$ for all large $n$, by the derivative bound in §2. These matches must be of the second type in §3, since every convergent subsequence excludes the first type. In particular $P\to p$ and $|J-r_n|\le w_n$. The selector along that segment tends to $C(r)$ by its uniform Lipschitz bound in $b$. Hence (3) forces the corrected residue to tend to $C(r)$, contradicting the exclusion on the smoothings.

This proves (1). The two selections can still approach the same limiting rectangle. Their separated residues then require a failure of local primitive control at one or more vertices, for every choice of approximations.
