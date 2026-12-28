import L292.GridCollar
import L292.DomainStatement
import Mathlib.MeasureTheory.Measure.Hausdorff
import Mathlib.MeasureTheory.Measure.Lebesgue.Complex
import Mathlib.Tactic.LinearCombination

/-! # The chord level and its Lipschitz image are null

A pair of circles with distinct centers has at most two common points.
Consequently the length-s sections, indexed by the first endpoint, are
pairwise essentially disjoint. Only countably many have positive measure.
-/

open MeasureTheory Set
open scoped NNReal ComplexConjugate
namespace L292.Grid

theorem image_null {f : ℝ × ℝ → ℂ} {L : ℝ≥0} (hl : LipschitzWith L f)
    {S : Set (ℝ × ℝ)} (hs : volume S = 0) : volume (f '' S) = 0 := by
  rw [← Complex.volume_preserving_equiv_real_prod.symm.measure_preimage_equiv,
    ← Complex.measurableEquivRealProd.image_eq_preimage_symm, ← image_comp]
  have h := (Complex.equivRealProdCLM.toContinuousLinearMap.lipschitzWith.comp hl).hausdorffMeasure_image_le
    (show (0:ℝ) ≤ 2 by norm_num) S
  rw [hausdorffMeasure_prod_real, hs, mul_zero] at h
  exact nonpos_iff_eq_zero.mp h

private theorem common_points {a b z q : ℂ} {s : ℝ} (hne : a ≠ b)
    (ha : ‖z-a‖ = s) (hb : ‖z-b‖ = s) (ha' : ‖q-a‖ = s) (hb' : ‖q-b‖ = s) :
    z = q ∨ z = a + b - q := by
  have h {u v : ℂ} (hu : ‖u-v‖ = s) :
      (u-v) * (conj u - conj v) = (s:ℂ)^2 := by
    rw [← map_sub, Complex.mul_conj, Complex.normSq_eq_norm_sq, hu, Complex.ofReal_pow]
  have e : ((z-q)*(z-(a+b-q))) * (conj b - conj a) = 0 := by
    linear_combination (z-b) * h ha - (z-a) * h hb - (q-b) * h ha' + (q-a) * h hb'
  have hn : conj b - conj a ≠ 0 := sub_ne_zero.mpr
    (fun he => hne (by simpa using congrArg (starRingEnd ℂ) he.symm))
  simpa only [mul_eq_zero, sub_eq_zero] using (mul_eq_zero.mp e).resolve_right hn

variable {γ : ℝ → ℂ}

private theorem fract_eq (hp : Function.Periodic γ 1) (t : ℝ) : γ (Int.fract t) = γ t := by
  simpa only [zsmul_eq_mul, mul_one, Int.self_sub_floor] using hp.sub_zsmul_eq (x := t) ⌊t⌋

private theorem countable_times {S : Set ℂ} (hp : Function.Periodic γ 1)
    (hi : InjOn γ (Ico 0 1)) (hs : S.Countable) : (γ ⁻¹' S).Countable := by
  let f : Ico (0:ℝ) 1 → ℂ := fun x => γ x
  have hf : Function.Injective f := fun x y e => Subtype.ext (hi x.property y.property e)
  refine (((hs.preimage hf).prod (countable_univ (α := ℤ))).image
    (fun z : Ico (0:ℝ) 1 × ℤ => (z.1.val : ℝ) + z.2)).mono ?_
  intro t ht
  exact ⟨(⟨Int.fract t, Int.fract_nonneg t, Int.fract_lt_one t⟩, ⌊t⌋),
    ⟨show γ (Int.fract t) ∈ S by rw [fract_eq hp]; exact ht, mem_univ _⟩, Int.fract_add_floor t⟩

/-- On the entire parameter plane, the pullback of the torus level is null. -/
theorem chord_null (hc : Continuous γ) (hp : Function.Periodic γ 1)
    (hi : InjOn γ (Ico 0 1)) (s : ℝ) :
    volume {p : ℝ × ℝ | ‖torusChord γ (point p.1 p.2)‖ = s} = 0 := by
  let E (a : ℂ) := {t | ‖γ t - a‖ = s}
  have hmeas (a : ℂ) : MeasurableSet (E a) :=
    (isClosed_eq (hc.sub continuous_const).norm continuous_const).measurableSet
  have had (a b : ℂ) (hab : a ≠ b) : AEDisjoint volume (E a) (E b) := by
    rcases (E a ∩ E b).eq_empty_or_nonempty with he | ⟨t, ha, hb⟩
    · exact (show volume (E a ∩ E b) = 0 by rw [he, measure_empty])
    apply Set.Countable.measure_zero
    refine (countable_times hp hi (S := {γ t, a+b-γ t}) (by simp)).mono ?_
    intro z hz
    exact common_points hab hz.1 hz.2 ha hb
  have hcount : {a | 0 < volume (E a)}.Countable :=
    Measure.countable_meas_pos_of_disjoint_iUnion₀ (fun a => (hmeas a).nullMeasurableSet)
      (fun a b h => had a b h)
  have ha : ∀ᵐ x : ℝ, volume (E (γ x)) = 0 := by
    have h := (countable_times hp hi hcount).measure_zero volume
    rw [ae_iff]
    exact measure_mono_null (fun x hx => pos_iff_ne_zero.mpr hx) h
  simp only [point, torusChord, torusEnds_coe hp]
  rw [Measure.volume_eq_prod, Measure.prod_apply (s := {p : ℝ × ℝ | ‖γ p.2 - γ p.1‖ = s})
    (isClosed_eq ((hc.comp continuous_snd).sub (hc.comp continuous_fst)).norm
      continuous_const).measurableSet]
  exact (lintegral_congr_ae (show (fun x => volume (E (γ x))) =ᵐ[volume] fun _ => 0 from ha)).trans
    (lintegral_zero)

end L292.Grid
