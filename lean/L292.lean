import L292.Regular
import L292.Pair
import L292.LineBound
import L292.Smooth
import L292.AEStatement
import L292.ArcLength
import L292.GridPacking
import L292.ContinuousAction
import L292.Domain
import L292.LocalDomain
import L292.PartTwoStatement

/-! # Inscribed rectangles with a prescribed side, L292

`smooth_prescribed_side` and `rectifiable_prescribed_side` prove parts
1 and 2 at every length strictly between zero and the diameter. The
finite-length theorem uses the local domain lemma. Separate proofs
cover almost every length by grid counting and regular lengths by a flow.
-/

namespace L292

/-- The vector formulation forces the four displayed vertices to be distinct. -/
theorem vertices_distinct {s : ℝ} {A u v : ℂ} (hs : 0 < s) (hu : ‖u‖ = s)
    (hv : v ≠ 0) (hp : inner ℝ u v = 0) :
    [A, A + u, A + u + v, A + v].Nodup := by
  have hne : u ≠ 0 := norm_pos_iff.mp (hu.symm ▸ hs)
  have hdiff : u ≠ v := by
    rintro rfl
    exact hne (inner_self_eq_zero.mp hp)
  have hsum : u + v ≠ 0 := by
    intro h
    rw [eq_neg_of_add_eq_zero_left h, inner_neg_left, neg_eq_zero] at hp
    exact hv (inner_self_eq_zero.mp hp)
  simp [List.nodup_cons, add_assoc, hne, hv, hdiff, hsum]

/-- The traversal may stop. Only the differential of the chord length
must be nonzero at each pair of endpoints on the prescribed level. -/
theorem prescribed_side_of_regular_length (γ : ℝ → ℂ) (hγ : ContDiff ℝ 2 γ)
    (hp : Function.Periodic γ 1) (hi : Set.InjOn γ (Set.Ico 0 1))
    (s : ℝ) (hs : 0 < s) (hD : s < Metric.diam (Set.range γ))
    (hr : RegularLength γ s) :
    ∃ A u v : ℂ, A ∈ Set.range γ ∧ A + u ∈ Set.range γ ∧
      A + u + v ∈ Set.range γ ∧ A + v ∈ Set.range γ ∧
      ‖u‖ = s ∧ v ≠ 0 ∧ inner ℝ u v = 0 := by
  obtain ⟨a, b, n, ha, hb, ha1, hb1, hn, hinj, hdis⟩ :=
    regular_motion hγ hp hi hs hD hr
  exact rectangle_of_motion (hγ.of_le (by norm_num)) hp hs ha hb ha1 hb1 hn hinj hdis

/-- The paper's regular-value case, with its regular C² traversal. -/
theorem smooth_regular (γ : ℝ → ℂ) (hγ : ContDiff ℝ 2 γ) (_velocity : ∀ t, deriv γ t ≠ 0)
    (hp : Function.Periodic γ 1) (hi : Set.InjOn γ (Set.Ico 0 1))
    (s : ℝ) (hs : 0 < s) (hD : s < Metric.diam (Set.range γ))
    (hr : RegularLength γ s) :
    ∃ A u v : ℂ, A ∈ Set.range γ ∧ A + u ∈ Set.range γ ∧
      A + u + v ∈ Set.range γ ∧ A + v ∈ Set.range γ ∧
      ‖u‖ = s ∧ v ≠ 0 ∧ inner ℝ u v = 0 :=
  prescribed_side_of_regular_length γ hγ hp hi s hs hD hr

open Set MeasureTheory
open scoped NNReal

/-- The chord length oscillates by at most the sum of the two endpoint
displacements. This is the only estimate the grid argument needs. -/
private theorem ae_chord_packing {γ : ℝ → ℂ} {K : ℝ≥0} (hγ : LipschitzWith K γ)
    (hp : Function.Periodic γ 1) :
    ∀ᵐ s : ℝ ∂volume, FinePacking {p // ‖torusChord γ p‖ = s} := by
  apply ae_level_packing _ K.coe_nonneg
  intro a b c d
  simp only [torusChord, torusEnds_coe hp]
  refine (abs_norm_sub_norm_le _ _).trans ?_
  rw [show γ b - γ a - (γ d - γ c) = γ b - γ d - (γ a - γ c) by abel,
    mul_add, add_comm ((K : ℝ) * _)]
  refine (norm_sub_le _ _).trans ?_
  simp only [← dist_eq_norm, ← Real.dist_eq]
  exact add_le_add (hγ.dist_le_mul b d) (hγ.dist_le_mul a c)

/-- On any rectifiable Jordan curve, Lebesgue-almost every length between
zero and the diameter is the side of an inscribed rectangle. -/
theorem rectifiable_ae_prescribed_side : RectifiableAEPrescribedSide := by
  intro γ hc h01 hi hb
  obtain ⟨g, K, hg, hp, hgi, he⟩ := periodic_arclength hc h01 hi hb
  rw [← he, ae_restrict_iff' measurableSet_Ioo]
  filter_upwards [ae_chord_packing hg hp] with s hpack hs
  obtain ⟨A, u, v, hA, hB, hC, hD, hu, hv, huv⟩ :=
    rectangle_of_chord_packing hg.locallyLipschitz (chord_action_lipschitz hg hp)
      hp hgi hs.1 hs.2 hpack
  exact ⟨A, u, v, hA, hB, hC, hD, vertices_distinct hs.1 hu hv huv, hu, hv, huv⟩

/-- §§6–7 of L292, conditional on the domain lemma from §4. The original
finite-length traversal need not be Lipschitz or have nonzero speed. -/
theorem rectifiable_side_of_domain_lemma : RectifiableSideOfDomainLemma := by
  intro hd γ hc h01 hi hb
  obtain ⟨g, L, hg, hp, hgi, he, hv⟩ := periodic_arclength_with_speed hc h01 hi hb
  rw [← he]
  intro s hs hD
  obtain ⟨A, u, v, hA, hB, hC, hD', hu, hv', huv⟩ :=
    rectangle_of_domain_lemma hd hg hp hgi hv hs hD
  exact ⟨A, u, v, hA, hB, hC, hD', vertices_distinct hs hu hv' huv, hu, hv', huv⟩

/-- Part 2 of L292. Every positive length below the diameter of a
rectifiable Jordan curve is a side of an inscribed rectangle. -/
theorem rectifiable_prescribed_side : RectifiablePrescribedSide :=
  rectifiable_side_of_domain_lemma local_domain_lemma.domainLemma

end L292

/-- info: 'L292.smooth_regular' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.smooth_regular

/-- info: 'L292.prescribed_side_of_regular_length' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.prescribed_side_of_regular_length

/-- info: 'L292.rectifiable_ae_prescribed_side' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.rectifiable_ae_prescribed_side

/-- info: 'L292.rectifiable_side_of_domain_lemma' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.rectifiable_side_of_domain_lemma

/-- info: 'L292.rectifiable_prescribed_side' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.rectifiable_prescribed_side
