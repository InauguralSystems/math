import L292.LipArea

/-!
# The chord action for locally Lipschitz lifts

The original curve is smooth. The parameter lifts of a loop in the chord
level need only be locally Lipschitz. We compose the area primitive with
these lifts and apply the fundamental theorem for absolutely continuous paths.
-/

noncomputable section

namespace L292

open Set MeasureTheory

private def primitive (γ : ℝ → ℂ) (u : ℝ) : ℝ :=
  ∫ x in (0 : ℝ)..u, det (γ x) (deriv γ x)

private theorem primitive_deriv {γ : ℝ → ℂ} (hγ : ContDiff ℝ 1 γ) (t : ℝ) :
    HasDerivAt (primitive γ) (det (γ t) (deriv γ t)) t := by
  have hc := continuous_det hγ.continuous hγ.continuous_deriv_one
  exact intervalIntegral.integral_hasDerivAt_right (hc.intervalIntegrable _ _)
    hc.aestronglyMeasurable.stronglyMeasurableAtFilter hc.continuousAt

private theorem primitive_contDiff {γ : ℝ → ℂ} (hγ : ContDiff ℝ 1 γ) :
    ContDiff ℝ 1 (primitive γ) := by
  refine contDiff_one_iff_deriv.mpr ⟨fun t => (primitive_deriv hγ t).differentiableAt, ?_⟩
  rw [show deriv (primitive γ) = fun t => det (γ t) (deriv γ t) from
    funext fun t => (primitive_deriv hγ t).deriv]
  exact continuous_det hγ.continuous hγ.continuous_deriv_one

private theorem primitive_comp {γ : ℝ → ℂ} (hγ : ContDiff ℝ 1 γ)
    {a : ℝ → ℝ} {t : ℝ} (ha : DifferentiableAt ℝ a t) :
    HasDerivAt (primitive γ ∘ a) (det ((γ ∘ a) t) (deriv (γ ∘ a) t)) t := by
  rw [((hγ.differentiable_one (a t)).hasDerivAt.scomp t ha.hasDerivAt).deriv]
  convert (primitive_deriv hγ (a t)).comp t ha.hasDerivAt using 1
  simp only [Function.comp_apply, det, Complex.smul_re, Complex.smul_im, smul_eq_mul]
  ring

private theorem primitive_shift {γ : ℝ → ℂ} (hγ : ContDiff ℝ 1 γ)
    {p : ℝ} (hp : Function.Periodic γ p) (t : ℝ) :
    primitive γ (t + p) = primitive γ t + primitive γ p := by
  have hd : Function.Periodic (deriv γ) p := by
    intro x
    rw [← deriv_comp_add_const, show (fun y => γ (y + p)) = γ from funext hp]
  have h : Function.Periodic (fun x => det (γ x) (deriv γ x)) p :=
    fun x => by dsimp; rw [hp x, hd x]
  have hc := continuous_det hγ.continuous hγ.continuous_deriv_one
  simpa only [primitive, zero_add] using
    h.intervalIntegral_add_eq_add 0 t (fun x y => hc.intervalIntegrable x y)

/-- The integral in (2) vanishes for arbitrary locally Lipschitz lifts
of the endpoints with equal period increments. -/
theorem chord_action_lip {γ : ℝ → ℂ} (hγ : ContDiff ℝ 1 γ) (hp : Function.Periodic γ 1)
    {a b : ℝ → ℝ} (ha : LocallyLipschitz a) (hb : LocallyLipschitz b) {n : ℤ}
    (ha1 : a 1 = a 0 + n) (hb1 : b 1 = b 0 + n) :
    (∫ t in (0 : ℝ)..1, det ((γ (a t) + γ (b t)) / 2)
      (deriv (fun t => γ (b t) - γ (a t)) t)) = 0 := by
  have hV := hγ.locallyLipschitz.comp ha
  have hR := hγ.locallyLipschitz.comp hb
  have hP := (primitive_contDiff hγ).locallyLipschitz
  have hdet : ContDiff ℝ 1 (fun z : ℂ × ℂ => det z.1 z.2) := by
    unfold det
    exact ((Complex.reCLM.contDiff.comp contDiff_fst).mul
      (Complex.imCLM.contDiff.comp contDiff_snd)).sub
      ((Complex.imCLM.contDiff.comp contDiff_fst).mul
        (Complex.reCLM.contDiff.comp contDiff_snd))
  have hhalf : ContDiff ℝ 1 (fun x : ℝ => x / 2) := contDiff_id.div_const _
  have hD := hdet.locallyLipschitz.comp (hV.prodMk hR)
  have hL := hhalf.locallyLipschitz.comp (((hP.comp hb).sub (hP.comp ha)).add hD)
  let L (x : ℝ) := (primitive γ (b x) - primitive γ (a x) + det (γ (a x)) (γ (b x))) / 2
  have hac : AbsolutelyContinuousOnInterval L 0 1 := ac_of_locallyLipschitz hL 0 1
  have hp' : Function.Periodic γ (n : ℝ) := by simpa using hp.int_mul n
  calc
    _ = ∫ t in (0 : ℝ)..1, deriv L t := by
      apply intervalIntegral.integral_congr_ae
      filter_upwards [(ac_of_locallyLipschitz ha 0 1).ae_differentiableAt,
        (ac_of_locallyLipschitz hb 0 1).ae_differentiableAt] with t hta htb ht
      have da := hta (uIoc_subset_uIcc ht)
      have db := htb (uIoc_subset_uIcc ht)
      exact (hasDerivAt_chord_primitive ((hγ.differentiable_one (a t)).comp t da)
        ((hγ.differentiable_one (b t)).comp t db)
        (primitive_comp hγ da) (primitive_comp hγ db)).deriv.symm
    _ = 0 := by
      rw [hac.integral_deriv_eq_sub]
      simp only [L, ha1, hb1, hp' _, primitive_shift hγ hp']
      ring

/-- The part of the chord-action argument used by the torus proof.
The endpoint parameters need only return with the same integer increment. -/
def ZeroChordAction (γ : ℝ → ℂ) : Prop :=
  ∀ {a b : ℝ → ℝ}, LocallyLipschitz a → LocallyLipschitz b →
    ∀ {n : ℤ}, a 1 = a 0 + n → b 1 = b 0 + n →
      (∫ t in (0 : ℝ)..1, det ((γ (a t) + γ (b t)) / 2)
        (deriv (fun t => γ (b t) - γ (a t)) t)) = 0

end L292
