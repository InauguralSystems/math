import Mathlib.Analysis.Calculus.ContDiff.Comp
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Equiv
import Mathlib.Analysis.Calculus.MeanValue

/-!
# Oriented motion along a regular level

Rotate the gradient in the parameter plane by a quarter turn. This gives a
tangent vector field that reverses under exchange of the two chord endpoints.
-/

namespace L292

noncomputable def tangent (f : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ × ℝ :=
  (fderiv ℝ f p (0, 1), -fderiv ℝ f p (1, 0))

private theorem eval_pair (L : ℝ × ℝ →L[ℝ] ℝ) (p : ℝ × ℝ) :
    L p = p.1 * L (1, 0) + p.2 * L (0, 1) := by
  calc
    L p = L (p.1 • ((1, 0) : ℝ × ℝ) + p.2 • ((0, 1) : ℝ × ℝ)) := by
      congr 1
      ext <;> simp
    _ = _ := by simp only [map_add, map_smul, smul_eq_mul]

theorem tangent_spec {f : ℝ × ℝ → ℝ} (hf : ContDiff ℝ 2 f)
    (hp : ∀ p : ℝ × ℝ, ∀ m n : ℤ, f (p.1 + m, p.2 + n) = f p)
    (hs : ∀ p, f p.swap = f p) :
    ContDiff ℝ 1 (tangent f) ∧
    (∀ p : ℝ × ℝ, ∀ m n : ℤ, tangent f (p.1 + m, p.2 + n) = tangent f p) ∧
    (∀ p, tangent f p.swap = -(tangent f p).swap) ∧
    (∀ p, fderiv ℝ f p ≠ 0 → tangent f p ≠ 0) ∧
    (∀ z : ℝ → ℝ × ℝ, (∀ t, HasDerivAt z (tangent f (z t)) t) →
      ∀ t, f (z t) = f (z 0)) := by
  have hd := hf.differentiable (by norm_num)
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · have hdf : ContDiff ℝ 1 (fderiv ℝ f) := hf.fderiv_right (by norm_num)
    exact (hdf.clm_apply contDiff_const).prodMk (hdf.clm_apply contDiff_const).neg
  · intro p m n
    have he : (fun q => f (q + ((m : ℝ), (n : ℝ)))) = f := funext fun q => hp q m n
    change tangent f (p + ((m : ℝ), (n : ℝ))) = _
    unfold tangent
    rw [← fderiv_comp_add_right, he]
  · intro p
    let S := ContinuousLinearEquiv.prodComm ℝ ℝ ℝ
    have he : f ∘ S = f := funext hs
    have hdS := (hd (S p)).hasFDerivAt.comp p S.hasFDerivAt
    rw [he] at hdS
    have hswap (v : ℝ × ℝ) : fderiv ℝ f p v = fderiv ℝ f p.swap v.swap :=
      congrArg (fun L : ℝ × ℝ →L[ℝ] ℝ => L v) hdS.fderiv
    unfold tangent
    rw [hswap, hswap (1, 0)]
    simp
  · intro p hne hzero
    have hx : -fderiv ℝ f p (1, 0) = 0 := congrArg Prod.snd hzero
    have hy : fderiv ℝ f p (0, 1) = 0 := congrArg Prod.fst hzero
    apply hne
    apply ContinuousLinearMap.ext
    intro v
    rw [eval_pair _ v, neg_eq_zero.mp hx, hy]
    simp
  · intro z hz t
    have hder (u : ℝ) : HasDerivAt (f ∘ z) 0 u := by
      have hzero : fderiv ℝ f (z u) (tangent f (z u)) = 0 := by
        rw [eval_pair]
        simp [tangent, mul_comm]
      exact hzero ▸ (hd (z u)).hasFDerivAt.comp_hasDerivAt u (hz u)
    exact is_const_of_deriv_eq_zero
      (fun u => (hder u).differentiableAt) (fun u => (hder u).deriv) t 0

end L292
