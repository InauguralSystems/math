import L292

/-! # Regression test for a critical length

On the ellipse with semiaxes 1 and 2, the chord joining the ends of the
minor axis has length 2. Its two endpoint velocities are perpendicular
to the chord. We check that this rules out the regular-length hypothesis
and that the full theorem applies at exactly this length.
-/

open Real Set
noncomputable section
namespace L292.CriticalEllipse

def oval (t : ℝ) : ℂ := ↑(cos (2 * π * t)) + ↑(2 * sin (2 * π * t)) * Complex.I

theorem oval_smooth : ContDiff ℝ 2 oval := by
  have h : ContDiff ℝ 2 (fun t : ℝ => 2 * π * t) := contDiff_const.mul contDiff_id
  exact (Complex.ofRealCLM.contDiff.comp h.cos).add
    ((Complex.ofRealCLM.contDiff.comp (contDiff_const.mul h.sin)).mul contDiff_const)

theorem oval_velocity (t : ℝ) :
    HasDerivAt oval (↑(-sin (2 * π * t) * (2 * π)) + ↑(2 * (cos (2 * π * t) * (2 * π))) * Complex.I) t := by
  have h : HasDerivAt (fun t : ℝ => 2 * π * t) (2 * π) t := by
    simpa using (hasDerivAt_id' t).const_mul (2 * π)
  exact h.cos.ofReal_comp.add ((h.sin.const_mul 2).ofReal_comp.mul_const Complex.I)

theorem oval_regular (t : ℝ) : deriv oval t ≠ 0 := by
  rw [(oval_velocity t).deriv]
  intro he
  have h1 := congrArg Complex.re he
  have h2 := congrArg Complex.im he
  simp only [Complex.add_re, Complex.add_im, Complex.mul_I_re, Complex.mul_I_im,
    Complex.ofReal_re, Complex.ofReal_im] at h1 h2
  simp [Real.pi_ne_zero] at h1 h2
  have h := Real.sin_sq_add_cos_sq (2 * π * t)
  rw [h1, h2] at h
  norm_num at h

theorem oval_per : Function.Periodic oval 1 := by
  intro x
  simp [oval, mul_add]

theorem oval_simple : InjOn oval (Ico 0 1) := by
  intro a ha b hb he
  have h1 := congrArg Complex.re he
  have h2 := congrArg Complex.im he
  simp only [oval, Complex.add_re, Complex.add_im, Complex.mul_I_re, Complex.mul_I_im,
    Complex.ofReal_re, Complex.ofReal_im] at h1 h2
  simp at h1 h2
  have hh : Real.cos (2 * π * a - 2 * π * b) = 1 := by
    rw [Real.cos_sub, h1, h2]
    nlinarith [Real.sin_sq_add_cos_sq (2 * π * b)]
  obtain ⟨n, hn⟩ := (Real.cos_eq_one_iff _).mp hh
  have eq : (n : ℝ) = a - b := by
    apply mul_right_cancel₀ (show 2 * π ≠ 0 by positivity)
    linarith
  have hnl : (-1 : ℤ) < n := by
    exact_mod_cast (show (-1 : ℝ) < (n : ℝ) by linarith [ha.1, hb.2])
  have hnu : n < 1 := by
    exact_mod_cast (show (n : ℝ) < 1 by linarith [hb.1, ha.2])
  rw [show n = 0 by omega, Int.cast_zero] at eq
  linarith

theorem oval_diam : 2 < Metric.diam (range oval) := by
  have h := Metric.dist_le_diam_of_mem
    (oval_per.isBounded_of_continuous one_ne_zero oval_smooth.continuous)
    (mem_range_self (1 / 4 : ℝ)) (mem_range_self (-1 / 4 : ℝ))
  refine lt_of_lt_of_le ?_ h
  rw [dist_eq_norm]
  have h1 : 2 * π * (1 / 4) = π / 2 := by ring
  have h2 : 2 * π * (-1 / 4) = -(π / 2) := by ring
  simp only [oval, h1, h2, Real.cos_neg, Real.sin_neg, Real.cos_pi_div_two, Real.sin_pi_div_two]
  have hh : ((↑(0 : ℝ) + ↑(2 * (1 : ℝ)) * Complex.I : ℂ) -
      (↑(0 : ℝ) + ↑(2 * (-1 : ℝ)) * Complex.I : ℂ)) = (↑(4 : ℝ) : ℂ) * Complex.I := by
    push_cast
    ring
  rw [hh, norm_mul, Complex.norm_I, Complex.norm_of_nonneg (by norm_num)]
  norm_num

/-- The squared length has zero derivative in every direction. -/
private theorem chord_is_critical (g : ℝ → ℂ) (p : ℝ × ℝ)
    (hga : DifferentiableAt ℝ g p.1) (hgb : DifferentiableAt ℝ g p.2)
    (hn : rho g p = 2) (ha : inner ℝ (g p.2 - g p.1) (deriv g p.1) = 0)
    (hb : inner ℝ (g p.2 - g p.1) (deriv g p.2) = 0) : ¬ RegularLength g 2 := by
  intro hr
  have hr' := hr p hn
  have hd : DifferentiableAt ℝ (rho g) p :=
    Classical.byContradiction fun h => hr' (fderiv_zero_of_not_differentiableAt h)
  apply hr'
  apply ContinuousLinearMap.ext
  intro v
  change fderiv ℝ (rho g) p v = 0
  let c (t : ℝ) := p + t • v
  have hc : HasDerivAt c v 0 := by
    simpa [c] using (((hasDerivAt_id' (0 : ℝ)).smul_const v).const_add p)
  have hc0 : c 0 = p := by simp [c]
  have h := (hd.hasFDerivAt.comp_hasDerivAt_of_eq (0 : ℝ) hc hc0.symm).pow 2
  have hca : HasDerivAt (fun t => (c t).1) v.1 0 :=
    (ContinuousLinearMap.fst ℝ ℝ ℝ).hasFDerivAt.comp_hasDerivAt 0 hc
  have hcb : HasDerivAt (fun t => (c t).2) v.2 0 :=
    (ContinuousLinearMap.snd ℝ ℝ ℝ).hasFDerivAt.comp_hasDerivAt 0 hc
  have hx := hga.hasDerivAt.scomp_of_eq 0 hca (congrArg Prod.fst hc0).symm
  have hy := hgb.hasDerivAt.scomp_of_eq 0 hcb (congrArg Prod.snd hc0).symm
  have hu := (hy.sub hx).norm_sq
  have he := h.unique hu
  simp only [Function.comp_apply, Pi.sub_apply, hc0, hn, inner_sub_right, real_inner_smul_right, ha, hb] at he
  norm_num at he
  exact he

theorem oval_critical : ¬ RegularLength oval 2 := by
  let p : ℝ × ℝ := (0, 1 / 2)
  have hp0 : oval p.1 = 1 := by simp [p, oval]
  have hp1 : oval p.2 = -1 := by
    simp only [p, oval, show 2 * π * (1 / 2) = π by ring, Real.cos_pi, Real.sin_pi]
    norm_num
  have hn : rho oval p = 2 := by
    rw [rho, hp1, hp0, show (-1 - 1 : ℂ) = -(↑(2 : ℝ) : ℂ) by norm_num, norm_neg,
      Complex.norm_of_nonneg (by norm_num)]
  apply chord_is_critical oval p (oval_velocity _).differentiableAt (oval_velocity _).differentiableAt hn
  · rw [hp0, hp1, (oval_velocity _).deriv]
    simp [p, Complex.inner]
  · rw [hp0, hp1, (oval_velocity _).deriv]
    simp only [p, show 2 * π * (1 / 2) = π by ring, Real.sin_pi, Real.cos_pi]
    simp [Complex.inner]

theorem critical_case : ¬ RegularLength oval 2 ∧ Rectangle oval 2 :=
  ⟨oval_critical, smooth_prescribed_side oval oval_smooth oval_regular oval_per oval_simple 2
    (by norm_num) oval_diam⟩

end L292.CriticalEllipse

/-- info: 'L292.CriticalEllipse.critical_case' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.CriticalEllipse.critical_case
