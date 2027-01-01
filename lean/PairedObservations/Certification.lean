import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith

/-!
# What a report can certify

The type X is the class of admissible runs. A decoder on the range need
only answer reports that actually occur. Existence does not imply an
effective procedure to construct the decoder.
-/

namespace PairedObservations

variable {X R Y : Type*}

/-- PO1, including the case of no runs and an empty target type. -/
theorem certificate_iff (report : X → R) (target : X → Y) :
    (∃ decode : Set.range report → Y,
      ∀ x, decode ⟨report x, x, rfl⟩ = target x) ↔
    ∀ x y, report x = report y → target x = target y := by
  constructor
  · rintro ⟨decode, h⟩ x y hxy
    rw [← h x, ← h y]
    exact congrArg decode (Subtype.ext hxy)
  · intro h
    refine ⟨fun r => target r.property.choose, fun x => ?_⟩
    let r : Set.range report := ⟨report x, x, rfl⟩
    exact h _ x r.property.choose_spec

/-- A refinement cannot destroy an exact certificate as long as the
target and the class of runs stay fixed. -/
theorem refine_report {report : X → R} {target : X → Y}
    (h : ∀ x y, report x = report y → target x = target y)
    {S : Type*} (extra : X → S) :
    ∀ x y, (report x, extra x) = (report y, extra y) → target x = target y :=
  fun x y hxy => h x y (congrArg Prod.fst hxy)

/-- PO1 with an absolute tolerance. The midpoint works even when the
endpoints of the compatible set are not attained. -/
theorem tolerance_iff {S : Set ℝ} (hne : S.Nonempty)
    (hlo : BddBelow S) (hhi : BddAbove S) (ε : ℝ) :
    (∃ z : ℝ, ∀ y ∈ S, |y - z| ≤ ε) ↔ sSup S - sInf S ≤ 2 * ε := by
  constructor
  · rintro ⟨z, hz⟩
    have upper : sSup S ≤ z + ε :=
      csSup_le hne fun y hy => by linarith [(abs_le.mp (hz y hy)).2]
    have lower : z - ε ≤ sInf S :=
      le_csInf hne fun y hy => by linarith [(abs_le.mp (hz y hy)).1]
    linarith
  · intro h
    refine ⟨(sInf S + sSup S) / 2, fun y hy => abs_le.mpr ?_⟩
    constructor <;> linarith [csInf_le hlo hy, le_csSup hhi hy]

end PairedObservations
