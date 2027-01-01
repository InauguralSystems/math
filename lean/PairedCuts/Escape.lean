import PairedCuts.Nearby
import Mathlib.Tactic.Linarith

/-!
# Controlling samples outside a compact window

For a nonempty compact target, a candidate's short length is bounded above
by the target diameter plus the total defect. A candidate leaving the
diameter-plus-one ball around a target point costs at least one unit of
defect. Its scale is therefore bounded by a fixed multiple of its defect.
-/

set_option autoImplicit false

open Set Metric

namespace PairedCuts

/-- Project one vertex to a nearest target point and use the triangle inequality. -/
theorem shortLength_le_diam_add_nearbyError {Γ : Set ℂ} (hc : IsCompact Γ)
    (hne : Γ.Nonempty) (A B C D : ℂ) :
    shortLength A B D ≤ diam Γ + nearbyError Γ A B C D := by
  obtain ⟨a, ha, he⟩ := hc.exists_infDist_eq_dist hne A
  calc
    shortLength A B D ≤ ‖B - A‖ := min_le_left _ _
    _ = dist B A := (dist_eq_norm _ _).symm
    _ ≤ dist B a + dist A a := dist_triangle_right _ _ _
    _ ≤ diam Γ + nearbyError Γ A B C D := by
      unfold nearbyError
      linarith only [he, dist_le_infDist_add_diam (x := B) hc.isBounded ha,
        squareError_nonneg A B C D, infDist_nonneg (x := C) (s := Γ),
        infDist_nonneg (x := D) (s := Γ)]

/-- The window can be centered at any target point. Its radius also works as
the slope in the estimate, independently of the location of the target. -/
theorem escape_bound_diam {Γ : Set ℂ} (hc : IsCompact Γ) {o : ℂ} (ho : o ∈ Γ)
    {p : ℝ × ℝ} (hp : p ∈ nearbySet Γ Set.univ)
    (hout : p ∉ nearbySet Γ (closedBall o (diam Γ + 1))) :
    p.2 ≤ (diam Γ + 1) * (p.1 - p.2) := by
  rcases hp with rfl | ⟨⟨A, B, C, D⟩, _, rfl⟩
  · exact (hout (nearbySet_zero Γ _)).elim
  · have hcost : 1 ≤ nearbyError Γ A B C D := by
      by_contra! hsmall
      have inside (x : ℂ) (hx : infDist x Γ ≤ 1) : x ∈ closedBall o (diam Γ + 1) := by
        apply mem_closedBall.mpr
        linarith only [hx, dist_le_infDist_add_diam (x := x) hc.isBounded ho]
      have hA : 0 ≤ infDist A Γ := infDist_nonneg
      have hB : 0 ≤ infDist B Γ := infDist_nonneg
      have hC : 0 ≤ infDist C Γ := infDist_nonneg
      have hD : 0 ≤ infDist D Γ := infDist_nonneg
      have hE := squareError_nonneg A B C D
      unfold nearbyError at hsmall
      apply hout
      refine nearbyReport_mem (inside A ?_) (inside B ?_) (inside C ?_) (inside D ?_)
      all_goals linarith only [hsmall, hA, hB, hC, hD, hE]
    change shortLength A B D ≤ (diam Γ + 1) *
      ((nearbyReport Γ A B C D).1 - (nearbyReport Γ A B C D).2)
    rw [nearbyReport_gap, add_mul, one_mul]
    exact (shortLength_le_diam_add_nearbyError hc ⟨o, ho⟩ A B C D).trans
      (add_le_add_left (le_mul_of_one_le_right diam_nonneg hcost) _)

theorem escape_bound {Γ : Set ℂ} (hc : IsCompact Γ) (hne : Γ.Nonempty) :
    ∃ Ω : Set ℂ, IsCompact Ω ∧ Γ ⊆ Ω ∧
      ∃ M : ℝ, 0 < M ∧ ∀ p ∈ nearbySet Γ Set.univ,
        p ∉ nearbySet Γ Ω → p.2 ≤ M * (p.1 - p.2) := by
  obtain ⟨o, ho⟩ := hne
  refine ⟨closedBall o (diam Γ + 1), isCompact_closedBall _ _, ?_,
    diam Γ + 1, add_pos_of_nonneg_of_pos diam_nonneg one_pos,
    fun _ hp hout => escape_bound_diam hc ho hp hout⟩
  intro x hx
  exact mem_closedBall.mpr ((dist_le_diam_of_mem hc.isBounded hx ho).trans (lt_add_one _).le)

end PairedCuts
