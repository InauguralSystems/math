import L292.LipAction

/-!
# Passing the chord action through a uniform Lipschitz approximation

For closed paths integration by parts interchanges the two arguments of
∫ det(f, g'). We can therefore put each approximation error on the
undifferentiated factor and bound the other factor by its Lipschitz constant.
-/

noncomputable section

namespace L292

open Set MeasureTheory
open scoped NNReal ComplexConjugate

private def pairing (f g : ℝ → ℂ) : ℝ :=
  ∫ t in (0 : ℝ)..1, det (f t) (deriv g t)

private theorem pairing_coords {f g : ℝ → ℂ}
    (hf : Continuous f) (hg : AbsolutelyContinuousOnInterval g 0 1) :
    pairing f g =
      (∫ t in (0 : ℝ)..1, (f t).re * deriv (Complex.imCLM ∘ g) t) -
      (∫ t in (0 : ℝ)..1, (f t).im * deriv (Complex.reCLM ∘ g) t) := by
  have hi := Complex.imCLM.lipschitzWith.comp_absolutelyContinuousOnInterval hg
  have hr := Complex.reCLM.lipschitzWith.comp_absolutelyContinuousOnInterval hg
  have fr : Continuous (fun t => (f t).re) := hf.re
  have fi : Continuous (fun t => (f t).im) := hf.im
  rw [← intervalIntegral.integral_sub
    (hi.intervalIntegrable_deriv.continuousOn_mul fr.continuousOn)
    (hr.intervalIntegrable_deriv.continuousOn_mul fi.continuousOn)]
  apply intervalIntegral.integral_congr_ae
  filter_upwards [hg.boundedVariationOn.ae_differentiableAt_of_mem_uIcc] with t ht hmem
  have hd := (ht (uIoc_subset_uIcc hmem)).hasDerivAt
  rw [(Complex.imCLM.hasFDerivAt.comp_hasDerivAt t hd).deriv,
      (Complex.reCLM.hasFDerivAt.comp_hasDerivAt t hd).deriv]
  rfl

private theorem closed_parts {f g : ℝ → ℂ}
    (hf : AbsolutelyContinuousOnInterval f 0 1) (hg : AbsolutelyContinuousOnInterval g 0 1)
    (hf1 : f 1 = f 0) (hg1 : g 1 = g 0) (L M : ℂ →L[ℝ] ℝ) :
    (∫ t in (0 : ℝ)..1, L (f t) * deriv (M ∘ g) t) =
      -(∫ t in (0 : ℝ)..1, M (g t) * deriv (L ∘ f) t) := by
  have hl := L.lipschitzWith.comp_absolutelyContinuousOnInterval hf
  have hm := M.lipschitzWith.comp_absolutelyContinuousOnInterval hg
  simpa only [Function.comp_apply, hf1, hg1, sub_self, zero_sub, mul_comm]
    using hl.integral_mul_deriv_eq_deriv_mul hm

private theorem pairing_swap {f g : ℝ → ℂ} (hf : LocallyLipschitz f) (hg : LocallyLipschitz g)
    (hf1 : f 1 = f 0) (hg1 : g 1 = g 0) : pairing f g = pairing g f := by
  have af := ac_of_locallyLipschitz hf 0 1
  have ag := ac_of_locallyLipschitz hg 0 1
  rw [pairing_coords hf.continuous ag, pairing_coords hg.continuous af]
  have x := closed_parts af ag hf1 hg1 Complex.reCLM Complex.imCLM
  have y := closed_parts af ag hf1 hg1 Complex.imCLM Complex.reCLM
  simp only [Complex.reCLM_apply, Complex.imCLM_apply] at x y
  rw [x, y]
  ring

private theorem pairing_bound {f g u : ℝ → ℂ} {M : ℝ≥0}
    (hf : Continuous f) (hg : Continuous g)
    (hu : LipschitzOnWith M u (uIcc 0 1))
    {δ : ℝ} (hδ : 0 ≤ δ) (he : ∀ t, ‖f t - g t‖ ≤ δ) :
    |pairing f u - pairing g u| ≤ δ * M := by
  have hac := hu.absolutelyContinuousOnInterval
  unfold pairing
  rw [← intervalIntegral.integral_sub
    (intervalIntegrable_det_deriv hf hac) (intervalIntegrable_det_deriv hg hac)]
  rw [← Real.norm_eq_abs]
  have hne : ∀ᵐ t : ℝ, t ≠ 1 := by simp [ae_iff]
  apply (intervalIntegral.norm_integral_le_of_norm_le_const_ae (C := δ * M) ?_).trans
  · simp
  filter_upwards [hne] with t ht hmem
  rw [uIoc_of_le zero_le_one] at hmem
  have hder : ‖deriv u t‖ ≤ M := by
    rw [uIcc_of_le zero_le_one] at hu
    exact norm_deriv_le_of_lipschitzOn (Icc_mem_nhds hmem.1 (lt_of_le_of_ne hmem.2 ht)) hu
  have hdet : det (f t) (deriv u t) - det (g t) (deriv u t) =
      (conj (f t - g t) * deriv u t).im := by
    simp only [det, Complex.mul_im, Complex.conj_re, Complex.conj_im,
      Complex.sub_re, Complex.sub_im]
    ring
  rw [Real.norm_eq_abs, hdet]
  refine (Complex.abs_im_le_norm _).trans ?_
  rw [norm_mul, Complex.norm_conj]
  exact mul_le_mul (he t) hder (norm_nonneg _) hδ

/-- Uniform Lipschitz approximation of the periodic traversal suffices
for the smooth chord-action identity. The approximate chords need not
have fixed length and the approximating curves need not be simple. -/
theorem chord_action_of_approx {γ : ℝ → ℂ} {K : ℝ≥0} (hγ : LipschitzWith K γ)
    (hp : Function.Periodic γ 1)
    (happrox : ∀ ε : ℝ, 0 < ε → ∃ g : ℝ → ℂ, ContDiff ℝ 1 g ∧ Function.Periodic g 1 ∧
      LipschitzWith K g ∧ ∀ x, ‖g x - γ x‖ ≤ ε)
    {a b : ℝ → ℝ} (ha : LocallyLipschitz a) (hb : LocallyLipschitz b) {n : ℤ}
    (ha1 : a 1 = a 0 + n) (hb1 : b 1 = b 0 + n) :
    (∫ t in (0 : ℝ)..1, det ((γ (a t) + γ (b t)) / 2)
      (deriv (fun t => γ (b t) - γ (a t)) t)) = 0 := by
  let m (f : ℝ → ℂ) (t : ℝ) := (f (a t) + f (b t)) / 2
  let u (f : ℝ → ℂ) (t : ℝ) := f (b t) - f (a t)
  have hp' : Function.Periodic γ (n : ℝ) := by simpa using hp.int_mul n
  have hm : LocallyLipschitz (m γ) := by
    have hhalf : ContDiff ℝ 1 (fun x : ℂ => x / 2) := contDiff_id.div_const _
    exact hhalf.locallyLipschitz.comp ((hγ.locallyLipschitz.comp ha).add
      (hγ.locallyLipschitz.comp hb))
  have hu : LocallyLipschitz (u γ) :=
    (hγ.locallyLipschitz.comp hb).sub (hγ.locallyLipschitz.comp ha)
  have hm1 : m γ 1 = m γ 0 := by simp only [m, ha1, hb1, hp' _]
  have hu1 : u γ 1 = u γ 0 := by simp only [u, ha1, hb1, hp' _]
  obtain ⟨A, hA⟩ := ha.locallyLipschitzOn.exists_lipschitzOnWith_of_compact
    (isCompact_uIcc (a := 0) (b := 1))
  obtain ⟨B, hB⟩ := hb.locallyLipschitzOn.exists_lipschitzOnWith_of_compact
    (isCompact_uIcc (a := 0) (b := 1))
  obtain ⟨C, hC⟩ := hm.locallyLipschitzOn.exists_lipschitzOnWith_of_compact
    (isCompact_uIcc (a := 0) (b := 1))
  let M := K * B + K * A
  change pairing (m γ) (u γ) = 0
  apply abs_nonpos_iff.mp
  apply le_of_forall_pos_le_add
  intro r hr
  let ε := r / (2 * (C : ℝ) + M + 1)
  have hε : 0 < ε := by unfold ε; positivity
  obtain ⟨g, hgd, hgp, hg, he⟩ := happrox ε hε
  have hgp' : Function.Periodic g (n : ℝ) := by simpa using hgp.int_mul n
  have hug : LocallyLipschitz (u g) :=
    (hg.locallyLipschitz.comp hb).sub (hg.locallyLipschitz.comp ha)
  have hug1 : u g 1 = u g 0 := by simp only [u, ha1, hb1, hgp' _]
  have hugK : LipschitzOnWith M (u g) (uIcc 0 1) :=
    (hg.comp_lipschitzOnWith hB).sub (hg.comp_lipschitzOnWith hA)
  have hmg : Continuous (m g) :=
    ((hg.continuous.comp ha.continuous).add (hg.continuous.comp hb.continuous)).div_const _
  have Eu (t : ℝ) : ‖u γ t - u g t‖ ≤ 2 * ε := by
    rw [norm_sub_rev, show u g t - u γ t =
      (g (b t) - γ (b t)) - (g (a t) - γ (a t)) from by unfold u; abel, two_mul]
    exact (norm_sub_le _ _).trans (add_le_add (he _) (he _))
  have Em (t : ℝ) : ‖m γ t - m g t‖ ≤ ε := by
    rw [norm_sub_rev, show m g t - m γ t =
      ((g (a t) - γ (a t)) + (g (b t) - γ (b t))) / 2 from by unfold m; ring,
      norm_div, Complex.norm_ofNat, div_le_iff₀ (by norm_num : (0 : ℝ) < 2), mul_two]
    exact (norm_add_le _ _).trans (add_le_add (he _) (he _))
  have eg : pairing (m g) (u g) = 0 := chord_action_lip hgd hgp ha hb ha1 hb1
  calc
    _ = |pairing (m γ) (u γ) - pairing (m g) (u g)| := by rw [eg, sub_zero]
    _ ≤ |pairing (m γ) (u γ) - pairing (m γ) (u g)| +
        |pairing (m γ) (u g) - pairing (m g) (u g)| := abs_sub_le _ _ _
    _ ≤ (2 * ε) * C + ε * M := by
      refine add_le_add ?_ (pairing_bound hm.continuous hmg hugK hε.le Em)
      rw [pairing_swap hm hu hm1 hu1, pairing_swap hm hug hm1 hug1]
      exact pairing_bound hu.continuous hug.continuous hC (by positivity) Eu
    _ ≤ 0 + r := by
      have heq : ε * (2 * (C : ℝ) + M + 1) = r := div_mul_cancel₀ _ (by positivity)
      linarith

end L292
