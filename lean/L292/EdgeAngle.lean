import L292.Edge
import L292.LipArea
import L292.LogClass
import Mathlib.Topology.Algebra.Module.LocallyConvex

/-! # Angular increments and logarithms on edges

A continuous logarithm of a Lipschitz path is itself Lipschitz on a
compact interval. The imaginary part therefore integrates the angular
velocity. On a square avoiding the target, one logarithm covers all
four sides and the increments telescope.
-/

open Set Filter Topology MeasureTheory Metric
open scoped NNReal

namespace L292

variable {f : ℝ → ℂ} {a b c : ℝ} {L : ℝ≥0} {p : ℂ}

set_option maxHeartbeats 600000 in
private theorem lip_of_log (hf : LipschitzWith L f)
    {g : ℝ → ℂ} (hg : ContinuousOn g (Icc a b))
    (he : ∀ t ∈ Icc a b, Complex.exp (g t) = f t - p) :
    ∃ C, LipschitzOnWith C g (Icc a b) := by
  refine LocallyLipschitzOn.exists_lipschitzOnWith_of_compact isCompact_Icc ?_
  intro t ht
  let G (z : ℂ) := Complex.log ((z - p) / (f t - p)) + g t
  have hs : (f t - p) / (f t - p) ∈ Complex.slitPlane := by
    rw [div_self (by rw [← he t ht]; exact Complex.exp_ne_zero _)]
    exact Complex.one_mem_slitPlane
  have hG : ContDiffAt ℂ 1 G (f t) :=
    ((Complex.contDiffAt_log hs).comp (f t)
      ((contDiffAt_id.sub contDiffAt_const).div_const _)).add contDiffAt_const
  obtain ⟨C, U, hu, hU⟩ := hG.exists_lipschitzOnWith
  have hm : ∀ᶠ v in 𝓝[Icc a b] t, -Real.pi < (g v - g t).im ∧
      (g v - g t).im ≤ Real.pi := by
    have hm : ContinuousWithinAt (fun v => (g v - g t).im) (Icc a b) t :=
      Complex.continuous_im.continuousAt.comp_continuousWithinAt
        ((hg t ht).sub continuousWithinAt_const)
    have hnb := hm.preimage_mem_nhdsWithin (t := Ioo (-Real.pi) Real.pi)
      (Ioo_mem_nhds (by simp [Real.pi_pos]) (by simp [Real.pi_pos]))
    filter_upwards [hnb] with v hv
    exact ⟨hv.1, hv.2.le⟩
  have hnear : ∀ᶠ v in 𝓝[Icc a b] t, f v ∈ U ∧ G (f v) = g v := by
    filter_upwards [hm, self_mem_nhdsWithin, hf.continuous.continuousWithinAt.preimage_mem_nhdsWithin hu]
      with v hv hv' hfu
    refine ⟨hfu, ?_⟩
    unfold G
    rw [← he v hv', ← he t ht, ← Complex.exp_sub, Complex.log_exp hv.1 hv.2, sub_add_cancel]
  refine ⟨C * L, _, hnear, ?_⟩
  intro x hx y hy
  rw [← hx.2, ← hy.2]
  have hl : LipschitzOnWith L f {v | f v ∈ U ∧ G (f v) = g v} := hf.lipschitzOnWith
  exact (hU.comp hl (fun _ h => h.1)) hx hy

/-- The angular integral on a lifted edge equals the change in the
imaginary part of any continuous logarithm of the translated path. -/
theorem ang_eq_log (hf : LipschitzWith L f) (hab : a ≤ b)
    {g : ℝ → ℂ} (hg : ContinuousOn g (Icc a b))
    (he : ∀ t ∈ Icc a b, Complex.exp (g t) = f t - p) :
    ang f a b p = (g b).im - (g a).im := by
  obtain ⟨C, hC⟩ := lip_of_log hf hg he
  rw [← uIcc_of_le hab] at hC
  have hG := hC.absolutelyContinuousOnInterval
  have hI := Complex.imCLM.lipschitzWith.comp_absolutelyContinuousOnInterval hG
  refine Eq.trans ?_ hI.integral_deriv_eq_sub
  apply intervalIntegral.integral_congr_ae
  filter_upwards [hG.boundedVariationOn.ae_differentiableAt_of_mem_uIcc,
    (ac_of_locallyLipschitz hf.locallyLipschitz a b).boundedVariationOn.ae_differentiableAt_of_mem_uIcc,
    volume.ae_ne b] with t dG dF htb ht
  have dg := (dG (uIoc_subset_uIcc ht)).hasDerivAt
  have df := (dF (uIoc_subset_uIcc ht)).hasDerivAt
  rw [uIoc_of_le hab] at ht
  have heq : (fun x => Complex.exp (g x)) =ᶠ[𝓝 t] (fun x => f x - p) := by
    filter_upwards [Icc_mem_nhds ht.1 (lt_of_le_of_ne ht.2 htb)] with v hv
    exact he v hv
  have hv := ((df.sub_const p).congr_of_eventuallyEq heq).unique dg.cexp
  rw [(Complex.imCLM.hasFDerivAt.comp_hasDerivAt t dg).deriv, hv, ← he t (Ioc_subset_Icc_self ht),
    mul_div_cancel_left₀ _ (Complex.exp_ne_zero _)]
  rfl


theorem hasLog_of_convex {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    {K : Set X} (hc : Convex ℝ K) {x : X} (hx : x ∈ K)
    {g : X → ℂ} (hg : Continuous g) (hn : ∀ y ∈ K, g y ≠ 0) : HasLog K g := by
  let H (z : unitInterval × X) := g ((1 - (z.1 : ℝ)) • x + (z.1 : ℝ) • z.2)
  have hH : Continuous H := hg.comp (by fun_prop)
  have hne (t : unitInterval) (y : X) (hy : y ∈ K) : H (t,y) ≠ 0 :=
    hn _ (hc hx hy (sub_nonneg.mpr t.property.2) t.property.1 (sub_add_cancel _ _))
  have hzero : HasLog K (fun y => H (0,y)) := by
    simpa [H] using (HasLog.const (K := K) (hn x hx))
  simpa [H] using (HasLog.homotopy (H := H) hH.continuousOn hne hzero)

/-- Splitting an edge preserves the angular increment away from the image. -/
theorem ang_add (hf : LipschitzWith L f) (hac : a ≤ c) (hcb : c ≤ b)
    (hne : ∀ t ∈ Icc a b, f t ≠ p) :
    ang f a c p + ang f c b p = ang f a b p := by
  have hab := hac.trans hcb
  obtain ⟨g, hg, he⟩ := hasLog_of_convex (convex_Icc a b) (left_mem_Icc.mpr hab)
    (hf.continuous.sub continuous_const) (fun t ht => sub_ne_zero.mpr (hne t ht))
  rw [ang_eq_log hf hab hg he,
    ang_eq_log hf hac (hg.mono (Icc_subset_Icc_right hcb))
      (fun t ht => he t (Icc_subset_Icc_right hcb ht)),
    ang_eq_log hf hcb (hg.mono (Icc_subset_Icc_left hac))
      (fun t ht => he t (Icc_subset_Icc_left hac ht))]
  ring

end L292
