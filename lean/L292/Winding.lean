import L292.Action
import MovingSofa.Curve.Jordan.Winding
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Tactic.FieldSimp

/-! # Angular increment of a fixed-length chord, L292 §2 -/

namespace L292

open ComplexConjugate

variable {u : ℝ → ℂ} {s : ℝ}

/-- The velocity of a path on a circle is its angular speed times the
quarter-turn of its position vector. -/
private theorem angular_velocity (hu : ContDiff ℝ 1 u) (hs : 0 < s)
    (hn : ∀ t, ‖u t‖ = s) (t : ℝ) :
    deriv u t = u t * (↑(det (u t) (deriv u t) / s ^ 2) * Complex.I) := by
  have hperp : inner ℝ (u t) (deriv u t) = 0 := by
    have h := (hu.differentiable_one t).hasDerivAt.norm_sq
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

/-- Integrating angular velocity recovers the direction, even where it reverses. -/
private theorem polar_of_angular_velocity (hu : ContDiff ℝ 1 u) (hs : 0 < s)
    (hn : ∀ t, ‖u t‖ = s) {θ : ℝ → ℝ} (h0 : θ 0 = (u 0).arg)
    (hθ : ∀ t, HasDerivAt θ (det (u t) (deriv u t) / s ^ 2) t)
    (t : ℝ) : u t = ↑s * Complex.exp (↑(θ t) * Complex.I) := by
  let w (x : ℝ) := u x * Complex.exp (-(↑(θ x) * Complex.I))
  have dw (x : ℝ) : HasDerivAt w 0 x := by
    have ha := ((hθ x).ofReal_comp.mul_const Complex.I).neg.cexp
    convert (hu.differentiable_one x).hasDerivAt.mul ha using 1
    simp only [Pi.neg_apply]
    conv_rhs => lhs; lhs; rw [angular_velocity hu hs hn x]
    ring
  have heq := is_const_of_deriv_eq_zero (fun x => (dw x).differentiableAt)
    (fun x => (dw x).deriv) t 0
  have hw0 : w 0 = ↑s := by
    dsimp [w]
    rw [h0, Complex.exp_neg, ← div_eq_mul_inv, div_eq_iff (Complex.exp_ne_zero _), ← hn 0]
    exact (Complex.norm_mul_exp_arg_mul_I _).symm
  have ht : w t = ↑s := heq.trans hw0
  dsimp [w] at ht
  rwa [Complex.exp_neg, ← div_eq_mul_inv, div_eq_iff (Complex.exp_ne_zero _)] at ht

private theorem plane_norm (z : ℂ) : ‖(!₂[z.re, z.im] : MovingSofa.Point)‖ = ‖z‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [MovingSofa.Point.norm_sq_eq, Complex.sq_norm, Complex.normSq_apply, sq, sq]
  rfl

/-- Positive radial rescaling preserves the angle lift. For a constant chord
length `s`, integrating its determinant gives `s²` times the angular increment. -/
theorem winding_scaled {c : ℝ → ℝ} (hu : ContDiff ℝ 1 u) (_hc : Continuous c)
    (hp : ∀ t, 0 < c t) (hs : 0 < s) (hn : ∀ t, ‖u t‖ = s) :
    (∫ t in (0 : ℝ)..1, det (u t) (deriv u t)) =
      s ^ 2 * (2 * Real.pi) * MovingSofa.curveWinding (show (0 : ℝ) ≤ 1 from zero_le_one)
        (fun t => !₂[(c t • u t).re, (c t • u t).im]) 0 := by
  let θ (t : ℝ) := (u 0).arg + (∫ x in (0 : ℝ)..t, det (u x) (deriv u x)) / s ^ 2
  have h0 : θ 0 = (u 0).arg := by simp [θ]
  have hθ (t : ℝ) : HasDerivAt θ (det (u t) (deriv u t) / s ^ 2) t := by
    have hd := continuous_det hu.continuous hu.continuous_deriv_one
    apply HasDerivAt.const_add
    apply HasDerivAt.div_const
    exact intervalIntegral.integral_hasDerivAt_right (hd.intervalIntegrable _ _)
      hd.aestronglyMeasurable.stronglyMeasurableAtFilter hd.continuousAt
  have hl : MovingSofa.IsCurveAngleLift
      (fun t : Set.Icc (0 : ℝ) 1 => !₂[(c t • u t).re, (c t • u t).im]) 0
      (fun t => θ t) := by
    have hcont : Continuous θ := continuous_iff_continuousAt.mpr fun t => (hθ t).continuousAt
    refine ⟨hcont.comp continuous_subtypeVal, fun t => ?_⟩
    rw [sub_zero, plane_norm, norm_smul, Real.norm_eq_abs, abs_of_pos (hp t), hn]
    change Real.cos (θ t) = (c t • u t).re / (c t * s) ∧
      Real.sin (θ t) = (c t • u t).im / (c t * s)
    rw [polar_of_angular_velocity hu hs hn h0 hθ t]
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
