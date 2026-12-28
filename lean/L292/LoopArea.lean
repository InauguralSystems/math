import L292.Area
import L292.Record
import L292.Winding

/-! # The common area of simple chord records in L292 §2 -/

open Isoperimetric

namespace L292

/-- The record loop in Euclidean coordinates, for Jordan separation and area. -/
noncomputable def plot (H : ℝ) (V R : ℝ → ℂ) (t : ℝ) : Plane :=
  !₂[(record H (V t) (R t)).re, (record H (V t) (R t)).im]

/-- With the radial scale used in `record`, every simple closed record loop
of a length-`s` motion with zero chord action encloses the origin and has
ordinary area `H * s² * π`. No orientation or nonvanishing velocity is assumed. -/
theorem loop_area {V R : ℝ → ℂ} (hV : ContDiff ℝ 1 V) (hR : ContDiff ℝ 1 R)
    {H s : ℝ} (hs : 0 < s) (hp : ∀ t, 0 < H + inner ℝ ((V t + R t) / 2) (R t - V t))
    (hn : ∀ t, ‖R t - V t‖ = s)
    (ha : (∫ t in (0 : ℝ)..1, det ((V t + R t) / 2) (deriv (fun t => R t - V t) t)) = 0)
    (hc : plot H V R 0 = plot H V R 1) (hi : Set.InjOn (plot H V R) (Set.Ico 0 1)) :
    RectifiableJordan (plot H V R) ∧ (0 : Plane) ∈ enclosed (plot H V R) ∧
      area (plot H V R) = H * s ^ 2 * Real.pi := by
  have hz := record_contDiff hV hR hp
  have hj : RectifiableJordan (plot H V R) := by
    have hd : ContDiff ℝ 1 (plot H V R) := Complex.orthonormalBasisOneI.repr.contDiff.comp hz
    refine ⟨hd.continuous.continuousOn, hc, hi, ?_⟩
    have hac : AbsolutelyContinuousOnInterval (plot H V R) 0 1 :=
      hd.contDiffOn.absolutelyContinuousOnInterval
    simpa only [Set.uIcc_of_le zero_le_one] using hac.boundedVariationOn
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
  have hw := winding_scaled (u := fun t => R t - V t) (hR.sub hV) hcont hpos hs hn
  have hbv : hj.bvPath.val = fun t : Set.Icc (0 : ℝ) 1 =>
      !₂[(c t • (R t - V t)).re, (c t • (R t - V t)).im] := rfl
  rw [← hbv] at hw
  refine ⟨hj, encloses_of_signedArea hj h0 ?_⟩
  refine (signed_area hz hj).trans ?_
  change (∫ t in (0 : ℝ)..1, det (record H (V t) (R t))
    (deriv (fun t => record H (V t) (R t)) t)) / 2 = _
  rw [record_area hV hR hp hn ha, hw]
  ring

end L292
