import L292.Edge
import MovingSofa.ForMathlib.Analysis.Complex.DiskIntegral

/-! # Integrating the angle swept by an edge

The disk integrals in MovingSofa give a signed identity and a uniform
absolute bound. The latter applies even to a disk away from the edge.
-/

open Set MeasureTheory Metric
open scoped NNReal ComplexConjugate

namespace L292

variable {R : ℝ}

private theorem inv_norm_disk (z q : ℂ) (hR : 0 < R) :
    IntegrableOn (fun y => ‖z - y‖⁻¹) (ball q R) ∧
    (∫ y in ball q R, ‖z - y‖⁻¹) ≤ 3 * Real.pi * R := by
  let g : ℂ → ℝ := (ball (0:ℂ) R).indicator (fun y => ‖y‖⁻¹)
  let G (y : ℂ) := g (z - y)
  have hg : Integrable G :=
    (integrable_comp_sub_left g z).mpr
      ((Complex.integrableOn_inv_norm_ball R).integrable_indicator measurableSet_ball)
  have hc : IntegrableOn (fun _ : ℂ => R⁻¹) (ball q R) := integrableOn_const
  have hb (y : ℂ) : ‖z - y‖⁻¹ ≤ G y + R⁻¹ := by
    unfold G g
    by_cases hy : z - y ∈ ball (0:ℂ) R
    · rw [indicator_of_mem hy]
      exact le_add_of_nonneg_right (by positivity)
    · rw [indicator_of_notMem hy, zero_add]
      rw [mem_ball, dist_zero_right, not_lt] at hy
      exact inv_anti₀ hR hy
  have hi : IntegrableOn (fun y => ‖z - y‖⁻¹) (ball q R) := by
    apply (hg.integrableOn.add hc).mono' ((measurable_const.sub measurable_id).norm.inv.aestronglyMeasurable)
    filter_upwards with y
    change ‖‖z - y‖⁻¹‖ ≤ G y + R⁻¹
    simpa only [Real.norm_of_nonneg (by positivity : 0 ≤ ‖z - y‖⁻¹)] using hb y
  refine ⟨hi, (integral_mono hi (hg.integrableOn.add hc) hb).trans ?_⟩
  change (∫ y in ball q R, G y + R⁻¹) ≤ _
  rw [integral_add hg.integrableOn hc, setIntegral_const, smul_eq_mul]
  have hG : (∫ y, G y) = 2 * Real.pi * R := by
    dsimp only [G, g]
    rw [integral_sub_left_eq_self _ volume z, integral_indicator measurableSet_ball]
    exact Complex.setIntegral_inv_norm_ball R hR
  have hnon : 0 ≤ᵐ[volume] G :=
    Filter.Eventually.of_forall (fun _ => indicator_apply_nonneg (fun _ => by positivity))
  have hv : volume.real (ball q R) = R ^ 2 * Real.pi := by
    simp [Measure.real, Complex.volume_ball, hR.le]
  apply (add_le_add_left (setIntegral_le_integral hg hnon) _).trans
  rw [hG, hv]
  field_simp
  linarith

private theorem inv_disk (z : ℂ) (hz : ‖z‖ < R) :
    IntegrableOn (fun y => (z - y)⁻¹) (ball (0:ℂ) R) := by
  apply (inv_norm_disk z 0 ((norm_nonneg _).trans_lt hz)).1.mono'
    ((measurable_const.sub measurable_id).inv.aestronglyMeasurable)
  filter_upwards with y
  simp

private theorem angle_integral (z v : ℂ) (hz : ‖z‖ < R) :
    (∫ y in ball (0:ℂ) R, (v / (z - y)).im) = Real.pi * det z v := by
  simp only [div_eq_mul_inv]
  have hi : IntegrableOn (fun y => v * (z - y)⁻¹) (ball (0:ℂ) R) :=
    (inv_disk z hz).const_mul v
  refine (Complex.imCLM.integral_comp_comm hi).trans ?_
  rw [integral_const_mul, Complex.setIntegral_inv_sub_ball R z hz]
  simp only [Complex.imCLM_apply, Complex.mul_re, Complex.mul_im, Complex.ofReal_im,
    Complex.ofReal_re, Complex.conj_re, Complex.conj_im, det]
  ring

set_option maxHeartbeats 300000 in
private theorem angle_integrable (z v q : ℂ) (hR : 0 < R) :
    IntegrableOn (fun y => (v / (z - y)).im) (ball q R) ∧
    (∫ y in ball q R, ‖(v / (z - y)).im‖) ≤ ‖v‖ * (3 * Real.pi * R) := by
  obtain ⟨hv, hb⟩ := inv_norm_disk z q hR
  have hm : Measurable (fun y => (v / (z - y)).im) := by fun_prop
  have he (y) : ‖(v / (z - y)).im‖ ≤ ‖v‖ * ‖z - y‖⁻¹ := by
    rw [Real.norm_eq_abs]
    exact (Complex.abs_im_le_norm _).trans (by rw [norm_div, div_eq_mul_inv])
  have hh : IntegrableOn (fun y => ‖v‖ * ‖z - y‖⁻¹) (ball q R) := hv.const_mul ‖v‖
  have hi : IntegrableOn (fun y => (v / (z - y)).im) (ball q R) :=
    hh.mono' hm.aestronglyMeasurable (Filter.Eventually.of_forall he)
  refine ⟨hi, (integral_mono hi.norm hh he).trans ?_⟩
  rw [integral_const_mul]
  exact mul_le_mul_of_nonneg_left hb (norm_nonneg _)

variable {f : ℝ → ℂ} {a b : ℝ} {L : ℝ≥0}

private theorem angular_fubini (hf : LipschitzWith L f) (a b : ℝ) (q : ℂ) (hR : 0 < R) :
    Integrable (fun t : ℝ × ℂ => (deriv f t.1 / (f t.1 - t.2)).im)
      ((volume.restrict (Ioc a b)).prod (volume.restrict (ball q R))) := by
  have hm : Measurable (fun t : ℝ × ℂ => (deriv f t.1 / (f t.1 - t.2)).im) :=
    Complex.measurable_im.comp (((measurable_deriv f).comp measurable_fst).div
      ((hf.continuous.measurable.comp measurable_fst).sub measurable_snd))
  have h := hm.aestronglyMeasurable
    (μ := (volume.restrict (Ioc a b)).prod (volume.restrict (ball q R)))
  refine (integrable_prod_iff h).mpr ⟨Filter.Eventually.of_forall
    (fun x => (angle_integrable (f x) (deriv f x) q hR).1), ?_⟩
  refine (integrable_const ((L : ℝ) * (3 * Real.pi * R))).mono'
    h.norm.integral_prod_right' ?_
  filter_upwards with x
  rw [Real.norm_of_nonneg (integral_nonneg (fun _ => norm_nonneg _))]
  exact (angle_integrable (f x) (deriv f x) q hR).2.trans
    (mul_le_mul_of_nonneg_right (norm_deriv_le_of_lipschitz hf) (by positivity))

/-- The angular increment is integrable over any disk. -/
theorem ang_integrable (hf : LipschitzWith L f) (hab : a ≤ b) (q : ℂ) (hR : 0 < R) :
    IntegrableOn (ang f a b) (ball q R) := by
  have h := (angular_fubini hf a b q hR).integral_prod_right
  exact h.congr (Filter.Eventually.of_forall fun _ =>
    (intervalIntegral.integral_of_le hab).symm)

/-- A uniform L¹ estimate for the angular increment over a target disk. -/
theorem ang_bound (hf : LipschitzWith L f) (hab : a ≤ b) (q : ℂ) (hR : 0 < R) :
    (∫ p in ball q R, |ang f a b p|) ≤ 3 * Real.pi * R * L * (b - a) := by
  let F (t : ℝ) (p : ℂ) := (deriv f t / (f t - p)).im
  have hi := angular_fubini hf a b q hR
  have hswap := integral_integral_swap (f := fun t p => ‖F t p‖) hi.norm
  refine (integral_mono (ang_integrable hf hab q hR).abs
    hi.norm.integral_prod_right (fun p => ?_)).trans ?_
  · rw [ang, intervalIntegral.integral_of_le hab, ← Real.norm_eq_abs]
    exact norm_integral_le_integral_norm (fun t => F t p)
  rw [← hswap]
  refine (integral_mono hi.integral_norm_prod_left
    (integrable_const ((L : ℝ) * (3 * Real.pi * R))) (fun t => ?_)).trans ?_
  · exact (angle_integrable (f t) (deriv f t) q hR).2.trans
      (mul_le_mul_of_nonneg_right (norm_deriv_le_of_lipschitz hf) (by positivity))
  rw [setIntegral_const, Real.volume_real_Ioc, max_eq_left (sub_nonneg.mpr hab), smul_eq_mul]
  exact le_of_eq (by ring)

/-- Integrate the angular increment over a disk containing the edge. -/
theorem ang_integral (hf : LipschitzWith L f) (hab : a ≤ b) (hR : 0 < R)
    (hs : ∀ t ∈ Icc a b, ‖f t‖ < R) :
    (∫ p in ball (0:ℂ) R, ang f a b p) = Real.pi * edgeArea f a b := by
  have hi := angular_fubini hf a b 0 hR
  have hswap := integral_integral_swap
    (f := fun t p => (deriv f t / (f t - p)).im) hi
  simp only [ang, edgeArea, intervalIntegral.integral_of_le hab]
  rw [← hswap, ← integral_const_mul]
  apply integral_congr_ae
  filter_upwards [ae_restrict_mem measurableSet_Ioc] with t ht
  exact angle_integral (f t) (deriv f t) (hs t (Ioc_subset_Icc_self ht))

end L292
