import L292.PartnerGrid
import Mathlib.Analysis.Calculus.DSlope
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Normed.Group.AddCircle

/-!
# Accumulating partners lie on the normal line almost everywhere

Fix the length s. On a countable family of transverse pieces the first
parameter is a Lipschitz function of the second. At a differentiability
point a, a non-normal limiting chord would put all nearby partners of a
in one such piece, contradicting local finiteness for almost every a.
-/

noncomputable section

open MeasureTheory Set Filter
open scoped NNReal ComplexConjugate

namespace L292

local notation "𝕋" => UnitAddCircle

namespace Partner

variable {γ : ℝ → ℂ} {L : ℝ≥0} {s a y : ℝ}

/-- A transverse piece, using a rational interval about the first
parameter and a natural number for the inverse slope bound. -/
private def piece (γ : ℝ → ℂ) (s : ℝ) (p q : ℚ) (k : ℕ) (a b : ℝ) : Prop :=
  a ∈ Ioo (p : ℝ) (q : ℝ) ∧ ‖γ b - γ a‖ = s ∧
    ∀ x ∈ Ioo (p : ℝ) (q : ℝ), |x - a| ≤ k * |s - ‖γ b - γ x‖|

private theorem ae_finite_pieces (hl : LipschitzWith L γ) (s : ℝ) :
    ∀ᵐ a : ℝ ∂volume, ∀ (p q : ℚ) (k : ℕ) (r : ℚ),
      {b | b ∈ Ico (r : ℝ) (r + 1) ∧ piece γ s p q k a b}.Finite := by
  refine ae_all_iff.mpr fun p => ae_all_iff.mpr fun q => ae_all_iff.mpr fun k => ?_
  apply ae_finite_graph _ (C := (k : ℝ) * L) (by positivity)
  intro a b c d hab hcd
  rw [abs_sub_comm a c, mul_assoc]
  refine (hab.2.2 c hcd.1).trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  rw [← hcd.2.1, abs_sub_comm]
  refine (abs_norm_sub_norm_le _ _).trans ?_
  rw [sub_sub_sub_cancel_right]
  simpa only [Real.norm_eq_abs] using hl.norm_sub_le b d

/-- Divided difference of the distance in the first variable, with the
sign chosen to give the inward radial derivative at (a,y). -/
private def radial (γ : ℝ → ℂ) (a s : ℝ) (w : ℝ × ℝ) : ℝ :=
  inner ℝ (dslope γ a w.1) ((γ w.2 - γ a) + (γ w.2 - γ w.1)) /
    (‖γ w.2 - γ w.1‖ + s)

private theorem radial_mul (hs : 0 < s) {z : ℝ} (hz : ‖γ z - γ a‖ = s) (x : ℝ) :
    (x - a) * radial γ a s (x, z) = s - ‖γ z - γ x‖ := by
  have hdiff (v w : ℂ) : inner ℝ (v - w) (v + w) = ‖v‖ ^ 2 - ‖w‖ ^ 2 := by
    rw [inner_sub_left, inner_add_right, inner_add_right, real_inner_comm v w,
      real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq]
    ring
  have he : γ x - γ a = (γ z - γ a) - (γ z - γ x) := by abel
  simp only [radial]
  rw [← mul_div_assoc, ← real_inner_smul_left, sub_smul_dslope, he, hdiff, hz,
    div_eq_iff (by positivity : ‖γ z - γ x‖ + s ≠ 0)]
  ring

private theorem radial_continuous (hc : Continuous γ) (hs : 0 < s)
    (hv : deriv γ a ≠ 0) (y : ℝ) : ContinuousAt (radial γ a s) (a, y) := by
  have hd : ContinuousAt (dslope γ a) a :=
    continuousAt_dslope_same.mpr (differentiableAt_of_deriv_ne_zero hv)
  have hx : ContinuousAt (fun w : ℝ × ℝ => γ w.1) (a, y) := (hc.comp continuous_fst).continuousAt
  have hz : ContinuousAt (fun w : ℝ × ℝ => γ w.2) (a, y) := (hc.comp continuous_snd).continuousAt
  have hd' : ContinuousAt (fun w : ℝ × ℝ => dslope γ a w.1) (a, y) :=
    hd.comp_of_eq continuousAt_fst rfl
  exact (hd'.inner ((hz.sub continuousAt_const).add (hz.sub hx))).div
    ((hz.sub hx).norm.add continuousAt_const) (by
      change ‖γ y - γ a‖ + s ≠ 0
      positivity)

/-- Transversality at one pair gives a uniform lower bound for nearby
partners, even though differentiability is assumed only at a. -/
private theorem transverse_piece (hc : Continuous γ) (hs : 0 < s)
    (hv : deriv γ a ≠ 0) (ht : inner ℝ (deriv γ a) (γ y - γ a) ≠ 0) :
    ∃ (p q : ℚ) (k : ℕ) (δ : ℝ), 0 < δ ∧ ∀ z : ℝ, |z - y| < δ →
      ‖γ z - γ a‖ = s → piece γ s p q k a z := by
  have hn : radial γ a s (a, y) ≠ 0 := by
    simp only [radial, dslope_same, inner_add_right]
    exact div_ne_zero (by simpa only [← two_mul] using mul_ne_zero (by norm_num : (2 : ℝ) ≠ 0) ht)
      (by positivity)
  obtain ⟨k, hk⟩ := exists_nat_gt (1 / |radial γ a s (a, y)|)
  have hlt := (div_lt_iff₀ (abs_pos.mpr hn)).mp hk
  have hcont : ContinuousAt (fun w => (k : ℝ) * |radial γ a s w|) (a, y) :=
    continuousAt_const.mul (radial_continuous hc hs hv y).abs
  obtain ⟨δ, hδ, hbd⟩ := Metric.eventually_nhds_iff.mp (hcont.tendsto.eventually_const_lt hlt)
  obtain ⟨p, hp, hp'⟩ := exists_rat_btwn (show a - δ < a by linarith)
  obtain ⟨q, hq, hq'⟩ := exists_rat_btwn (show a < a + δ by linarith)
  refine ⟨p, q, k, δ, hδ, fun z hz he => ⟨⟨hp', hq⟩, he, ?_⟩⟩
  intro x hx
  have hnear : dist (x, z) (a, y) < δ := by
    rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq]
    exact max_lt (abs_lt.mpr ⟨by linarith [hx.1], by linarith [hx.2]⟩) hz
  rw [← radial_mul hs he, abs_mul, mul_left_comm]
  exact le_mul_of_one_le_right (abs_nonneg _) (hbd hnear).le

/-- For almost every base point with nonzero velocity, all accumulating
partners give chords perpendicular to the velocity. -/
private theorem ae_normal (hl : LipschitzWith L γ) (hs : 0 < s) :
    ∀ᵐ a : ℝ ∂volume, deriv γ a ≠ 0 → ∀ y : ℝ,
      (∀ ε : ℝ, 0 < ε → ∃ z : ℝ, z ≠ y ∧ |z - y| < ε ∧ ‖γ z - γ a‖ = s) →
      ‖γ y - γ a‖ = s ∧ inner ℝ (deriv γ a) (γ y - γ a) = 0 := by
  filter_upwards [ae_finite_pieces hl s] with a ha
  intro hv y hy
  constructor
  · have hc : IsClosed {z | ‖γ z - γ a‖ = s} :=
      isClosed_eq (hl.continuous.sub continuous_const).norm continuous_const
    apply hc.closure_subset
    apply Metric.mem_closure_iff.mpr
    intro ε hε
    obtain ⟨z, _, hz, he⟩ := hy ε hε
    exact ⟨z, he, by rwa [dist_comm, Real.dist_eq]⟩
  by_contra ht
  obtain ⟨p, q, k, δ, hδ, hpiece⟩ := transverse_piece hl.continuous hs hv ht
  obtain ⟨r, hr, hr'⟩ := exists_rat_btwn (show y - 1 < y by linarith)
  have hc := ((ha p q k r).sdiff (t := {y})).isClosed
  suffices h : y ∈ closure ({b | b ∈ Ico (r : ℝ) (r + 1) ∧ piece γ s p q k a b} \ {y}) from
    (hc.closure_subset h).2 rfl
  apply Metric.mem_closure_iff.mpr
  intro ε hε
  have hη : 0 < min (min ε δ) (min (y - r) (r + 1 - y)) :=
    lt_min (lt_min hε hδ) (lt_min (by linarith) (by linarith))
  obtain ⟨z, hne, hz, he⟩ := hy _ hη
  obtain ⟨⟨hε', hδ'⟩, hlo, hhi⟩ := (show (|z-y| < ε ∧ |z-y| < δ) ∧
      |z-y| < y - r ∧ |z-y| < r + 1 - y by simpa only [lt_min_iff] using hz)
  have hz' : z ∈ Ico (r : ℝ) (r + 1) :=
    ⟨by linarith [(abs_lt.mp hlo).1], by linarith [(abs_lt.mp hhi).2]⟩
  exact ⟨z, ⟨⟨hz', hpiece z hδ' he⟩, hne⟩, by rwa [dist_comm, Real.dist_eq]⟩

/-- Multiplication by the conjugate velocity carries both possible
normal chords to the imaginary axis, on a circle of fixed radius. -/
private theorem two_values {v u : ℂ} (hs : 0 < s) (hu : ‖u‖ = s) (hn : inner ℝ v u = 0) :
    u * conj v = ↑(s * ‖v‖) * Complex.I ∨
    u * conj v = ↑(-(s * ‖v‖)) * Complex.I := by
  let w := u * conj v
  have hreal : w.re = 0 := by simpa only [Complex.inner] using hn
  have hw : ↑w.im * Complex.I = w := by
    simpa only [hreal, Complex.ofReal_zero, zero_add] using Complex.re_add_im w
  have hnorm : |w.im| = s * ‖v‖ := by
    calc
      |w.im| = ‖(w.im : ℂ) * Complex.I‖ := by
        rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, Complex.norm_I, mul_one]
      _ = ‖w‖ := congrArg norm hw
      _ = s * ‖v‖ := by rw [show w = u * conj v from rfl, norm_mul, hu, Complex.norm_conj]
  rcases (abs_eq (by positivity : 0 ≤ s * ‖v‖)).mp hnorm with h | h
  · left
    rw [← h]
    exact hw.symm
  · right
    rw [← h]
    exact hw.symm

end Partner

/-- Almost every parameter line has at most two accumulation points of
partners, with repeated representatives counted only once on the circle. -/
theorem ae_normal_partners {γ : ℝ → ℂ} {L : ℝ≥0} (hl : LipschitzWith L γ)
    (hp : Function.Periodic γ 1) (hi : InjOn γ (Ico 0 1))
    (hv : ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1), deriv γ a ≠ 0)
    {s : ℝ} (hs : 0 < s) :
    ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1), ∃ b c : 𝕋, ∀ y : ℝ,
      (∀ ε : ℝ, 0 < ε → ∃ z : ℝ, z ≠ y ∧ |z - y| < ε ∧ ‖γ z - γ a‖ = s) →
      (y : 𝕋) = b ∨ (y : 𝕋) = c := by
  filter_upwards [hv, ae_restrict_of_ae (Partner.ae_normal hl hs)] with a ha hn
  let F (t : 𝕋) := (AddCircle.liftIco 1 0 γ t - γ a) * conj (deriv γ a)
  have hF : Function.Injective F := by
    intro x y he
    apply (AddCircle.equivIco 1 0).injective
    apply Subtype.ext
    have hm (u : 𝕋) : (AddCircle.equivIco 1 0 u).val ∈ Ico 0 1 := by
      simpa only [zero_add] using (AddCircle.equivIco 1 0 u).property
    exact hi (hm x) (hm y) (sub_left_inj.mp
      (mul_right_cancel₀ ((map_ne_zero (conj : ℂ →+* ℂ)).mpr ha) he))
  refine ⟨Function.invFun F (↑(s * ‖deriv γ a‖) * Complex.I),
    Function.invFun F (↑(-(s * ‖deriv γ a‖)) * Complex.I), ?_⟩
  intro y hy
  obtain ⟨hu, hnorm⟩ := hn ha y hy
  have he : F (y : 𝕋) = (γ y - γ a) * conj (deriv γ a) := by
    simp only [F, AddCircle.liftIco_coe_apply_of_periodic hp]
  rcases Partner.two_values hs hu hnorm with h | h
  · left
    rw [← h, ← he, Function.leftInverse_invFun hF]
  · right
    rw [← h, ← he, Function.leftInverse_invFun hF]

end L292

/-- info: 'L292.ae_normal_partners' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.ae_normal_partners
