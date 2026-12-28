import L292

/-! # Check the conditional theorem in coordinates

Ask for four points on the original trace. Opposite directed edges
agree, the adjacent edges have zero dot product, and AB has length s.
The domain lemma stays an argument of the test.
-/

open Set

namespace L292

theorem conditional_coordinates (h : DomainLemma) (γ : ℝ → ℂ)
    (hc : ContinuousOn γ (Icc 0 1)) (h01 : γ 0 = γ 1) (hi : InjOn γ (Ico 0 1))
    (hb : BoundedVariationOn γ (Icc 0 1)) (s : ℝ) (hs : 0 < s)
    (hd : s < Metric.diam (γ '' Icc 0 1)) :
    ∃ A B C D : ℂ, A ∈ γ '' Icc 0 1 ∧ B ∈ γ '' Icc 0 1 ∧ C ∈ γ '' Icc 0 1 ∧
      D ∈ γ '' Icc 0 1 ∧ [A, B, C, D].Nodup ∧ dist A B = s ∧
      B - A = C - D ∧ D - A = C - B ∧
      (B - A).re * (D - A).re + (B - A).im * (D - A).im = 0 := by
  obtain ⟨A, u, v, hA, hB, hC, hD, hn, hu, _, hp⟩ :=
    rectifiable_side_of_domain_lemma h γ hc h01 hi hb s hs hd
  refine ⟨A, A + u, A + u + v, A + v, hA, hB, hC, hD, hn, ?_, ?_, ?_, ?_⟩
  · rw [dist_comm, dist_eq_norm, add_sub_cancel_left, hu]
  · abel
  · abel
  · rw [add_sub_cancel_left, add_sub_cancel_left]
    simpa [Complex.inner, mul_comm] using hp

end L292

/-- info: 'L292.conditional_coordinates' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.conditional_coordinates
