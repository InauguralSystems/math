# A337 · Can every coil play every role on the spiral family?

Status: Proof draft

## 1. The hypothesis about roles

A point on a spiral limit occurs in all four roles in the family
of squares. Requiring actual partner slots for all those roles is
much stronger. Even approximate matches in all roles are impossible
in the following sense. This test is independent of the exit
argument and the spiral profiles inside the slots.

Use the opposite or single spirals of [A316](criticalspiral.md),
with the model asymptotics of [A311 §1](slidingcuts.md) on the
participating arms. In the single-arm case all partners must be
on that arm. Write $P(x)=x\exp(i\omega\log x)$ and use one
normalized square $Z=(1,B,C,D)$ with distinct nonzero radii and
$1$ the largest. The entries are on $P,-P$ in the opposite case
and on $P$ in the single case.

Take any infinite collection of slots accumulating only at zero
as in [A331](roundtails.md). Suppose each sufficiently small slot
in the collection can play **each** of $A,B,C,D$ in some group
within the collection, with the four model centers within $o(m)$
of a square, $m$ the minimum slot scale in that group. The
positions divided by the center in role $A$ must tend to $Z$,
with the prescribed arm labels up to interchanging both arms
together in the opposite case. These conditions hold along every
sequence of the required matches toward zero. Thus for a source
in role $j$ with model arclength $s$, a partner in role $k$ has
parameter $(|Z_k|/|Z_j|+o(1))s$. Indeed distance from zero is
asymptotic to arclength divided by $|1+i\omega|$.

We derive a contradiction. In particular one cannot arrange
this by finding a special choice of slot radii, even allowing
them to drift slowly relative to distance.

## 2. The logs do not lie on one lattice

Suppose $|B|,|C|,|D|$ were $t^b,t^c,t^d$ for $0<t<1$ and
positive integers $b,c,d$. Since $1+|C|^2=|B|^2+|D|^2$ and
$|B|,|D|<1$, we have $|C|<\min(|B|,|D|)$ and hence
$c>\max(b,d)$. Now $B,C,D$ are signed powers with these
exponents of $q=P(t)$ by multiplicativity. The relation
$1+C=B+D$ gives a polynomial in $q$ with leading and constant
coefficients equal to $\pm1$, since the exponents are distinct.
Hence $q$ is an algebraic unit. Under each complex embedding
of $\mathbb Q(q,i)$ its image $z$ still gives four vertices of
a square by the same signed powers. Indeed $i$ goes to $i$ or
$-i$, allowing both orders. Equating opposite sums of squared
moduli gives
$$
                       1+u^c=u^b+u^d,\qquad u=|z|^2 .
$$
There are at most two positive roots by Descartes' rule of signs.
In increasing order of exponent the signs are $+,-,-,+$. The roots
already include $t^2<1$ and $1$. Every conjugate thus has
modulus at most one and at least one has modulus below one,
contrary to the unit norm. In particular the three negative
logs of the radii cannot all be rational multiples of one number.

## 3. A role change preserves the order of slots

For a fixed source role and slot, the partner slots are unique
sufficiently near zero. Indeed otherwise rescale a contrary
sequence by the source parameter $s$. Both triples of other
parameters have the same limit, with the same arms, and the
square residuals differ by $o(\mu/s)$, where $\mu$ is the
source slot scale. Fixing that corner, the three moving columns
are independent by A331. Project to three independent components
as in [A325 §3](balancedcaps.md). The uniform lower Lipschitz
bound on a neighborhood puts the partner centers within $o(\mu)$
of each other in arclength. By comparability and disjointness
of slots the partners coincide. This argument also compares a
chosen match and the reverse of another chosen match. Reversing
the roles therefore gives the inverse map sufficiently near zero.

The map from role $j$ to role $k$ on a fixed source arm is
eventually increasing in outward arclength. This follows from
the limiting ratios for two source parameters separated by a
fixed relative amount. Otherwise take $s,s+\Delta$ with
$0<\Delta=o(s)$. Disjointness gives $\Delta\ge\mu$ and the
two residuals in physical units are $o(\Delta)$ by comparability.
Fix both source parameters at $s$ in those equations, changing
the second residual by $O(\Delta)$. The same lower Lipschitz
estimate puts all partner parameter differences at $O(\Delta)$.
Return to the actual sources, divide all four differences by
$\Delta$ and pass to a subsequential limit. By $C^1$ convergence
of the rescaled models, this gives an infinitesimal square
motion with source speed one. Indeed the residual differences
divided by $\Delta$ tend to zero, and integrating the model derivative
over each parameter interval gives the tangent times the
parameter difference up to $o(\Delta)$.

The motion is unique by the three-column condition. Varying the
spiral scale gives exactly such a motion. Multiplying all four
positions by $P(a)$ scales all four arclength parameters by
$a$. After normalizing source speed to one, the target speed is
$|Z_k|/|Z_j|>0$. This rules out a reversal or tie.

## 4. Two incompatible shifts

Start on any arm with infinitely many slots of the collection.
Apply $A\to B$ twice, taking the intermediate slot in role $A$
on the second application. This returns to the same arm even
for opposite spirals. The map is increasing and covers every
sufficiently small slot of the collection on this arm, since
the two inverse changes are available at every late slot and
all the ratios are fixed in the limit. List the slots on the
arm in decreasing parameter order $s_n$. Then the map is
eventually an integer shift $n\mapsto n+k_B$. Indeed it cannot
skip a late index between consecutive images. Moreover
$$
                    s_{n+k_B}/s_n\longrightarrow |B|^2<1 ,
$$
so $k_B>0$. Likewise we get positive shifts $k_C,k_D$. Iterating
the first shift $k_C$ times and the second $k_B$ times gives
$|B|^{2k_C}=|C|^{2k_B}$. The same holds with $D$ in place of
$C$, contradicting §2.

## 5. A single chain is different

On an inward chain with center distances $d_n\to0$ put
$a_n=\mu_n/d_n$. Exact proportionality would keep $a_n$
constant, incompatible with $\mu_n=o(s_n)$ since $d_n$ is
comparable to $s_n$. Even
$$
                 \sum_n |\log(a_{n+1}/a_n)|<\infty
$$
would force a positive limit by telescoping. Mere $o(1)$
errors in the log increments do not suffice. For example take
$d_n=q^n$ with fixed $0<q<1$ and $\mu_n=d_n/\log(1/d_n)$.
Then $\mu_{n+1}/\mu_n\to q$, while $a_n\to0$ and the log
increments have magnitudes $\log(1+1/n)$. This is a test of
the ratio inference alone.

A single sequence of matched groups does not give the hypothesis
of §1. The other roles on the limiting family could have no
matching slots. The aligned groups in [A334](roundlock.md) live
on different limits and use only one role per slot.
