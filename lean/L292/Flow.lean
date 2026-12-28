import Mathlib.Analysis.ODE.ExistUnique
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.FDeriv.Add

/-!
# Integral curves of periodic vector fields

A periodic field and its derivative have global bounds on a unit square.
This lets us solve on every finite time interval by Picard–Lindelöf, then
use uniqueness on overlaps to obtain one curve on all of ℝ.
-/

open Set Filter
open scoped NNReal Topology

namespace L292

private theorem periodic_bound {E : Type*} [NormedAddCommGroup E]
    (f : ℝ × ℝ → E) (hf : Continuous f)
    (hper : ∀ p : ℝ × ℝ, ∀ m n : ℤ, f (p.1 + m, p.2 + n) = f p) :
    ∃ K : ℝ≥0, ∀ p, ‖f p‖₊ ≤ K := by
  have hsq : IsCompact (Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1) := isCompact_Icc.prod isCompact_Icc
  obtain ⟨K, hK⟩ := (hsq.image hf.nnNorm).bddAbove
  refine ⟨K, fun p => hK ?_⟩
  refine ⟨(Int.fract p.1, Int.fract p.2), ⟨⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩,
    ⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩⟩, ?_⟩
  have he := hper (Int.fract p.1, Int.fract p.2) ⌊p.1⌋ ⌊p.2⌋
  simp only [Int.fract_add_floor, Prod.mk.eta] at he
  exact congrArg (fun x => ‖x‖₊) he.symm

/-- The derivative has the same periods, so one Lipschitz constant works globally. -/
theorem periodic_lipschitz (X : ℝ × ℝ → ℝ × ℝ) (hX : ContDiff ℝ 1 X)
    (hper : ∀ p : ℝ × ℝ, ∀ m n : ℤ, X (p.1 + m, p.2 + n) = X p) :
    ∃ K, LipschitzWith K X := by
  obtain ⟨hd, hc⟩ := contDiff_one_iff_fderiv.mp hX
  have hdp : ∀ p : ℝ × ℝ, ∀ m n : ℤ,
      fderiv ℝ X (p.1 + m, p.2 + n) = fderiv ℝ X p := by
    intro p m n
    have he : (fun q => X (q + ((m : ℝ), (n : ℝ)))) = X :=
      funext fun q => hper q m n
    change fderiv ℝ X (p + ((m : ℝ), (n : ℝ))) = _
    rw [← fderiv_comp_add_right, he]
  obtain ⟨K, hK⟩ := periodic_bound (fderiv ℝ X) hc hdp
  exact ⟨K, lipschitzWith_of_nnNorm_fderiv_le hd hK⟩

/-- Solutions agreeing at any one time agree everywhere. -/
theorem flow_unique (X : ℝ × ℝ → ℝ × ℝ) (hX : ContDiff ℝ 1 X)
    (hper : ∀ p : ℝ × ℝ, ∀ m n : ℤ, X (p.1 + m, p.2 + n) = X p)
    {z w : ℝ → ℝ × ℝ} (hz : ∀ t, HasDerivAt z (X (z t)) t)
    (hw : ∀ t, HasDerivAt w (X (w t)) t) {t₀ : ℝ} (heq : z t₀ = w t₀) : z = w := by
  obtain ⟨K, hK⟩ := periodic_lipschitz X hX hper
  exact ODE_solution_unique_univ (v := fun _ => X) (s := fun _ => univ)
    (fun _ => hK.lipschitzOnWith) (fun t => ⟨hz t, mem_univ _⟩)
    (fun t => ⟨hw t, mem_univ _⟩) heq

/-- A global lifted integral curve through any prescribed point. -/
theorem exists_flow (X : ℝ × ℝ → ℝ × ℝ) (hX : ContDiff ℝ 1 X)
    (hper : ∀ p : ℝ × ℝ, ∀ m n : ℤ, X (p.1 + m, p.2 + n) = X p)
    (p : ℝ × ℝ) :
    ∃ z : ℝ → ℝ × ℝ, z 0 = p ∧ ContDiff ℝ 1 z ∧ ∀ t, HasDerivAt z (X (z t)) t := by
  obtain ⟨L, hL⟩ := periodic_bound X hX.continuous hper
  obtain ⟨K, hK⟩ := periodic_lipschitz X hX hper
  let r (t : ℝ) := |t| + 1
  have hr (t : ℝ) : 0 < r t := by unfold r; positivity
  have ht (t : ℝ) : t ∈ Ioo (-r t) (r t) :=
    abs_lt.mp (lt_add_one _)
  -- On [-r,r] a ball of radius Lr suffices, independently of the initial point.
  have finite (t : ℝ) : ∃ z : ℝ → ℝ × ℝ, z 0 = p ∧
      ∀ u ∈ Ioo (-r t) (r t), HasDerivAt z (X (z u)) u := by
    let t₀ : Icc (-r t) (r t) := ⟨0, neg_nonpos.mpr (hr t).le, (hr t).le⟩
    have hpl : IsPicardLindelof (fun _ => X) t₀ p (L * ⟨r t, (hr t).le⟩) 0 L K := by
      refine ⟨fun _ _ => hK.lipschitzOnWith, fun _ _ => continuousOn_const,
        fun _ _ x _ => hL x, ?_⟩
      simp [t₀]
      exact le_rfl
    obtain ⟨z, hz, hz'⟩ := hpl.exists_eq_forall_mem_Icc_hasDerivWithinAt₀
    exact ⟨z, hz, fun u hu => (hz' u (Ioo_subset_Icc_self hu)).hasDerivAt
      (Icc_mem_nhds hu.1 hu.2)⟩
  choose z hz hz' using finite
  let w (t : ℝ) := z t t
  -- The diagonal choice agrees locally with any solution covering the time.
  have hw (t : ℝ) : HasDerivAt w (X (w t)) t := by
    refine (hz' t t (ht t)).congr_of_eventuallyEq ?_
    filter_upwards [Ioo_mem_nhds (ht t).1 (ht t).2] with u hu
    let R := min (r u) (r t)
    have hR : 0 < R := lt_min (hr u) (hr t)
    have hzero : (0 : ℝ) ∈ Ioo (-R) R := ⟨neg_neg_of_pos hR, hR⟩
    have huR : u ∈ Ioo (-R) R :=
      abs_lt.mp (lt_min (abs_lt.mpr (ht u)) (abs_lt.mpr hu))
    have hleft : Ioo (-R) R ⊆ Ioo (-r u) (r u) :=
      Ioo_subset_Ioo (neg_le_neg (min_le_left ..)) (min_le_left ..)
    have hright : Ioo (-R) R ⊆ Ioo (-r t) (r t) :=
      Ioo_subset_Ioo (neg_le_neg (min_le_right ..)) (min_le_right ..)
    exact ODE_solution_unique_of_mem_Ioo (v := fun _ => X) (s := fun _ => univ)
      (fun _ _ => hK.lipschitzOnWith) hzero
      (fun v hv => ⟨hz' u v (hleft hv), mem_univ _⟩)
      (fun v hv => ⟨hz' t v (hright hv), mem_univ _⟩)
      ((hz u).trans (hz t).symm) huR
  refine ⟨w, hz 0, contDiff_one_iff_deriv.mpr ⟨fun t => (hw t).differentiableAt, ?_⟩, hw⟩
  have hc : Continuous w := continuous_iff_continuousAt.mpr fun t => (hw t).continuousAt
  rw [show deriv w = X ∘ w from funext fun t => (hw t).deriv]
  exact hX.continuous.comp hc

end L292
