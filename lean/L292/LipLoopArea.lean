import L292.LipAction
import L292.LipRecord
import L292.LipWinding
import L292.LoopArea

/-! # Common area and unit winding of simple locally Lipschitz records -/

open Isoperimetric

namespace L292

/-- A locally Lipschitz loop of fixed-length chords with zero action has
a record enclosing the origin if the record is simple. Its area is fixed
and its winding is either one or minus one. -/
theorem loop_area_lip {V R : ℝ → ℂ} (hV : LocallyLipschitz V) (hR : LocallyLipschitz R)
    {H s : ℝ} (hs : 0 < s) (hp : ∀ t, 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t))
    (hn : ∀ t, ‖R t - V t‖ = s)
    (ha : (∫ t in (0 : ℝ)..1, det ((V t + R t) / 2) (deriv (fun t => R t - V t) t)) = 0)
    (hc : plot H V R 0 = plot H V R 1) (hi : Set.InjOn (plot H V R) (Set.Ico 0 1)) :
    RectifiableJordan (plot H V R) ∧ (0 : Plane) ∈ enclosed (plot H V R) ∧
      area (plot H V R) = H * s ^ 2 * Real.pi ∧
      (MovingSofa.curveWinding zero_le_one (fun t => plot H V R t) 0 = 1 ∨
       MovingSofa.curveWinding zero_le_one (fun t => plot H V R t) 0 = -1) := by
  have hz := record_locallyLipschitz hV hR hp
  have hj : RectifiableJordan (plot H V R) := by
    have h : ContDiff ℝ 1 Complex.orthonormalBasisOneI.repr :=
      Complex.orthonormalBasisOneI.repr.contDiff
    have hd := h.locallyLipschitz.comp hz
    change LocallyLipschitz (plot H V R) at hd
    refine ⟨hd.continuous.continuousOn, hc, hi, ?_⟩
    simpa only [Set.uIcc_of_le zero_le_one] using (ac_of_locallyLipschitz hd 0 1).boundedVariationOn
  let c (t : ℝ) := Real.sqrt (H + inner ℝ ((V t + R t) / 2) (R t - V t))
  have hpos (t : ℝ) : 0 < c t := Real.sqrt_pos.mpr (hp t)
  have h0 : (0 : Plane) ∉ trace (plot H V R) := by
    rintro ⟨t, _, ht⟩
    have h : c t • (R t - V t) = 0 :=
      Complex.orthonormalBasisOneI.repr.injective (ht.trans (map_zero _).symm)
    exact (smul_ne_zero (hpos t).ne' (norm_pos_iff.mp (show 0 < ‖R t - V t‖ by rwa [hn]))) h
  have hcont : Continuous c :=
    (continuous_const.add (((hV.continuous.add hR.continuous).div_const 2).inner
      (hR.continuous.sub hV.continuous))).sqrt
  have hw := winding_scaled_lip (u := fun t => R t - V t) (hR.sub hV) hcont hpos hs hn
  have hbv : hj.bvPath.val = fun t : Set.Icc (0 : ℝ) 1 =>
      !₂[(c t • (R t - V t)).re, (c t • (R t - V t)).im] := rfl
  rw [← hbv] at hw
  have heq : MovingSofa.curveAreaFunctional hj.bvPath =
      H * s ^ 2 * Real.pi * MovingSofa.curveWinding zero_le_one hj.bvPath.val 0 := by
    refine (signed_area_lip hz hj).trans ?_
    change (∫ t in (0 : ℝ)..1, det (record H (V t) (R t))
      (deriv (fun t => record H (V t) (R t)) t)) / 2 = _
    rw [record_area_lip hV hR hp hn ha, hw]
    ring
  obtain ⟨hinside, harea⟩ := encloses_of_signedArea hj h0 heq
  refine ⟨hj, hinside, harea, ?_⟩
  obtain ⟨o, hor⟩ := hj.exists_orientation
  have hw' := hor.2.2.2.2.2.2 0 hinside
  cases o
  · exact Or.inr hw'
  · exact Or.inl hw'

end L292
