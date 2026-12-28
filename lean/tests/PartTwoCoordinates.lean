import L292

/-! # Check the full finite-length theorem in coordinates

Given any two points farther apart than s, obtain four parameters of
the original traversal in [0,1) whose images are distinct, have
opposite edges equal and adjacent edges perpendicular, with AB = s.
-/

open Set
namespace L292

-- Removing the domain hypothesis leaves exactly the original conclusion.
example : RectifiableSideOfDomainLemma = (DomainLemma → RectifiablePrescribedSide) := rfl

theorem part_two_coordinates (γ : ℝ → ℂ)
    (hc : ContinuousOn γ (Icc 0 1)) (h01 : γ 0 = γ 1) (hi : InjOn γ (Ico 0 1))
    (hb : BoundedVariationOn γ (Icc 0 1)) (s : ℝ) (hs : 0 < s)
    {x y : ℝ} (hx : x ∈ Icc (0 : ℝ) 1) (hy : y ∈ Icc (0 : ℝ) 1)
    (hd : s < dist (γ x) (γ y)) :
    ∃ a ∈ Ico (0 : ℝ) 1, ∃ b ∈ Ico (0 : ℝ) 1, ∃ c ∈ Ico (0 : ℝ) 1, ∃ d ∈ Ico (0 : ℝ) 1,
      [γ a, γ b, γ c, γ d].Nodup ∧ dist (γ a) (γ b) = s ∧
      γ b - γ a = γ c - γ d ∧ γ d - γ a = γ c - γ b ∧
      (γ b - γ a).re * (γ d - γ a).re + (γ b - γ a).im * (γ d - γ a).im = 0 := by
  have hD := hd.trans_le (Metric.dist_le_diam_of_mem
    (isCompact_Icc.image_of_continuousOn hc).isBounded (mem_image_of_mem γ hx) (mem_image_of_mem γ hy))
  obtain ⟨A,u,v,hA,hB,hC,hD',hn,hu,_,hp⟩ := rectifiable_prescribed_side γ hc h01 hi hb s hs hD
  have param (z : ℂ) (hz : z ∈ γ '' Icc 0 1) : ∃ t ∈ Ico (0 : ℝ) 1, γ t = z := by
    obtain ⟨t,ht,rfl⟩ := hz
    rcases ht.2.eq_or_lt with rfl | h
    · exact ⟨0, left_mem_Ico.mpr zero_lt_one, h01⟩
    · exact ⟨t, ⟨ht.1,h⟩, rfl⟩
  obtain ⟨a,ha,ea⟩ := param _ hA
  obtain ⟨b,hb,eb⟩ := param _ hB
  obtain ⟨c,hc,ec⟩ := param _ hC
  obtain ⟨d,hd,ed⟩ := param _ hD'
  refine ⟨a,ha,b,hb,c,hc,d,hd,?_⟩
  rw [ea,eb,ec,ed]
  refine ⟨hn, ?_, ?_, ?_, ?_⟩
  · rw [dist_comm, dist_eq_norm, add_sub_cancel_left, hu]
  · abel
  · abel
  · rw [add_sub_cancel_left, add_sub_cancel_left]
    simpa [Complex.inner, mul_comm] using hp

end L292

/-- info: 'L292.part_two_coordinates' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.part_two_coordinates
