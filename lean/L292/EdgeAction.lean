import L292.Edge
import L292.LipRecord

/-! # The signed area error on a boundary edge

Write u = R − V. In the planar record used throughout this project the
radial coordinate squared is (H + ⟪m,u⟫) ‖u‖². Subtract the endpoint
area actions and a constant multiple of angular change. After adding
an exact differential the remainder has a factor ‖u‖² − s². On edges
close to the level, this is small even when the level has infinite length.
-/

noncomputable section

namespace L292

open Set MeasureTheory
open scoped NNReal ComplexConjugate

/-- Endpoint term whose changes telescope around any closed grid path. -/
def edgePrimitive (s : ℝ) (V R : ℂ) : ℝ :=
  (‖R - V‖ ^ 2 - 2 * s ^ 2) * det V R / 2

private theorem quotient_im (u v : ℂ) : (v / u).im = det u v / ‖u‖ ^ 2 := by
  rw [Complex.div_im, Complex.normSq_eq_norm_sq, ← sub_div]
  simp only [det, mul_comm]

private theorem projection (m u v : ℂ) : inner ℝ m u * det u v =
    ‖u‖ ^ 2 * det m v - inner ℝ u v * det m u := by
  rw [← real_inner_self_eq_norm_sq]
  simp only [det, Complex.inner, Complex.mul_re, Complex.conj_re, Complex.conj_im]
  ring

private theorem mixed (V R v r : ℂ) :
    det ((V + R) / 2) (r - v) =
      (det R r - det V v + (det v R + det V r)) / 2 ∧
    det ((V + R) / 2) (R - V) = det V R := by
  simp only [det, Complex.div_ofNat_re, Complex.div_ofNat_im, Complex.add_re,
    Complex.add_im, Complex.sub_re, Complex.sub_im]
  constructor <;> ring

private theorem algebra (V R v r : ℂ) (s H : ℝ) (h : 0 < ‖R - V‖) :
    (H + inner ℝ ((V + R) / 2) (R - V)) * det (R - V) (r - v) +
      (2 * inner ℝ (R - V) (r - v) * det V R +
        (‖R - V‖ ^ 2 - 2 * s ^ 2) * (det v R + det V r)) / 2 -
      H * s ^ 2 * ((r - v) / (R - V)).im - s ^ 2 / 2 * (det R r - det V v) =
    (‖R - V‖ ^ 2 - s ^ 2) * (H * ((r - v) / (R - V)).im +
      (det R r - det V v) / 2 + (det v R + det V r)) := by
  have hθ : ‖R - V‖ ^ 2 * ((r - v) / (R - V)).im = det (R - V) (r - v) := by
    rw [quotient_im, mul_div_cancel₀ _ (pow_ne_zero 2 h.ne')]
  rw [add_mul, projection, (mixed V R v r).1, (mixed V R v r).2, ← hθ]
  ring

private theorem hasDeriv_det {V R : ℝ → ℂ} {t : ℝ}
    (hv : DifferentiableAt ℝ V t) (hr : DifferentiableAt ℝ R t) :
    HasDerivAt (fun x => det (V x) (R x))
      (det (deriv V t) (R t) + det (V t) (deriv R t)) t := by
  have he (u v : ℂ) : det u v = (conj u * v).im := by
    simp only [det, Complex.mul_im, Complex.conj_re, Complex.conj_im]
    ring
  simp_rw [he, ← Complex.add_im]
  exact Complex.imCLM.hasFDerivAt.comp_hasDerivAt t
    ((Complex.conjCLE.hasFDerivAt.comp_hasDerivAt t hv.hasDerivAt).mul hr.hasDerivAt)

private theorem derivative_identity {V R : ℝ → ℂ} {s H t : ℝ}
    (hv : DifferentiableAt ℝ V t) (hr : DifferentiableAt ℝ R t)
    (hh : 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t)) (hu : 0 < ‖R t - V t‖) :
    det (record H (V t) (R t)) (deriv (fun x => record H (V x) (R x)) t) +
      deriv (fun x => edgePrimitive s (V x) (R x)) t -
      H * s ^ 2 * (deriv (fun x => R x - V x) t / (R t - V t)).im -
      s ^ 2 / 2 * (det (R t) (deriv R t) - det (V t) (deriv V t)) =
    (‖R t - V t‖ ^ 2 - s ^ 2) * (H * ((deriv R t - deriv V t) / (R t - V t)).im +
      (det (R t) (deriv R t) - det (V t) (deriv V t)) / 2 +
      (det (deriv V t) (R t) + det (V t) (deriv R t))) := by
  have du := hr.hasDerivAt.fun_sub hv.hasDerivAt
  have dP := (((du.norm_sq.sub_const (2 * s ^ 2)).fun_mul (hasDeriv_det hv hr)).div_const 2)
  have dc : DifferentiableAt ℝ
      (fun x => Real.sqrt (H + inner ℝ ((V x + R x) / 2) (R x - V x))) t :=
    ((differentiableAt_const H).add (((hv.add hr).div_const 2).inner ℝ (hr.sub hv))).sqrt hh.ne'
  unfold record edgePrimitive
  rw [det_smul_deriv dc du.differentiableAt, dP.deriv, du.deriv, Real.sq_sqrt hh.le]
  exact algebra _ _ _ _ _ _ hu

private theorem det_abs (u v : ℂ) : |det u v| ≤ ‖u‖ * ‖v‖ := by
  have he : det u v = (conj u * v).im := by
    simp only [det, Complex.mul_im, Complex.conj_re, Complex.conj_im]
    ring
  rw [he]
  exact (Complex.abs_im_le_norm _).trans (by rw [norm_mul, Complex.norm_conj])

private theorem residual_bound {V R v r : ℂ} {s M L ε : ℝ} (H : ℝ)
    (hs : 0 < s) (hV : ‖V‖ ≤ M) (hR : ‖R‖ ≤ M) (hv : ‖v‖ ≤ L) (hr : ‖r‖ ≤ L)
    (hε : ε ≤ s / 2) (hρ : |‖R - V‖ - s| ≤ ε) :
    |(‖R - V‖ ^ 2 - s ^ 2) * (H * ((r - v) / (R - V)).im +
      (det R r - det V v) / 2 + (det v R + det V r))| ≤
      (2 * M + s) * (4 * |H| * L / s + 3 * M * L) * ε := by
  have hM := (norm_nonneg _).trans hV
  have hL := (norm_nonneg _).trans hv
  have hlow : s / 2 ≤ ‖R - V‖ := by linarith [(abs_le.mp hρ).1]
  have hhigh : ‖R - V‖ ≤ M + M := (norm_sub_le _ _).trans (add_le_add hR hV)
  have hsquared : |‖R - V‖ ^ 2 - s ^ 2| ≤ (2 * M + s) * ε := by
    rw [sq_sub_sq, abs_mul, abs_of_nonneg (by positivity : 0 ≤ ‖R - V‖ + s)]
    exact mul_le_mul (by linarith) hρ (abs_nonneg _) (by positivity)
  have hθ : |H * ((r - v) / (R - V)).im| ≤ 4 * |H| * L / s := by
    rw [abs_mul]
    calc
      _ ≤ |H| * ‖(r - v) / (R - V)‖ :=
        mul_le_mul_of_nonneg_left (Complex.abs_im_le_norm _) (abs_nonneg _)
      _ ≤ |H| * ((L + L) / (s/2)) := by
        rw [norm_div]
        gcongr
        exact (norm_sub_le r v).trans (add_le_add hr hv)
      _ = _ := by ring
  have hdet {x y : ℂ} (hx : ‖x‖ ≤ M) (hy : ‖y‖ ≤ L) : |det x y| ≤ M * L :=
    (det_abs _ _).trans (mul_le_mul hx hy (norm_nonneg _) hM)
  have hem : |(det R r - det V v) / 2| ≤ M * L := by
    rw [abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 2)]
    linarith [abs_sub (det R r) (det V v), hdet hR hr, hdet hV hv]
  have hj : |det v R + det V r| ≤ M * L + M * L := by
    refine (abs_add_le _ _).trans (add_le_add ?_ (hdet hV hr))
    exact (det_abs _ _).trans (by rw [mul_comm M]; exact mul_le_mul hv hR (norm_nonneg _) hL)
  rw [abs_mul, mul_right_comm (2 * M + s)]
  refine mul_le_mul hsquared ?_ (abs_nonneg _) (mul_nonneg (by positivity)
    ((abs_nonneg _).trans hρ))
  exact (abs_add_le _ _).trans ((add_le_add ((abs_add_le _ _).trans
    (add_le_add hθ hem)) hj).trans (by linarith))

private theorem primitive_ac {V R : ℝ → ℂ} (s a b : ℝ)
    (hv : LocallyLipschitz V) (hr : LocallyLipschitz R) :
    AbsolutelyContinuousOnInterval (fun x => edgePrimitive s (V x) (R x)) a b := by
  let P (z : ℂ × ℂ) := edgePrimitive s z.1 z.2
  have hP : ContDiff ℝ 1 P := by
    have hdet : ContDiff ℝ 1 (fun z : ℂ × ℂ => det z.1 z.2) :=
      ((Complex.reCLM.contDiff.comp contDiff_fst).mul
        (Complex.imCLM.contDiff.comp contDiff_snd)).sub
      ((Complex.imCLM.contDiff.comp contDiff_fst).mul
        (Complex.reCLM.contDiff.comp contDiff_snd))
    have hsub : ContDiff ℝ 1 (fun z : ℂ × ℂ => z.2 - z.1) := contDiff_snd.sub contDiff_fst
    exact (((hsub.norm_sq ℝ).sub contDiff_const).mul hdet).div_const 2
  exact ac_of_locallyLipschitz (hP.locallyLipschitz.comp (hv.prodMk hr)) a b

private theorem angular_integrable {u : ℝ → ℂ} {a b : ℝ}
    (hu : LocallyLipschitz u) (hn : ∀ t ∈ uIcc a b, 0 < ‖u t‖) :
    IntervalIntegrable (fun t => (deriv u t / (u t - 0)).im) volume a b := by
  simp only [sub_zero, quotient_im]
  simp only [div_eq_mul_inv]
  exact (intervalIntegrable_det_deriv hu.continuous (ac_of_locallyLipschitz hu a b)).mul_continuousOn
    (hu.continuous.norm.continuousOn.pow 2 |>.inv₀ fun x hx => pow_ne_zero 2 (hn x hx).ne')

/-- The signed area along the record of a grid edge differs from exact
and cancelling terms by at most a constant times its width times ε,
when the chord length stays within ε of s on that edge. -/
theorem edge_action_bound {V R : ℝ → ℂ} {L : ℝ≥0} {M s H a b ε : ℝ}
    (hv : LipschitzWith L V) (hr : LipschitzWith L R)
    (hV : ∀ t, ‖V t‖ ≤ M) (hR : ∀ t, ‖R t‖ ≤ M)
    (hh : ∀ t, 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t))
    (hs : 0 < s) (hε : ε ≤ s / 2)
    (hρ : ∀ t ∈ uIcc a b, |‖R t - V t‖ - s| ≤ ε) :
    |edgeArea (fun t => record H (V t) (R t)) a b +
      (edgePrimitive s (V b) (R b) - edgePrimitive s (V a) (R a)) -
      H * s ^ 2 * ang (fun t => R t - V t) a b 0 -
      s ^ 2 / 2 * (edgeArea R a b - edgeArea V a b)| ≤
      (2 * M + s) * (4 * |H| * L / s + 3 * M * L) * ε * |b - a| := by
  have hpos (t) (ht : t ∈ uIcc a b) : 0 < ‖R t - V t‖ := by
    linarith [(abs_le.mp (hρ t ht)).1]
  have hcV := ac_of_locallyLipschitz hv.locallyLipschitz a b
  have hcR := ac_of_locallyLipschitz hr.locallyLipschitz a b
  have hrec := record_locallyLipschitz hv.locallyLipschitz hr.locallyLipschitz hh
  have hrec' := intervalIntegrable_det_deriv hrec.continuous (ac_of_locallyLipschitz hrec a b)
  have hP := primitive_ac s a b hv.locallyLipschitz hr.locallyLipschitz
  have hθ := angular_integrable (u := fun t => R t - V t)
    (hr.locallyLipschitz.sub hv.locallyLipschitz) hpos
  have ha := intervalIntegrable_det_deriv hv.continuous hcV
  have hb := intervalIntegrable_det_deriv hr.continuous hcR
  unfold edgeArea ang
  rw [← hP.integral_deriv_eq_sub, ← intervalIntegral.integral_add hrec' hP.intervalIntegrable_deriv,
    ← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_sub
      (hrec'.add hP.intervalIntegrable_deriv) (hθ.const_mul (H * s ^ 2)),
    ← intervalIntegral.integral_sub hb ha, ← intervalIntegral.integral_const_mul,
    ← intervalIntegral.integral_sub ((hrec'.add hP.intervalIntegrable_deriv).sub
      (hθ.const_mul (H * s ^ 2))) ((hb.sub ha).const_mul (s ^ 2 / 2)), ← Real.norm_eq_abs]
  apply intervalIntegral.norm_integral_le_of_norm_le_const_ae
  filter_upwards [hcV.boundedVariationOn.ae_differentiableAt_of_mem_uIcc,
    hcR.boundedVariationOn.ae_differentiableAt_of_mem_uIcc] with t hvt hrt hmem
  have ht := uIoc_subset_uIcc hmem
  rw [Real.norm_eq_abs, sub_zero, derivative_identity (hvt ht) (hrt ht) (hh t) (hpos t ht)]
  exact residual_bound H hs (hV t) (hR t) (norm_deriv_le_of_lipschitz hv)
    (norm_deriv_le_of_lipschitz hr) hε (hρ t ht)

end L292
