import L292.LipArea
import L292.Record

/-! # The area of a locally Lipschitz rigid chord record -/

namespace L292

open Set MeasureTheory

private theorem radius_locallyLipschitz {V R : ℝ → ℂ}
    (hV : LocallyLipschitz V) (hR : LocallyLipschitz R)
    {H : ℝ} (hp : ∀ t, 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t)) :
    LocallyLipschitz (fun t => Real.sqrt (H + inner ℝ ((V t + R t) / 2) (R t - V t))) := by
  let q (z : ℂ × ℂ) := Real.sqrt (H + inner ℝ ((z.1 + z.2) / 2) (z.2 - z.1))
  let p (t : ℝ) := (V t, R t)
  have hl : LocallyLipschitz p := hV.prodMk hR
  change LocallyLipschitz (q ∘ p)
  intro t
  have hq : ContDiffAt ℝ 1 q (p t) :=
    (contDiffAt_const.add (((contDiffAt_fst.add contDiffAt_snd).div_const 2).inner ℝ
      (contDiffAt_snd.sub contDiffAt_fst))).sqrt (hp t).ne'
  obtain ⟨_, U, hU, hu⟩ := hq.exists_lipschitzOnWith
  obtain ⟨_, W, hW, hw⟩ := hl t
  refine ⟨_, W ∩ p ⁻¹' U, Filter.inter_mem hW (hl.continuous.continuousAt.preimage_mem_nhds hU),
    hu.comp (hw.mono inter_subset_left) ?_⟩
  exact fun _ hz => hz.2

theorem record_locallyLipschitz {V R : ℝ → ℂ} (hV : LocallyLipschitz V) (hR : LocallyLipschitz R)
    {H : ℝ} (hp : ∀ t, 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t)) :
    LocallyLipschitz (fun t => record H (V t) (R t)) := by
  have h : ContDiff ℝ 1 (fun z : ℝ × ℂ => z.1 • z.2) := contDiff_fst.smul contDiff_snd
  have hc := radius_locallyLipschitz hV hR hp
  have hcomp := h.locallyLipschitz.comp (hc.prodMk (hR.sub hV))
  exact hcomp

private theorem det_const_length_at {u : ℝ → ℂ} {s t : ℝ} (hu : DifferentiableAt ℝ u t)
    (hs : ∀ x, ‖u x‖ = s) (m : ℂ) :
    inner ℝ m (u t) * det (u t) (deriv u t) = s^2 * det m (deriv u t) := by
  have hd := hu.hasDerivAt.norm_sq
  simp only [hs] at hd
  have h : inner ℝ (u t) (deriv u t) = 0 :=
    (mul_eq_zero.mp (hd.unique (hasDerivAt_const t (s^2)))).resolve_left two_ne_zero
  have he : inner ℝ m (u t) * det (u t) (deriv u t) =
      inner ℝ (u t) (u t) * det m (deriv u t) - inner ℝ (u t) (deriv u t) * det m (u t) := by
    simp only [det, Complex.inner, Complex.mul_re, Complex.conj_re, Complex.conj_im]
    ring
  rw [he, real_inner_self_eq_norm_sq, h, zero_mul, sub_zero, hs]

/-- Equation (2) removes the term in the record area involving the midpoint. -/
theorem record_area_lip {V R : ℝ → ℂ} (hV : LocallyLipschitz V) (hR : LocallyLipschitz R)
    {H s : ℝ} (hp : ∀ t, 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t))
    (hs : ∀ t, ‖R t - V t‖ = s)
    (ha : (∫ t in (0 : ℝ)..1, det ((V t + R t) / 2) (deriv (fun t => R t - V t) t)) = 0) :
    (∫ t in (0 : ℝ)..1, det (record H (V t) (R t))
      (deriv (fun t => record H (V t) (R t)) t)) =
      H * ∫ t in (0 : ℝ)..1, det (R t - V t) (deriv (fun t => R t - V t) t) := by
  let u (t : ℝ) := R t - V t
  let m (t : ℝ) := (V t + R t) / 2
  have hu : LocallyLipschitz u := hR.sub hV
  have hm : Continuous m := (hV.continuous.add hR.continuous).div_const 2
  have hc := ac_of_locallyLipschitz (radius_locallyLipschitz hV hR hp) 0 1
  have hau := ac_of_locallyLipschitz hu 0 1
  have hi := (intervalIntegrable_det_deriv hu.continuous hau).const_mul H
  have hj := (intervalIntegrable_det_deriv hm hau).const_mul (s^2)
  calc
    _ = ∫ t in (0 : ℝ)..1,
        H * det (u t) (deriv u t) + s^2 * det (m t) (deriv u t) := by
      apply intervalIntegral.integral_congr_ae
      filter_upwards [hc.ae_differentiableAt,
        hau.boundedVariationOn.ae_differentiableAt_of_mem_uIcc] with t hct hut ht
      have du := hut (uIoc_subset_uIcc ht)
      exact (det_smul_deriv (hct (uIoc_subset_uIcc ht)) du).trans (by
        rw [Real.sq_sqrt (hp t).le, add_mul, det_const_length_at du hs (m t)])
    _ = _ := by
      rw [intervalIntegral.integral_add hi hj, intervalIntegral.integral_const_mul,
        intervalIntegral.integral_const_mul]
      unfold m u
      rw [ha, mul_zero, add_zero]

end L292
