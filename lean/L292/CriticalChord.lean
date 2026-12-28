import L292.Regular
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Mul

/-! # L292, §3. Critical chords

Work in the two lifted endpoint parameters. As in the regular case, use the
full squared chord length, so the mixed partial carries a factor of two.
-/

namespace L292

open scoped ComplexConjugate

/-- In the plane two nonzero velocities normal to the same nonzero chord
cannot be orthogonal to each other. -/
private theorem normals_inner_ne_zero {w u v : ℂ} (hw : w ≠ 0) (hu : u ≠ 0)
    (hv : v ≠ 0) (hwu : inner ℝ w u = 0) (hwv : inner ℝ w v = 0) :
    inner ℝ u v ≠ 0 := by
  have him {z : ℂ} (hz : z ≠ 0) (h : inner ℝ w z = 0) : (z * conj w).im ≠ 0 := by
    rw [Complex.inner] at h
    exact fun he => mul_ne_zero hz ((map_ne_zero _).mpr hw) (Complex.ext h he)
  have he : inner ℝ u v * inner ℝ w w =
      inner ℝ w u * inner ℝ w v + (u * conj w).im * (v * conj w).im := by
    simp only [Complex.inner, Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im]
    ring
  intro huv
  rw [huv, zero_mul, hwu, zero_mul, zero_add] at he
  exact mul_ne_zero (him hu hwu) (him hv hwv) he.symm

variable {γ : ℝ → ℂ}

theorem rho_sq_contDiff (hc : ContDiff ℝ 2 γ) :
    ContDiff ℝ 2 (fun p => rho γ p ^ 2) := by
  have hu : ContDiff ℝ 2 (fun p : ℝ × ℝ => γ p.2 - γ p.1) :=
    (hc.comp contDiff_snd).sub (hc.comp contDiff_fst)
  exact hu.norm_sq ℝ

private theorem rho_sq_fst (hc : ContDiff ℝ 2 γ) (p : ℝ × ℝ) :
    fderiv ℝ (fun q => rho γ q ^ 2) p (1, 0) =
      -2 * inner ℝ (γ p.2 - γ p.1) (deriv γ p.1) := by
  have hd := (rho_sq_contDiff hc).differentiable (by norm_num) p
  have h := hd.hasFDerivAt.comp_hasDerivAt p.1
    ((hasDerivAt_id p.1).prodMk (hasDerivAt_const p.1 p.2))
  have ha := (hc.differentiable (by norm_num) p.1).hasDerivAt
  exact (h.unique (ha.const_sub (γ p.2)).norm_sq).trans (by rw [inner_neg_right, mul_neg, neg_mul])

private theorem rho_sq_snd (hc : ContDiff ℝ 2 γ) (p : ℝ × ℝ) :
    fderiv ℝ (fun q => rho γ q ^ 2) p (0, 1) =
      2 * inner ℝ (γ p.2 - γ p.1) (deriv γ p.2) := by
  have hd := (rho_sq_contDiff hc).differentiable (by norm_num) p
  have h := hd.hasFDerivAt.comp_hasDerivAt p.2
    ((hasDerivAt_const p.2 p.1).prodMk (hasDerivAt_id p.2))
  have hb := (hc.differentiable (by norm_num) p.2).hasDerivAt
  exact h.unique (hb.sub_const (γ p.1)).norm_sq

/-- Differentiate the first partial while varying only the second endpoint. -/
theorem rho_sq_mixed (hc : ContDiff ℝ 2 γ) (p : ℝ × ℝ) :
    fderiv ℝ (fderiv ℝ (fun q => rho γ q ^ 2)) p (0, 1) (1, 0) =
      -2 * inner ℝ (deriv γ p.1) (deriv γ p.2) := by
  have hd : ContDiff ℝ 1 (fderiv ℝ (fun q => rho γ q ^ 2)) :=
    (rho_sq_contDiff hc).fderiv_right (by norm_num)
  have h := (hd.differentiable_one p).hasFDerivAt.comp_hasDerivAt p.2
    ((hasDerivAt_const p.2 p.1).prodMk (hasDerivAt_id p.2))
  have he := h.clm_apply (hasDerivAt_const p.2 ((1, 0) : ℝ × ℝ))
  simp only [Function.comp_apply, id_eq, map_zero, add_zero, rho_sq_fst hc] at he
  have hb := (hc.differentiable (by norm_num) p.2).hasDerivAt
  have hi := (hb.sub_const (γ p.1)).inner ℝ (hasDerivAt_const p.2 (deriv γ p.1))
  rw [inner_zero_right, zero_add] at hi
  rw [real_inner_comm]
  exact he.unique (hi.const_mul (-2))

/-- The Hessian of squared length has a nonzero mixed entry at every
positive critical chord of a regular C² curve. -/
theorem rho_sq_mixed_ne_zero (hc : ContDiff ℝ 2 γ) (hv : ∀ t, deriv γ t ≠ 0)
    {p : ℝ × ℝ} (hp : 0 < rho γ p)
    (hcrit : fderiv ℝ (fun q => rho γ q ^ 2) p = 0) :
    fderiv ℝ (fderiv ℝ (fun q => rho γ q ^ 2)) p (0, 1) (1, 0) ≠ 0 := by
  have ha := (rho_sq_fst hc p).symm
  have hb := (rho_sq_snd hc p).symm
  simp [hcrit, -Complex.inner] at ha hb
  rw [rho_sq_mixed hc]
  exact mul_ne_zero (neg_ne_zero.mpr two_ne_zero)
    (normals_inner_ne_zero (norm_pos_iff.mp hp) (hv _) (hv _) ha hb)

end L292

/-- info: 'L292.rho_sq_mixed_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.rho_sq_mixed_ne_zero
