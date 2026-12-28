import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Normed.Module.Convex

/-!
# Parallel lines near a point with nonzero directional second derivative

The local multiplicity bound in §3 of *Inscribed rectangles with a prescribed side*.
-/

namespace L292
open Set Metric

/-- Three visits to the same level force a zero of the second derivative
between the first and last visits, by two applications of Rolle's theorem. -/
private theorem rolle_twice {g g' g'' : ℝ → ℝ}
    (hg : ∀ t, HasDerivAt g (g' t) t) (hg' : ∀ t, HasDerivAt g' (g'' t) t)
    {a b c : ℝ} (hab : a < b) (hbc : b < c) (he : g a = g b) (he' : g b = g c) :
    ∃ t ∈ Ioo a c, g'' t = 0 := by
  have hc : Continuous g := continuous_iff_continuousAt.mpr fun t => (hg t).continuousAt
  have hc' : Continuous g' := continuous_iff_continuousAt.mpr fun t => (hg' t).continuousAt
  obtain ⟨x, hx, hx'⟩ := exists_hasDerivAt_eq_zero (f' := g') hab hc.continuousOn he
    (fun t _ => hg t)
  obtain ⟨y, hy, hy'⟩ := exists_hasDerivAt_eq_zero (f' := g') hbc hc.continuousOn he'
    (fun t _ => hg t)
  obtain ⟨t, ht, ht'⟩ := exists_hasDerivAt_eq_zero (f' := g'') (hx.2.trans hy.1)
    hc'.continuousOn (hx'.trans hy'.symm) (fun t _ => hg' t)
  exact ⟨t, ⟨hx.1.trans ht.1, ht.2.trans hy.2⟩, ht'⟩

/-- Within one ball about `z`, every line parallel to `v` meets each level of `f`
at most twice. It suffices to require the two outer points to lie in the ball. -/
theorem local_line_bound {f : ℝ × ℝ → ℝ} (hf : ContDiff ℝ 2 f) {z v : ℝ × ℝ}
    (hv : fderiv ℝ (fderiv ℝ f) z v v ≠ 0) :
    ∃ r > 0, ∀ (p : ℝ × ℝ) (a b c : ℝ), a < b → b < c →
      p + a • v ∈ ball z r → p + c • v ∈ ball z r →
      f (p + a • v) = f (p + b • v) → f (p + b • v) ≠ f (p + c • v) := by
  have hf' : ContDiff ℝ 1 (fderiv ℝ f) := hf.fderiv_right (by norm_num)
  let D (x : ℝ × ℝ) := fderiv ℝ (fderiv ℝ f) x v v
  have hD : Continuous D :=
    ((hf'.continuous_fderiv one_ne_zero).clm_apply continuous_const).clm_apply continuous_const
  obtain ⟨r, hr, hne⟩ := Metric.eventually_nhds_iff.mp (hD.continuousAt.eventually_ne hv)
  refine ⟨r, hr, ?_⟩
  intro p a b c hab hbc ha hc he he'
  let l (t : ℝ) := p + t • v
  have hl (t : ℝ) : HasDerivAt l v t := by
    simpa only [one_smul] using ((hasDerivAt_id' t).smul_const v).const_add p
  let g' (t : ℝ) := fderiv ℝ f (l t) v
  have hg (t : ℝ) : HasDerivAt (f ∘ l) (g' t) t :=
    (hf.differentiable (by norm_num) (l t)).hasFDerivAt.comp_hasDerivAt t (hl t)
  have hg' (t : ℝ) : HasDerivAt g' (D (l t)) t := by
    have hd := (hf'.differentiable one_ne_zero (l t)).hasFDerivAt.comp_hasDerivAt t (hl t)
    simpa only [map_zero, add_zero] using! hd.clm_apply (hasDerivAt_const t v)
  obtain ⟨t, ht, ht'⟩ := rolle_twice hg hg' hab hbc he he'
  have hconv : Convex ℝ (l ⁻¹' ball z r) :=
    ((convex_ball z r).translate_preimage_right p).linear_preimage
      (LinearMap.toSpanSingleton ℝ _ v)
  exact hne (hconv.ordConnected.out ha hc (Ioo_subset_Icc_self ht)) ht'

end L292

/-- info: 'L292.local_line_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.local_line_bound
