import L292.Action
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! # L292, §2. Recording an oriented chord in the plane

For a chord of fixed positive length `s` the direction records its angle.
The squared radius is `s² (H + s h)`, where `h` is the midpoint's coordinate
in that direction. This differs from the paper's planar embedding only by a
constant dilation and rescaling of `H`.
-/

noncomputable section

namespace L292

/-- The radial representation of a chord with endpoints `V`, `R`. -/
def record (H : ℝ) (V R : ℂ) : ℂ :=
  Real.sqrt (H + inner ℝ ((V + R) / 2) (R - V)) • (R - V)

/-- At a given positive length the record determines both the chord vector
and the perpendicular bisector. -/
theorem record_collision {V R W S : ℂ} {H s : ℝ} (hs : 0 < s)
    (hVR : ‖R - V‖ = s) (hWS : ‖S - W‖ = s)
    (hp : 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (hq : 0 < H + inner ℝ ((W + S) / 2) (S - W))
    (he : record H V R = record H W S) :
    R - V = S - W ∧ inner ℝ (R - V) (W - V) = 0 := by
  unfold record at he
  have h := congrArg norm he
  simp only [norm_smul, Real.norm_eq_abs, abs_of_nonneg (Real.sqrt_nonneg _), hVR, hWS] at h
  have heq := mul_right_cancel₀ hs.ne' h
  have hu : R - V = S - W := by
    rw [← heq] at he
    exact smul_right_injective ℂ (Real.sqrt_pos.mpr hp).ne' he
  have hh := add_left_cancel ((Real.sqrt_inj hp.le hq.le).mp heq)
  have hw : W - V = (W + S) / 2 - (V + R) / 2 := by
    rw [sub_eq_iff_eq_add.mp hu.symm]
    ring
  rw [← hu] at hh
  exact ⟨hu, by rw [hw, real_inner_comm, inner_sub_left, hh, sub_self]⟩

private theorem radius_contDiff {V R : ℝ → ℂ} (hV : ContDiff ℝ 1 V) (hR : ContDiff ℝ 1 R)
    {H : ℝ} (hp : ∀ t, 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t)) :
    ContDiff ℝ 1 (fun t => Real.sqrt (H + inner ℝ ((V t + R t) / 2) (R t - V t))) :=
  (contDiff_const.add (((hV.add hR).div_const 2).inner ℝ (hR.sub hV))).sqrt
    (fun t => (hp t).ne')

theorem record_contDiff {V R : ℝ → ℂ} (hV : ContDiff ℝ 1 V) (hR : ContDiff ℝ 1 R)
    {H : ℝ} (hp : ∀ t, 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t)) :
    ContDiff ℝ 1 (fun t => record H (V t) (R t)) :=
  (radius_contDiff hV hR hp).smul (hR.sub hV)

/-- The radial component of velocity contributes zero to the area integrand. -/
theorem det_smul_deriv {c : ℝ → ℝ} {u : ℝ → ℂ} {t : ℝ}
    (hc : DifferentiableAt ℝ c t) (hu : DifferentiableAt ℝ u t) :
    det (c t • u t) (deriv (fun x => c x • u x) t) = (c t)^2 * det (u t) (deriv u t) := by
  rw [(hc.hasDerivAt.fun_smul hu.hasDerivAt).deriv]
  simp only [det, Complex.smul_re, Complex.smul_im, smul_eq_mul, Complex.add_re, Complex.add_im]
  ring

private theorem det_projection (m u v : ℂ) (h : inner ℝ u v = 0) :
    inner ℝ m u * det u v = ‖u‖^2 * det m v := by
  have he : inner ℝ m u * det u v =
      inner ℝ u u * det m v - inner ℝ u v * det m u := by
    simp only [det, Complex.inner, Complex.mul_re, Complex.conj_re, Complex.conj_im]
    ring
  rw [he, real_inner_self_eq_norm_sq, h, zero_mul, sub_zero]

private theorem det_const_length {u : ℝ → ℂ} {s : ℝ} (hu : ContDiff ℝ 1 u)
    (hs : ∀ t, ‖u t‖ = s) (m : ℂ) (t : ℝ) :
    inner ℝ m (u t) * det (u t) (deriv u t) = s^2 * det m (deriv u t) := by
  have hd := (hu.differentiable_one t).hasDerivAt.norm_sq
  simp only [hs] at hd
  have h := hd.unique (hasDerivAt_const t (s^2))
  rw [det_projection m _ _ ((mul_eq_zero.mp h).resolve_left two_ne_zero), hs]

/-- For rigid motion with zero chord action the signed area of the record
equals `H` times the signed area of the moving chord vector. -/
theorem record_area {V R : ℝ → ℂ} (hV : ContDiff ℝ 1 V) (hR : ContDiff ℝ 1 R)
    {H s : ℝ} (hp : ∀ t, 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t))
    (hs : ∀ t, ‖R t - V t‖ = s)
    (ha : (∫ t in (0 : ℝ)..1, det ((V t + R t) / 2) (deriv (fun t => R t - V t) t)) = 0) :
    (∫ t in (0 : ℝ)..1, det (record H (V t) (R t))
      (deriv (fun t => record H (V t) (R t)) t)) =
      H * ∫ t in (0 : ℝ)..1, det (R t - V t) (deriv (fun t => R t - V t) t) := by
  let u (t : ℝ) := R t - V t
  let m (t : ℝ) := (V t + R t) / 2
  have hu : ContDiff ℝ 1 u := hR.sub hV
  have hm : Continuous m := (hV.continuous.add hR.continuous).div_const 2
  have hc := radius_contDiff hV hR hp
  have hi : Continuous (fun t => H * det (u t) (deriv u t)) :=
    continuous_const.mul (continuous_det hu.continuous hu.continuous_deriv_one)
  have hj : Continuous (fun t => s^2 * det (m t) (deriv u t)) :=
    continuous_const.mul (continuous_det hm hu.continuous_deriv_one)
  calc
    _ = ∫ t in (0 : ℝ)..1,
        H * det (u t) (deriv u t) + s^2 * det (m t) (deriv u t) := by
      apply intervalIntegral.integral_congr
      intro t _
      exact (det_smul_deriv (hc.differentiable_one t) (hu.differentiable_one t)).trans (by
        rw [Real.sq_sqrt (hp t).le, add_mul, det_const_length hu hs (m t) t])
    _ = _ := by
      rw [intervalIntegral.integral_add (hi.intervalIntegrable 0 1) (hj.intervalIntegrable 0 1),
        intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
      unfold m u
      rw [ha, mul_zero, add_zero]

end L292
