import L292.Regular
import L292.Pair
import L292.LineBound
import L292.Smooth

/-! # Inscribed rectangles with a prescribed side, L292

`smooth_prescribed_side` proves the first assertion of the paper at all
lengths strictly between zero and the diameter. The regular-length
theorems below use the separate flow argument.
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

end L292

/-- info: 'L292.smooth_regular' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.smooth_regular

/-- info: 'L292.prescribed_side_of_regular_length' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.prescribed_side_of_regular_length
