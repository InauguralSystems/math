import L292.EdgeAngle

/-! # A square avoiding the target has angular increment zero

A logarithm on the whole closed square supplies the same values at
shared corners, so the changes on its four sides telescope.
-/

open Set
open scoped NNReal

namespace L292

variable {f : ℝ × ℝ → ℂ} {L : ℝ≥0} {x y w : ℝ} {p : ℂ}

theorem horizontal_lipschitz (hf : LipschitzWith L f) (y : ℝ) :
    LipschitzWith L (horizontal f y) := by
  refine LipschitzWith.of_dist_le_mul fun a b => ?_
  simpa [horizontal, Prod.dist_eq] using hf.dist_le_mul (a,y) (b,y)

theorem vertical_lipschitz (hf : LipschitzWith L f) (x : ℝ) :
    LipschitzWith L (vertical f x) := by
  refine LipschitzWith.of_dist_le_mul fun a b => ?_
  simpa [vertical, Prod.dist_eq] using hf.dist_le_mul (x,a) (x,b)

theorem cellAngle_eq_zero (hf : LipschitzWith L f) (hw : 0 ≤ w)
    (hn : ∀ z ∈ Icc x (x+w) ×ˢ Icc y (y+w), f z ≠ p) : cellAngle f x y w p = 0 := by
  have hx : x ≤ x + w := le_add_of_nonneg_right hw
  have hy : y ≤ y + w := le_add_of_nonneg_right hw
  obtain ⟨g, hg, he⟩ := hasLog_of_convex ((convex_Icc x (x+w)).prod (convex_Icc y (y+w)))
    (show (x,y) ∈ Icc x (x+w) ×ˢ Icc y (y+w) from ⟨left_mem_Icc.mpr hx, left_mem_Icc.mpr hy⟩)
    (hf.continuous.sub (continuous_const (y := p))) (fun z hz => sub_ne_zero.mpr (hn z hz))
  have hh (b : ℝ) (hb : b ∈ Icc y (y+w)) :
      ang (horizontal f b) x (x+w) p = (g (x+w,b)).im - (g (x,b)).im := by
    exact ang_eq_log (horizontal_lipschitz hf b) hx (g := fun t => g (t,b))
      (hg.comp (continuous_id.prodMk continuous_const).continuousOn (fun _ ht => ⟨ht,hb⟩))
      (fun t ht => he (t,b) ⟨ht,hb⟩)
  have hv (a : ℝ) (ha : a ∈ Icc x (x+w)) :
      ang (vertical f a) y (y+w) p = (g (a,y+w)).im - (g (a,y)).im := by
    exact ang_eq_log (vertical_lipschitz hf a) hy (g := fun t => g (a,t))
      (hg.comp (continuous_const.prodMk continuous_id).continuousOn (fun _ ht => ⟨ha,ht⟩))
      (fun t ht => he (a,t) ⟨ha,ht⟩)
  simp only [cellAngle, cellSum]
  rw [hh _ (left_mem_Icc.mpr hy), hh _ (right_mem_Icc.mpr hy),
    hv _ (left_mem_Icc.mpr hx), hv _ (right_mem_Icc.mpr hx)]
  ring

end L292
