import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Complex.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
import Mathlib.Tactic.Ring

/-! # L292, §§1–2. The chord action on a lifted loop -/

noncomputable section

namespace L292

/-- Oriented area of the parallelogram spanned by two plane vectors. -/
def det (x y : ℂ) : ℝ := x.re * y.im - x.im * y.re

private theorem continuous_det {f g : ℝ → ℂ} (hf : Continuous f) (hg : Continuous g) :
    Continuous (fun x => det (f x) (g x)) :=
  ((Complex.continuous_re.comp hf).mul (Complex.continuous_im.comp hg)).sub
    ((Complex.continuous_im.comp hf).mul (Complex.continuous_re.comp hg))

private theorem hasDerivAt_det {V R : ℝ → ℂ} {v r : ℂ} {t : ℝ}
    (hV : HasDerivAt V v t) (hR : HasDerivAt R r t) :
    HasDerivAt (fun x => det (V x) (R x)) (det v (R t) + det (V t) r) t := by
  have hVr := Complex.reCLM.hasFDerivAt.comp_hasDerivAt t hV
  have hVi := Complex.imCLM.hasFDerivAt.comp_hasDerivAt t hV
  have hRr := Complex.reCLM.hasFDerivAt.comp_hasDerivAt t hR
  have hRi := Complex.imCLM.hasFDerivAt.comp_hasDerivAt t hR
  convert (hVr.mul hRi).sub (hVi.mul hRr) using 1
  · rfl
  simp only [det, Function.comp_apply, Complex.reCLM_apply, Complex.imCLM_apply]
  ring

/-- The differential identity (2). A primitive for twice each endpoint's
signed area yields a primitive for the chord action. -/
theorem hasDerivAt_chord_primitive {V R : ℝ → ℂ} {A B : ℝ → ℝ} {t : ℝ}
    (hV : DifferentiableAt ℝ V t) (hR : DifferentiableAt ℝ R t)
    (hA : HasDerivAt A (det (V t) (deriv V t)) t)
    (hB : HasDerivAt B (det (R t) (deriv R t)) t) :
    HasDerivAt (fun x => (B x - A x + det (V x) (R x)) / 2)
      (det ((V t + R t) / 2) (deriv (fun x => R x - V x) t)) t := by
  have hdet := hasDerivAt_det hV.hasDerivAt hR.hasDerivAt
  convert ((hB.sub hA).add hdet).div_const 2 using 1
  rw [deriv_fun_sub hR hV]
  simp only [det, Complex.div_ofNat_re, Complex.div_ofNat_im, Complex.add_re,
    Complex.add_im, Complex.sub_re, Complex.sub_im]
  ring

/-- Twice the signed area accumulated along the real parameter lift. -/
private def areaPrimitive (γ : ℝ → ℂ) (u : ℝ) : ℝ :=
  ∫ x in (0 : ℝ)..u, det (γ x) (deriv γ x)

private theorem areaPrimitive_comp {γ : ℝ → ℂ} (hγ : ContDiff ℝ 1 γ)
    {a : ℝ → ℝ} (ha : ContDiff ℝ 1 a) (t : ℝ) :
    HasDerivAt (areaPrimitive γ ∘ a) (det ((γ ∘ a) t) (deriv (γ ∘ a) t)) t := by
  have hc := continuous_det hγ.continuous hγ.continuous_deriv_one
  have hF : HasDerivAt (areaPrimitive γ) (det (γ (a t)) (deriv γ (a t))) (a t) :=
    intervalIntegral.integral_hasDerivAt_right (hc.intervalIntegrable _ _)
      hc.aestronglyMeasurable.stronglyMeasurableAtFilter hc.continuousAt
  have da := (ha.differentiable_one t).hasDerivAt
  rw [((hγ.differentiable_one (a t)).hasDerivAt.scomp t da).deriv]
  convert hF.comp t da using 1
  simp only [Function.comp_apply, det, Complex.smul_re, Complex.smul_im, smul_eq_mul]
  ring

/-- The change in the primitive over a period is independent of the starting point. -/
private theorem areaPrimitive_shift {γ : ℝ → ℂ} (hγ : ContDiff ℝ 1 γ)
    {p : ℝ} (hp : Function.Periodic γ p) (t : ℝ) :
    areaPrimitive γ (t + p) = areaPrimitive γ t + areaPrimitive γ p := by
  have hd : Function.Periodic (deriv γ) p := by
    intro x
    rw [← deriv_comp_add_const, show (fun y => γ (y + p)) = γ from funext hp]
  have h : Function.Periodic (fun x => det (γ x) (deriv γ x)) p :=
    fun x => by dsimp; rw [hp x, hd x]
  have hc := continuous_det hγ.continuous hγ.continuous_deriv_one
  simpa only [areaPrimitive, zero_add] using
    h.intervalIntegral_add_eq_add 0 t (fun x y => hc.intervalIntegrable x y)

/-- A closed motion of the two endpoints with equal lift increments has zero
chord action. Neither lift needs to be monotone. The chord length may even vary. -/
theorem chord_action {γ : ℝ → ℂ} (hγ : ContDiff ℝ 1 γ) (hp : Function.Periodic γ 1)
    {a b : ℝ → ℝ} (ha : ContDiff ℝ 1 a) (hb : ContDiff ℝ 1 b) {n : ℤ}
    (ha1 : a 1 = a 0 + n) (hb1 : b 1 = b 0 + n) :
    (∫ t in (0 : ℝ)..1, det ((γ (a t) + γ (b t)) / 2)
      (deriv (fun t => γ (b t) - γ (a t)) t)) = 0 := by
  have hV := hγ.comp ha
  have hR := hγ.comp hb
  have hd (t : ℝ) := hasDerivAt_chord_primitive (hV.differentiable_one t)
    (hR.differentiable_one t) (areaPrimitive_comp hγ ha t) (areaPrimitive_comp hγ hb t)
  have hc := continuous_det ((hV.continuous.add hR.continuous).div_const 2)
    (hR.sub hV).continuous_deriv_one
  have hp' : Function.Periodic γ (n : ℝ) := by simpa using hp.int_mul n
  refine (intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hd t)
    (hc.intervalIntegrable 0 1)).trans ?_
  simp only [Function.comp_apply, ha1, hb1, hp' _, areaPrimitive_shift hγ hp']
  ring

end L292
