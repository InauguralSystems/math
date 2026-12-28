import L292.DomainStatement
import L292.LogClass
import Mathlib.Analysis.SpecialFunctions.Complex.Circle

/-! # The cylinder of ordered pairs as a punctured open disk

The first endpoint determines the angle and the positive interval from
the first endpoint to the second determines the radius.
-/

noncomputable section

open Set Complex
open scoped Real

namespace L292.TorusChart

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

def band : Set T := (diagonal 𝕋)ᶜ

def gap (p : T) : ℝ := (AddCircle.equivIco 1 0 (p.2 - p.1)).val

def phase (a : 𝕋) : ℂ := a.toCircle

def chart (p : T) : ℂ := gap p * phase p.1

lemma open_band : IsOpen band := isClosed_diagonal.isOpen_compl

lemma gap_mem (p : T) : gap p ∈ Ico 0 1 := by
  simpa only [gap, zero_add] using (AddCircle.equivIco 1 0 (p.2 - p.1)).property

lemma gap_coe (p : T) : ((gap p : ℝ) : 𝕋) = p.2 - p.1 := AddCircle.coe_equivIco

lemma gap_pos {p : T} (hp : p ∈ band) : 0 < gap p := by
  refine (gap_mem p).1.lt_of_ne ?_
  intro h
  have h0 := gap_coe p
  rw [← h, AddCircle.coe_zero] at h0
  exact hp (mem_diagonal_iff.mpr (sub_eq_zero.mp h0.symm).symm)

lemma gap_at (a : 𝕋) {t : ℝ} (ht : t ∈ Ico 0 1) :
    gap (a, a + (t : 𝕋)) = t := by
  simp only [gap, add_sub_cancel_left]
  exact AddCircle.equivIco_coe_of_mem (by rwa [zero_add])

lemma band_at (a : 𝕋) {t : ℝ} (ht : t ∈ Ioo 0 1) :
    (a, a + (t : 𝕋)) ∈ band := by
  intro h
  have he : ((t : ℝ) : 𝕋) = 0 := by
    simpa using (show a + (t : 𝕋) = a from (mem_diagonal_iff.mp h).symm)
  have e := gap_at a (show t ∈ Ico 0 1 from ⟨ht.1.le, ht.2⟩)
  rw [he, ← AddCircle.coe_zero (1 : ℝ), gap_at a (left_mem_Ico.mpr zero_lt_one)] at e
  exact ht.1.ne e

lemma gap_cont : ContinuousOn gap band := by
  intro p hp
  have h : p.2 - p.1 ≠ ((0 : ℝ) : 𝕋) := by
    rw [AddCircle.coe_zero, sub_ne_zero]
    exact fun e => hp (mem_diagonal_iff.mpr e.symm)
  have hr := continuous_subtypeVal.continuousAt.comp
    (AddCircle.continuousAt_equivIco 1 0 h)
  exact (hr.comp (f := fun p : T => p.2 - p.1)
    (continuous_snd.sub continuous_fst).continuousAt).continuousWithinAt

lemma phase_cont : Continuous phase :=
  continuous_subtypeVal.comp AddCircle.continuous_toCircle

lemma phase_ne (a : 𝕋) : phase a ≠ 0 := Circle.coe_ne_zero _

lemma phase_coe (t : ℝ) : phase (t : 𝕋) = exp (t * (2 * π * I)) := by
  rw [phase, AddCircle.toCircle_apply_mk, Circle.coe_exp]
  push_cast
  congr 1
  ring

lemma chart_cont : ContinuousOn chart band :=
  gap_cont.ofReal.mul (phase_cont.comp continuous_fst).continuousOn

lemma norm_chart (p : T) : ‖chart p‖ = gap p := by
  rw [chart, norm_mul, norm_real, Real.norm_eq_abs, abs_of_nonneg (gap_mem p).1, phase,
    Circle.norm_coe, mul_one]

lemma chart_ne (p : T) (hp : p ∈ band) : chart p ≠ 0 :=
  norm_pos_iff.mp (by rw [norm_chart]; exact gap_pos hp)

lemma chart_inj : InjOn chart band := by
  intro a ha b _ he
  have e : gap a = gap b := by rw [← norm_chart, ← norm_chart, he]
  have hn : (gap a : ℂ) ≠ 0 := ofReal_ne_zero.mpr (gap_pos ha).ne'
  unfold chart at he
  rw [← e] at he
  have eq := AddCircle.injective_toCircle (one_ne_zero : (1 : ℝ) ≠ 0)
    (show a.1.toCircle = b.1.toCircle from Subtype.ext (mul_left_cancel₀ hn he))
  refine Prod.ext eq ?_
  have es := congrArg (fun t : ℝ => (t : 𝕋)) e
  rw [gap_coe, gap_coe, eq] at es
  exact sub_left_inj.mp es

lemma chart_surj {z : ℂ} (hz : 0 < ‖z‖) (hu : ‖z‖ < 1) :
    ∃ p ∈ band, chart p = z := by
  let a := (AddCircle.homeomorphCircle (one_ne_zero : (1 : ℝ) ≠ 0)).symm (Circle.exp z.arg)
  refine ⟨_, band_at a (show ‖z‖ ∈ Ioo 0 1 from ⟨hz, hu⟩), ?_⟩
  have hphase : phase a = exp (z.arg * I) := by
    simp only [a, phase, ← AddCircle.homeomorphCircle_apply one_ne_zero,
      Homeomorph.apply_symm_apply, Circle.coe_exp]
  rw [chart, gap_at a (show ‖z‖ ∈ Ico 0 1 from ⟨hz.le, hu⟩), hphase,
    norm_mul_exp_arg_mul_I]

/-- A closed band of radii strictly inside the disk remains closed on
the torus, whose diagonal identifies the two ends. -/
lemma closed_band {l u : ℝ} (hl : 0 < l) (hu : u < 1) :
    IsClosed {p | gap p ∈ Icc l u} := by
  let R := ((↑) : ℝ → 𝕋) '' Icc l u
  have hR : IsClosed R :=
    (isCompact_Icc.image (show Continuous ((↑) : ℝ → 𝕋) from AddCircle.continuous_mk' 1)).isClosed
  have he : {p | gap p ∈ Icc l u} = (fun p : T => p.2 - p.1) ⁻¹' R := by
    ext p
    constructor
    · intro hp
      exact ⟨gap p, hp, gap_coe p⟩
    · rintro ⟨r, hr, he⟩
      have hm : r ∈ Ico 0 1 := ⟨hl.le.trans hr.1, hr.2.trans_lt hu⟩
      have eg : gap p = r := by
        unfold gap
        dsimp only at he
        rw [← he]
        exact AddCircle.equivIco_coe_of_mem (by rwa [zero_add])
      exact (show gap p ∈ Icc l u from eg.symm ▸ hr)
  rw [he]
  exact hR.preimage (continuous_snd.sub continuous_fst)

end L292.TorusChart
