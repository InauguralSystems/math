import Mathlib.Analysis.ODE.ExistUnique
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.Deriv
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Normed.Operator.Banach
import Mathlib.Analysis.Normed.Module.FiniteDimension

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

/-- A nonzero covector and a coordinate nonzero along its kernel form a chart. -/
private theorem prod_equiv (L P : ℝ × ℝ →L[ℝ] ℝ) (v : ℝ × ℝ)
    (hL : L ≠ 0) (hv : L v = 0) (hP : P v ≠ 0) :
    ∃ e : (ℝ × ℝ) ≃L[ℝ] (ℝ × ℝ), (e : (ℝ × ℝ) →L[ℝ] (ℝ × ℝ)) = L.prod P := by
  obtain ⟨u, hu⟩ : ∃ u, L u ≠ 0 := by
    by_contra! h
    exact hL (ContinuousLinearMap.ext h)
  have hsurj : Function.Surjective (L.prod P).toLinearMap := by
    rintro ⟨a, b⟩
    let x := (a / L u) • u
    have hx : L x = a := by simp [x, hu]
    refine ⟨x + ((b - P x) / P v) • v, ?_⟩
    change (L.prod P) _ = _
    simp [ContinuousLinearMap.prod_apply, hx, hv, hP]
  have hinj := LinearMap.injective_iff_surjective.mpr hsurj
  exact ⟨ContinuousLinearEquiv.ofBijective (L.prod P) (LinearMap.ker_eq_bot.mpr hinj)
    (LinearMap.range_eq_top.mpr hsurj), rfl⟩

/-- A regular parametrized arc of a regular plane level covers the whole level
locally. Pair the defining function with a coordinate that moves along the arc.
The two-dimensional inverse function theorem gives local injectivity of this
pair, and its one-dimensional counterpart gives coverage in the moving coordinate. -/
theorem local_arc {f : ℝ × ℝ → ℝ} (hf : ContDiff ℝ 1 f)
    {w : ℝ → ℝ × ℝ} (hw : ContDiff ℝ 1 w) (hreg : fderiv ℝ f (w 0) ≠ 0)
    (hwreg : deriv w 0 ≠ 0) (hconst : ∀ t, f (w t) = f (w 0)) :
    ∀ᶠ p in 𝓝 (w 0), f p = f (w 0) → ∃ t ∈ Ioo (-1/3 : ℝ) (1/3), w t = p := by
  obtain ⟨P, hP⟩ : ∃ P : ℝ × ℝ →L[ℝ] ℝ, P (deriv w 0) ≠ 0 := by
    by_cases h : (deriv w 0).1 = 0
    · exact ⟨ContinuousLinearMap.snd ℝ ℝ ℝ, fun he => hwreg (Prod.ext h he)⟩
    · exact ⟨ContinuousLinearMap.fst ℝ ℝ ℝ, h⟩
  have hf' := (hf.contDiffAt (x := w 0)).hasStrictFDerivAt_fderiv one_ne_zero
  have hw' := (hw.contDiffAt (x := 0)).hasStrictDerivAt_deriv one_ne_zero
  have htangent : fderiv ℝ f (w 0) (deriv w 0) = 0 := by
    have hd := (hf'.comp_hasStrictDerivAt 0 hw').hasDerivAt
    rw [show f ∘ w = fun _ => f (w 0) from funext hconst] at hd
    exact hd.unique (hasDerivAt_const _ _)
  obtain ⟨e, he⟩ := prod_equiv _ P _ hreg htangent hP
  let F (p : ℝ × ℝ) := (f p, P p)
  have hF : HasStrictFDerivAt F (e : (ℝ × ℝ) →L[ℝ] (ℝ × ℝ)) (w 0) := by
    rw [he]
    exact hf'.prodMk P.hasStrictFDerivAt
  let φ := hF.toOpenPartialHomeomorph F
  have hU : φ.source ∈ 𝓝 (w 0) :=
    φ.open_source.mem_nhds hF.mem_toOpenPartialHomeomorph_source
  have hI : Ioo (-1/3 : ℝ) (1/3) ∩ w ⁻¹' φ.source ∈ 𝓝 (0 : ℝ) :=
    inter_mem (Ioo_mem_nhds (by norm_num) (by norm_num))
      (hw.continuous.continuousAt.preimage_mem_nhds hU)
  have hV := image_mem_map (m := P ∘ w) hI
  rw [(P.hasStrictFDerivAt.comp_hasStrictDerivAt 0 hw').map_nhds_eq hP] at hV
  filter_upwards [hU, (P.continuous.continuousAt (x := w 0)).preimage_mem_nhds hV]
    with p hp hp'
  intro heq
  obtain ⟨t, ⟨ht, hwt⟩, ht'⟩ := hp'
  exact ⟨t, ht, φ.injOn hwt hp (Prod.ext ((hconst t).trans heq.symm) ht')⟩

end L292
