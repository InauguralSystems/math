import L292.Action

/-! # Periodic approximation by interval averages

Convolution with the normalized indicator of [-r,0] produces C¹ curves.
The common Lipschitz constant controls the chord actions after reparametrization.
-/

noncomputable section

open Set MeasureTheory
open scoped NNReal

namespace L292

private def average (r : ℝ) (γ : ℝ → ℂ) (x : ℝ) : ℂ :=
  r⁻¹ • ∫ t in (0 : ℝ)..r, γ (x + t)

private theorem average_contDiff {γ : ℝ → ℂ} (hc : Continuous γ) (r : ℝ) :
    ContDiff ℝ 1 (average r γ) := by
  let G (u : ℝ) := ∫ t in (0 : ℝ)..u, γ t
  have hd (x : ℝ) : HasDerivAt G (γ x) x :=
    intervalIntegral.integral_hasDerivAt_right (hc.intervalIntegrable _ _)
      hc.aestronglyMeasurable.stronglyMeasurableAtFilter hc.continuousAt
  have hG : ContDiff ℝ 1 G := by
    refine contDiff_one_iff_deriv.mpr ⟨fun x => (hd x).differentiableAt, ?_⟩
    rwa [show deriv G = γ from funext fun x => (hd x).deriv]
  have he : average r γ = fun x => r⁻¹ • (G (x + r) - G x) := by
    funext x
    unfold average G
    rw [intervalIntegral.integral_comp_add_left, add_zero,
      intervalIntegral.integral_interval_sub_left (hc.intervalIntegrable _ _)
        (hc.intervalIntegrable _ _)]
  rw [he]
  exact ContDiff.const_smul _ ((hG.comp (contDiff_id.add contDiff_const)).sub hG)

private theorem average_sub_le {γ η : ℝ → ℂ} (hc : Continuous γ) (hd : Continuous η)
    {r C x y : ℝ} (hr : 0 < r)
    (h : ∀ t ∈ Ioc 0 r, ‖γ (x + t) - η (y + t)‖ ≤ C) :
    ‖average r γ x - average r η y‖ ≤ C := by
  have hg : Continuous (fun t => γ (x + t)) := hc.comp (continuous_const.add continuous_id)
  have hh : Continuous (fun t => η (y + t)) := hd.comp (continuous_const.add continuous_id)
  unfold average
  rw [← smul_sub, ← intervalIntegral.integral_sub (hg.intervalIntegrable _ _)
    (hh.intervalIntegrable _ _), norm_smul, Real.norm_of_nonneg (inv_nonneg.mpr hr.le)]
  have hb := intervalIntegral.norm_integral_le_of_norm_le_const
    (a := 0) (b := r) (f := fun t => γ (x + t) - η (y + t)) (C := C)
    (by rwa [uIoc_of_le hr.le])
  rw [sub_zero, abs_of_pos hr] at hb
  exact (mul_le_mul_of_nonneg_left hb (inv_nonneg.mpr hr.le)).trans_eq
    (by rw [mul_comm C, inv_mul_cancel_left₀ hr.ne'])

/-- Periodic C¹ approximants with the same Lipschitz bound and uniform error. -/
theorem periodic_approx {γ : ℝ → ℂ} {K : ℝ≥0}
    (hγ : LipschitzWith K γ) (hp : Function.Periodic γ 1) (ε : ℝ) (hε : 0 < ε) :
    ∃ g : ℝ → ℂ, ContDiff ℝ 1 g ∧ Function.Periodic g 1 ∧ LipschitzWith K g ∧
      ∀ x, ‖g x - γ x‖ ≤ ε := by
  obtain ⟨d, hd, h⟩ := Metric.uniformContinuous_iff.mp hγ.uniformContinuous ε hε
  obtain ⟨r, hr, hrd⟩ := exists_between hd
  refine ⟨average r γ, average_contDiff hγ.continuous _, ?_, ?_, ?_⟩
  · intro x
    simp only [average, add_right_comm x 1, hp _]
  · apply LipschitzWith.of_dist_le_mul
    intro x y
    rw [dist_eq_norm]
    apply average_sub_le hγ.continuous hγ.continuous hr
    intro t _
    rw [← dist_eq_norm]
    simpa only [dist_add_right] using hγ.dist_le_mul (x + t) (y + t)
  · intro x
    have hc : average r (fun _ => γ x) x = γ x := by
      rw [average, intervalIntegral.integral_const, sub_zero, inv_smul_smul₀ hr.ne']
    refine (congrArg (fun v => ‖average r γ x - v‖) hc.symm).trans_le ?_
    apply average_sub_le hγ.continuous continuous_const hr
    intro t ht
    rw [← dist_eq_norm]
    exact (h (by rw [Real.dist_eq, add_sub_cancel_left, abs_of_pos ht.1]
                 exact ht.2.trans_lt hrd)).le

end L292
