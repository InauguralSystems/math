# Can a set of chord records of area zero suffice?

**Original proof plan, retained for comparison.** The proof drafts
[L298](notes/chordtime.md) and [L299](notes/chordcomponent.md)
now address the target below. The checkpoints correspond to the
[finite splitting](notes/recordsplit.md), the [return
calculation](notes/recordreturn.md), and the real translation argument
in its final section. The positive-area component case remains open.
No lemma relies on the plan itself.

## Target and controls

In the notation of [L295](notes/chordboxes.md), let $0<s<D$ and
suppose the trace and the set $M$ of chord records at $s$ both have
area zero. Can one get a rectangle of side $s$ outside the countable
exception $T$ in [L293](notes/chordmesh.md) and the invariant length
$w$ in [L287](notes/chordmedian.md)? The goal here is to drop the
summability condition on pairs of trace boxes. Even success would
leave the comparison with the companion length open.

The following reductions concern the ordinary Tamarkin category over
a real translation line. See [Asano–Ike on completeness](https://arxiv.org/abs/2201.02598)
and [their rectangle paper](https://arxiv.org/abs/2412.21057).
A time in this plan is a real number throughout. Reducing modulo
the enclosed area would destroy the proposed large-translation test.

## A candidate object in the displacement plane

Normalize the interior area to $\pi$. For a pair $V,R$ put
$u=R-V,\ m=(R+V)/2,\ p=-im$. Then $p\cdot du=-\det(m,du)$.
The first plane has the reversed symplectic form. For the round
model try the sheaf
$$
 g(r)=\int_0^{\min(r,2)}\sqrt{1-v^2/4}\,dv,\qquad
 E_0=\mathbf k_{\{g(|u|)\le t<\pi-g(|u|)\}} .
$$
Check its positive microsupport by taking the two nested epigraphs.
For $0<|u|<2$ the two momenta are exactly those of the unit circle
pairs. At $|u|=2$ the derivatives agree. At $u=0$ allow the whole
diagonal disk. The defining strip is connected, suggesting
indecomposability, and it has time width at most $\pi$.

Transport by the area chart in both physical planes, using reflection
for the reversed sign. One needs to justify this in the ordinary
category, including the linear change to $(u,p)$, support cutoffs,
and invertibility at a uniform limit. The diagonal disk stays over
$u=0$. Check that the resulting positive representative $E$ still
has spatial microsupport over displacements of lengths both below
and above $s$. An upper inclusion by approximation alone would
not prove this. Try the inverse kernel on a missing open set.

If these checks pass, $W=E|_{|u|=s}$ should be nonzero. Otherwise
the localization triangle at the circle would split $E$ as the
direct sum of extensions by zero from the two complementary open
sets. Verify nonvanishing in the positive category, commutation
with the time projector, and a positive lower bound for the
translation lifetime of the smooth approximating restrictions $W_j$.
Here lifetime means the first shift at which the natural translation
map vanishes, using the infimum. Interleaving convergence would
transfer a positive lifetime. The momentum on the circle is
$p\cdot (si e)=-s h$, so the reduced support should lie in the
rescaled record set $(\theta,-s h)$.

## How to localize and test a component

If there is no such rectangle then the record map on $X_s$ is a
homeomorphism. Outside $T$, every subcontinuum of $M$ has at most
two complementary domains in the compactified cylinder by L295 §5.
Outside $w$ no component is invariant under reversal. In particular
a component separating the poles cannot have zero signed area in
the sense of L295 (6). Its distinct reversed partner would be a
second such component.

Try the following steps in order.

1. **Separate disjoint compact pieces.** Start with one smooth
   approximation, compact in time, and a clopen partition of the
   limiting records. Late approximations have reduced support inside
   disjoint neighborhoods of the pieces. For two pieces use a
   smooth Hamiltonian constant one near the first and zero near the
   second. Combine its flow for time $x-y$ with a translation by $y$,
   choosing signs so the two times act independently. In the two
   time coordinates the nonzero covectors should project to single
   coordinate axes. Use the [rectangle lemma](notes/rectglue.md)
   with the spatial variable retained. Sending both lower edges
   outside the time support may give a direct sum of two objects,
   one on each piece. Verify the limiting maps and support of the
   summands. A decomposition of just a group at one level would
   be insufficient.
2. **Keep a positive lifetime.** For an actual finite direct sum the
   lifetime is the largest summand lifetime. Refine finite clopen
   partitions and take a subsequence to find a component carrying
   summands of uniformly positive lifetime on arbitrarily late
   approximations. In this step use the compact component quotient,
   without assuming components open.
3. **Test a thin neighborhood.** A null continuum with one
   complementary domain can be surrounded by a disk of arbitrarily
   small area if holes in its neighborhoods can be filled at small
   cost. With two domains try an annulus of arbitrarily small area,
   constructed from smooth neighborhoods as in L295 §4. The disk
   case suggests displacement. In the annular case straighten the
   annulus by a symplectic change of coordinates and run a full
   rotation. For an essential annulus use the angular cotangent
   coordinate. For a contractible annulus use a planar disk chart.
   The generator on the annulus should vary by at most its area,
   and its mean should approach the signed enclosed area, which is
   nonzero. Check the quantized return, including the cohomological
   shift, and prove the comparison using oscillation just on the
   swept reduced support. The cutoff far from that support need not
   have small oscillation.
4. **Check escape in real time.** If the return recovers a summand
   up to grading, this comparison would bring it close to its own
   time translate by a nonzero constant. Iterate a fixed number of
   periods before shrinking the annulus. One needs uniform time
   control of the persistent parts of the summands. A possible
   source is the interleaving of the full restrictions with one
   fixed compact-time approximation. A summand's padded identity
   factors through that same approximation by inclusion and
   projection. Test whether such factorizations at widely separated
   times have zero composite. No uniform bound on the extreme
   primitive values of all approximations is available.

Useful controls are the round model, two separated graphs of record
heights, and an immersed loop with two lobes of opposite signed
areas. The last has more than two complementary domains. Merely
knowing the total signed action vanishes cannot rule it out.
