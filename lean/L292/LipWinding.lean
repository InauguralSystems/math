import L292.LipArea
import L292.Winding

/-!
# Angular increment along a locally Lipschitz fixed-length chord

We integrate the angular velocity, then remove the resulting rotation from
the chord. The product is absolutely continuous with zero derivative almost
everywhere, so the rotation recovers the entire path.
-/

namespace L292

open ComplexConjugate Set MeasureTheory

variable {u : ℝ → ℂ} {s : ℝ}

/-- The velocity of a path on a circle is its angular speed times the
quarter-turn of its position vector. -/
private theorem angular_velocity_at (hs : 0 < s)
    (hn : ∀ t, ‖u t‖ = s) {t : ℝ} (hu : DifferentiableAt ℝ u t) :
    deriv u t = u t * (↑(det (u t) (deriv u t) / s ^ 2) * Complex.I) := by
  have hperp : inner ℝ (u t) (deriv u t) = 0 := by
    have h := hu.hasDerivAt.norm_sq
    simp_rw [hn] at h
    exact (mul_eq_zero.mp (h.unique (hasDerivAt_const _ _))).resolve_left two_ne_zero
  have hd : deriv u t * conj (u t) = ↑(det (u t) (deriv u t)) * Complex.I := by
    apply Complex.ext
    · simpa [Complex.inner] using hperp
    · simp [det]
      ring
  have hlen : u t * conj (u t) = ↑(s ^ 2) := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, hn]
  have hne : u t ≠ 0 := norm_pos_iff.mp ((hn t).symm ▸ hs)
  have hne' : conj (u t) ≠ 0 := by simpa using hne
  rw [Complex.ofReal_div, div_mul_eq_mul_div, ← hd, ← hlen]
  field_simp

private theorem polar_of_angular_velocity_ac
    (hu : AbsolutelyContinuousOnInterval u 0 1) (hs : 0 < s)
    (hn : ∀ t, ‖u t‖ = s) {θ : ℝ → ℝ} (h0 : θ 0 = (u 0).arg)
    (hac : AbsolutelyContinuousOnInterval θ 0 1)
    (hθ : ∀ᵐ t, t ∈ uIcc (0 : ℝ) 1 → HasDerivAt θ (det (u t) (deriv u t) / s ^ 2) t)
    {t : ℝ} (ht : t ∈ uIcc (0 : ℝ) 1) : u t = ↑s * Complex.exp (↑(θ t) * Complex.I) := by
  let w (x : ℝ) := u x * Complex.exp (-(↑(θ x) * Complex.I))
  have hw : AbsolutelyContinuousOnInterval w 0 1 := by
    have h : ContDiff ℝ 1 (fun x : ℝ => Complex.exp (-(↑x * Complex.I))) :=
      (Complex.ofRealCLM.contDiff.mul contDiff_const).neg.cexp
    have hcomp := ac_comp_of_locallyLipschitz h.locallyLipschitz hac
    exact hu.smul hcomp
  have dw : ∀ᵐ x, x ∈ uIcc (0 : ℝ) 1 → HasDerivAt w 0 x := by
    filter_upwards [hu.boundedVariationOn.ae_differentiableAt_of_mem_uIcc, hθ] with x hx hdx hmem
    have ha := ((hdx hmem).ofReal_comp.mul_const Complex.I).neg.cexp
    convert (hx hmem).hasDerivAt.mul ha using 1
    simp only [Pi.neg_apply]
    conv_rhs => lhs; lhs; rw [angular_velocity_at hs hn (hx hmem)]
    ring
  obtain ⟨_, hconst⟩ := hw.const_of_ae_hasDerivAt_zero dw
  have heq := (hconst t ht).trans (hconst 0 (by simp)).symm
  have hw0 : w 0 = ↑s := by
    dsimp [w]
    rw [h0, Complex.exp_neg, ← div_eq_mul_inv, div_eq_iff (Complex.exp_ne_zero _), ← hn 0]
    exact (Complex.norm_mul_exp_arg_mul_I _).symm
  have hwt : w t = ↑s := heq.trans hw0
  dsimp [w] at hwt
  rwa [Complex.exp_neg, ← div_eq_mul_inv, div_eq_iff (Complex.exp_ne_zero _)] at hwt

private theorem plane_norm_lip (z : ℂ) : ‖(!₂[z.re, z.im] : MovingSofa.Point)‖ = ‖z‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [MovingSofa.Point.norm_sq_eq, Complex.sq_norm, Complex.normSq_apply, sq, sq]
  rfl

/-- Positive radial rescaling preserves the angle lift. For a constant chord
length `s`, integrating its determinant gives `s²` times the angular increment. -/
theorem winding_scaled_lip {c : ℝ → ℝ} (hu : LocallyLipschitz u) (_hc : Continuous c)
    (hp : ∀ t, 0 < c t) (hs : 0 < s) (hn : ∀ t, ‖u t‖ = s) :
    (∫ t in (0 : ℝ)..1, det (u t) (deriv u t)) =
      s ^ 2 * (2 * Real.pi) * MovingSofa.curveWinding (show (0 : ℝ) ≤ 1 from zero_le_one)
        (fun t => !₂[(c t • u t).re, (c t • u t).im]) 0 := by
  let θ (t : ℝ) := (u 0).arg + (∫ x in (0 : ℝ)..t, det (u x) (deriv u x)) / s ^ 2
  have h0 : θ 0 = (u 0).arg := by simp [θ]
  have hau := ac_of_locallyLipschitz hu 0 1
  have hd := intervalIntegrable_det_deriv hu.continuous hau
  have hac : AbsolutelyContinuousOnInterval θ 0 1 := by
    have h : ContDiff ℝ 1 (fun x : ℝ => (u 0).arg + x / s ^ 2) :=
      contDiff_const.add (contDiff_id.div_const _)
    have hcomp := ac_comp_of_locallyLipschitz h.locallyLipschitz
      (hd.absolutelyContinuousOnInterval_intervalIntegral (c := 0) (by simp))
    exact hcomp
  have hθ : ∀ᵐ t, t ∈ uIcc (0 : ℝ) 1 → HasDerivAt θ (det (u t) (deriv u t) / s ^ 2) t := by
    filter_upwards [hd.ae_hasDerivAt_integral] with t ht hmem
    exact ((ht hmem 0 (by simp)).div_const _).const_add _
  have hl : MovingSofa.IsCurveAngleLift
      (fun t : Set.Icc (0 : ℝ) 1 => !₂[(c t • u t).re, (c t • u t).im]) 0
      (fun t => θ t) := by
    have hcont : ContinuousOn θ (Icc 0 1) := by
      simpa only [uIcc_of_le zero_le_one] using hac.continuousOn
    refine ⟨continuousOn_iff_continuous_domRestrict.mp hcont, fun t => ?_⟩
    rw [sub_zero, plane_norm_lip, norm_smul, Real.norm_eq_abs, abs_of_pos (hp t), hn]
    change Real.cos (θ t) = (c t • u t).re / (c t * s) ∧
      Real.sin (θ t) = (c t • u t).im / (c t * s)
    have hmem : (t : ℝ) ∈ uIcc (0 : ℝ) 1 := by
      rw [uIcc_of_le zero_le_one]
      exact t.property
    rw [polar_of_angular_velocity_ac hau hs hn h0 hac hθ hmem]
    simp only [Complex.smul_re, Complex.smul_im, smul_eq_mul, Complex.re_ofReal_mul,
      Complex.im_ofReal_mul, Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im]
    constructor <;> field_simp [(hp t).ne']
  rw [hl.curveWinding_eq]
  change _ = s ^ 2 * (2 * Real.pi) * ((θ 1 - θ 0) / (2 * Real.pi))
  rw [h0]
  dsimp [θ]
  rw [add_sub_cancel_left]
  field_simp [Real.pi_ne_zero]

end L292
