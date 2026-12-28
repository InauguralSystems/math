# L292 §§4–5 and part 2

The first target is [LocalDomainLemma](L292/LocalDomainStatement.lean).
Assume the record is injective on the compact set K alone. Suppose K
has exactly one nonpolar complementary component U.

1. Fill U from inside with grid squares. The endpoint actions cancel.
   Bound the remaining signed area by the area of a shrinking collar
   of K. The chord level is null by the two-circle intersection bound.
2. Express signed area as the integral of winding. Control winding in
   L¹ by the Lipschitz bound and square area. Use subdivision and the
   nullity of the record image of K to rule out concentration there.
3. On compact plane sets use circle maps modulo real lifts, equivalently
   nonvanishing complex maps modulo continuous logarithms. Prove generation
   and independence by directions from complementary components. Transfer
   across the record homeomorphism on K and account for the polar class.
   The winding is nonzero on one region and zero elsewhere, contradicting
   the area computation.
4. Apply LocalDomainLemma.domainLemma and the theorem of §§6–7 to get
   [RectifiablePrescribedSide](L292/PartTwoStatement.lean). Include the
   unconditional result in the independent nanoda check.
