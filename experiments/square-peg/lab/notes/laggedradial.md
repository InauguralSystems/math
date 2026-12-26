# A power of the logarithm for square-free radial arms

Status: Proof draft

## 1. A stronger L33 estimate

Use the radial arm of [L33](radial.md), with **squared** radius
$u$ and angle $f(u)$ in turns. Write $\omega_f$ for oscillation.
If the arm contains no square then
$$
 \begin{aligned}
 \omega_f([u,1.005u])&=O_f((1+\log(1/u))^{3/2}),\\
 |f(u)|&=O_f((1+\log(1/u))^{5/2})
 \end{aligned}                                                   \tag{1}
$$
as $u\downarrow0$. The only profile data needed in the bounds
are its oscillation and one value on $[1/4,1]$. The estimate
$\exp(C\sqrt{\log(1/u)})$ in L33 can therefore be reduced
without any further hypothesis on turning.

The change is in [L33 §3](radial.md). In the rule
$J\mapsto J+J-I$, keeping $I$ fixed makes the width condition
harder at each step. Restarting with the most recent pair
repeatedly increases relative widths. Use an earlier output whose
scale is about $1/N$ of the current one, where $N$ is the
planned number of steps. It adds a relative width of order
$1/N$ per step and still allows input widths of order
$1/\sqrt N$.

## 2. A finite interval lemma

Fix $R>4$. On closed intervals in $[1,R]$ let $\Omega$ be
nonnegative, monotone under inclusion and subadditive on
consecutive partitions. Suppose for some $L\ge0$ that
$$
 \Omega(2J-I)\ \ge\ \min(\Omega(I),\Omega(J))-L                 \tag{2}
$$
whenever $I<J$ are strictly separated,
$2J-I=[2\min J-\max I,2\max J-\min I]\subset[1,R]$ and
$|J|^2<\min I\min(2J-I)$. Bars on intervals denote lengths.
Set
$$
 N=10+\lceil\log_2 R\rceil,\qquad
 M=2^d=\text{least power of four at least }16N,\qquad
 h=\frac1{2000\sqrt M}.
$$
Then
$$
 \min\big\{\Omega([1,1.005]),\Omega([1.01,3])\big\}
 \ \le\ 4000\sqrt M\big(\Omega([R/4,R])+NL\big).               \tag{3}
$$

Cut each starting interval into equal pieces of length at most
$h$, using the ceiling of its length divided by $h$. Each uses
at most $4000\sqrt M$ pieces. Choose a piece maximizing $\Omega$
in each, denoted $I$ and $J_0$ in order. Write
$$
 A=\max I,\qquad q=\min J_0-A,\qquad 1/200\le q\le2.
$$
At step $k$, stop if $\min J_k\ge R/4$. Otherwise put
$$
 I_k=\begin{cases}
 I & k<d,\\
 J_{k-d} & k\ge d,
 \end{cases}
 \qquad J_{k+1}=2J_k-I_k.                                      \tag{4}
$$
We verify the construction up to stopping. For these geometric
checks one can compute the endpoint formulas formally up to
$N$ even if they leave the domain.

## 3. Widths and gaps

Write $\min J_k=A+2^k l_k$ and $|J_k|=2^k w_k$.
For $k\le d$ we have $l_k=q$ and
$w_k=|J_0|+(1-2^{-k})|I|\le2h$.
For $k\ge d$ the recursions are
$$
    l_{k+1}=l_k-\frac{l_{k-d}+w_{k-d}}{2M},\qquad
    w_{k+1}=w_k+\frac{w_{k-d}}{2M}.                            \tag{5}
$$
In particular up to index $N$,
$$
          q/2\le l_k\le q,\qquad
          w_k\le3h\le \frac{3q}{10\sqrt M}.                    \tag{6}
$$
Indeed the running width maximum is at most
$2h(1+1/(2M))^N\le2h\exp(1/32)<3h$. While $l_j$ remains
between $0$ and $q$, each decrease costs at most
$(q+3h)/(2M)\le q/M$. Even $N$ such decreases cost at most
$q/16$, proving the bound by induction.

For $k<d$ the anchor $I$ lies strictly to the left by $l_k>0$.
For $k\ge d$,
$$
 \max I_k\le A+2^k(2q/M)< A+2^k q/2\le\min J_k.
$$
In both cases $\min I_k\ge 2^k q/(2M)$. For the original anchor
this follows from $\min I\ge1$, $q\le2$ and $2^k<M$, and for
a previous output it is (6). Also $\min J_{k+1}\ge2^k q$.
Consequently
$$
       |J_k|^2\le\frac{9}{100M}\,2^{2k}q^2
       <\frac1{2M}\,2^{2k}q^2\le\min I_k\min J_{k+1} .
$$

The next minimum increases and is below $2\min J_k$, hence
below $R/2$ before stopping. The next width is smaller than
the next minimum by (6), so no step exceeds $R$. Finally
$\min J_N\ge 2^N q/2\ge 1024R/400>R/4$, so stopping takes
at most $N$ steps. Inductively (2) gives
$$
             \Omega(J_k)\ge
             \min(\Omega(I),\Omega(J_0))-kL,
$$
since the other input is either $I$ or an earlier output.
At stopping the entire interval lies in $[R/4,R]$.
Subadditivity at the initial cuts gives (3).

## 4. Return to the arm

Use $\Omega$ equal to the oscillation of $v\mapsto f(uv)$ and
$R=1/u$. By L33 §1, square exclusion gives (2) with $L=4$.
By [L32](recurrence.md), if $U,V$ are the oscillations on
the first and second starting intervals, $U<4V+18$. Therefore
$$
       U\le 16000\sqrt M\,(\omega_f([1/4,1])+4N)+18.
$$
Since $16N\le M<64N$, this proves the first estimate in (1).
Sum it over successive factors of $1.005$ up to the first
argument at least $1/4$. At most $O(1+\log(1/u))$ terms are
needed and none has a larger bound than the first. This proves
the second estimate.

As a consequence the centered symmetric area primitive on the
arm, starting at zero, satisfies
$$
    \left|\pi\left(u f(u)-\int_0^u f(v)\,dv\right)\right|
                       =O_f\big(u(1+\log(1/u))^{3/2}\big).      \tag{7}
$$
Indeed write the parenthesis as the integral of $f(u)-f(v)$.
On $2^{-j-1}u\le v\le 2^{-j}u$, at most $O(j+1)$ short
multiplicative windows give an upper bound
$O_f((j+1)(1+\log(1/u)+j)^{3/2})$ for this difference.
Sum with weights $u2^{-j-1}$. The primitive interpretation for
a merely continuous angular function follows by the smooth
cutoff approximation in L33 §5. In particular (7) does not
charge turns already made on the way to scale $u$.

The argument retains the single-visit hypothesis for (1).
The interval lemma (3) itself also applies to the first-hit
oscillations of [L34](returns.md) and [L37](fibres.md) with
their stated losses. It does not control the cost of an
individual return in an arbitrary Jordan arc.
