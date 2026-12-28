import Isoperimetric.Energy
import Mathlib.Tactic.Linarith

/-! # Periodic Lipschitz traversal of a rectifiable Jordan curve

Normalize by arclength on the original closed interval, then repeat the
normalized curve. Its values outside the original interval play no role.
-/

namespace L292

open Set Isoperimetric MeasureTheory Filter
open scoped NNReal Topology

/-- Repetition preserves the Lipschitz bound. Across an integer, go
from the first point to the right endpoint, then from the left endpoint
to the second point. These endpoints have the same image. -/
private theorem lipschitz_fract {X : Type*} [MetricSpace X] {f : ℝ → X} {K : ℝ≥0}
    (hf : LipschitzOnWith K f (Icc 0 1)) (h01 : f 0 = f 1) :
    LipschitzWith K (fun t : ℝ => f (Int.fract t)) := by
  apply LipschitzWith.of_dist_le_mul
  intro x y
  wlog hxy : x ≤ y generalizing x y
  · simpa only [dist_comm] using this y x (le_of_not_ge hxy)
  have h (t : ℝ) : Int.fract t ∈ Icc (0 : ℝ) 1 :=
    ⟨Int.fract_nonneg t, (Int.fract_lt_one t).le⟩
  rcases (Int.floor_mono hxy).eq_or_lt with he | hlt
  · have hd : dist (Int.fract x) (Int.fract y) = dist x y := by
      simp only [Real.dist_eq, Int.fract, he, sub_sub_sub_cancel_right]
    exact (hf.dist_le_mul _ (h x) _ (h y)).trans_eq (congrArg (fun r => K.val * r) hd)
  · have hgap : (⌊x⌋ : ℝ) + 1 ≤ (⌊y⌋ : ℝ) := by
      exact_mod_cast (show ⌊x⌋ + 1 ≤ ⌊y⌋ from hlt)
    refine (dist_triangle _ (f 1) _).trans ?_
    calc
      _ ≤ K.val * dist (Int.fract x) 1 + K.val * dist 0 (Int.fract y) := by
        refine add_le_add (hf.dist_le_mul _ (h x) _ (right_mem_Icc.mpr zero_le_one)) ?_
        rw [← h01]
        exact hf.dist_le_mul _ (left_mem_Icc.mpr zero_le_one) _ (h y)
      _ ≤ K.val * dist x y := by
        rw [← mul_add]
        apply mul_le_mul_of_nonneg_left _ K.val_nonneg
        rw [Real.dist_eq, abs_of_nonpos (sub_nonpos.mpr (h x).2),
          Real.dist_eq, abs_of_nonpos (sub_nonpos.mpr (h y).1),
          Real.dist_eq, abs_of_nonpos (sub_nonpos.mpr hxy)]
        unfold Int.fract
        linarith

private theorem range_fract {X : Type*} {f : ℝ → X} (h01 : f 0 = f 1) :
    range (fun t : ℝ => f (Int.fract t)) = f '' Icc 0 1 := by
  apply Subset.antisymm
  · rintro _ ⟨x, rfl⟩
    exact ⟨_, ⟨Int.fract_nonneg x, (Int.fract_lt_one x).le⟩, rfl⟩
  · rintro _ ⟨x, ⟨hx, hx'⟩, rfl⟩
    rcases hx'.eq_or_lt with rfl | hlt
    · exact ⟨0, by simpa using h01⟩
    · exact ⟨x, congrArg f (Int.fract_eq_self.mpr ⟨hx, hlt⟩)⟩

/-- A rectifiable Jordan curve on the unit interval admits a periodic
Lipschitz parametrization of the same trace, injective on one turn and
with nonzero velocity almost everywhere on the open interval. -/
theorem periodic_arclength_with_speed {γ : ℝ → ℂ} (hc : ContinuousOn γ (Icc 0 1))
    (h01 : γ 0 = γ 1)
    (hi : InjOn γ (Ico 0 1)) (hb : BoundedVariationOn γ (Icc 0 1)) :
    ∃ (g : ℝ → ℂ) (K : ℝ≥0), LipschitzWith K g ∧ Function.Periodic g 1 ∧
      InjOn g (Ico 0 1) ∧ range g = γ '' Icc 0 1 ∧
      ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1), deriv g a ≠ 0 := by
  let e := Complex.orthonormalBasisOneI.repr
  have h : RectifiableJordan (e ∘ γ) :=
    ⟨e.continuous.comp_continuousOn hc, congrArg e h01,
      fun _ hx _ hy he => hi hx hy (e.injective he),
      e.isometry.lipschitzWith.comp_boundedVariationOn hb⟩
  let f := e.symm ∘ arclengthParam (e ∘ γ)
  have hf := h.arclengthParam_isRectifiableJordan
  have hcl : f 0 = f 1 := congrArg e.symm hf.closed
  have hLip := e.symm.isometry.lipschitzWith.comp_lipschitzOnWith h.lipschitzOnWith_arclengthParam
  refine ⟨fun t => f (Int.fract t), _, lipschitz_fract hLip hcl, ?_, ?_, ?_, ?_⟩
  · exact fun t => congrArg f (Int.fract_add_one t)
  · intro x hx y hy he
    change f (Int.fract x) = f (Int.fract y) at he
    rw [Int.fract_eq_self.mpr hx, Int.fract_eq_self.mpr hy] at he
    exact hf.injectiveOn hx hy (e.symm.injective he)
  · rw [range_fract hcl, image_comp]
    change e.symm '' trace (arclengthParam (e ∘ γ)) = _
    rw [h.trace_arclengthParam, trace, ← image_comp]
    simp only [Function.comp_def, LinearIsometryEquiv.symm_apply_apply]
  · filter_upwards [ae_restrict_mem measurableSet_Ioo,
      ae_restrict_of_ae_restrict_of_subset Ioo_subset_Icc_self h.norm_deriv_arclengthParam_ae]
      with a ha hspeed
    have he : (fun t => f (Int.fract t)) =ᶠ[𝓝 a] f := by
      filter_upwards [Ioo_mem_nhds ha.1 ha.2] with t ht
      exact congrArg f (Int.fract_eq_self.mpr ⟨ht.1.le, ht.2⟩)
    have hv : deriv (arclengthParam (e ∘ γ)) a ≠ 0 :=
      norm_pos_iff.mp (h.length_pos.trans_eq hspeed.symm)
    have hd := (differentiableAt_of_deriv_ne_zero hv).hasDerivAt
    have hf' : deriv f a = e.symm (deriv (arclengthParam (e ∘ γ)) a) :=
      (e.symm.hasFDerivAt.comp_hasDerivAt a hd).deriv
    rw [he.deriv_eq, hf']
    exact (map_ne_zero_iff e.symm e.symm.injective).mpr hv

/-- A rectifiable Jordan curve on the unit interval admits a periodic
Lipschitz parametrization of the same trace, injective on one turn. -/
theorem periodic_arclength {γ : ℝ → ℂ} (hc : ContinuousOn γ (Icc 0 1)) (h01 : γ 0 = γ 1)
    (hi : InjOn γ (Ico 0 1)) (hb : BoundedVariationOn γ (Icc 0 1)) :
    ∃ (g : ℝ → ℂ) (K : ℝ≥0), LipschitzWith K g ∧ Function.Periodic g 1 ∧
      InjOn g (Ico 0 1) ∧ range g = γ '' Icc 0 1 := by
  obtain ⟨g, K, hl, hp, hinj, hr, _⟩ := periodic_arclength_with_speed hc h01 hi hb
  exact ⟨g, K, hl, hp, hinj, hr⟩

end L292
