import L292.EdgeAction
import L292.GridFlux

/-! # Cancelling the endpoint actions on a grid

After subtracting the three explicit terms from the recorded area
on each edge, the remaining horizontal and vertical functions are
periodic in the transverse variable. Their oriented sum on each
cell recovers the area up to the angular increment of the chord.
-/

noncomputable section

open Set
open scoped NNReal

namespace L292.Grid

def residual (V R : ℝ → ℂ) (s H a b : ℝ) : ℝ :=
  edgeArea (fun t => record H (V t) (R t)) a b +
    (edgePrimitive s (V b) (R b) - edgePrimitive s (V a) (R a)) -
    H * s ^ 2 * ang (fun t => R t - V t) a b 0 -
    s ^ 2 / 2 * (edgeArea R a b - edgeArea V a b)

def hor (γ : ℝ → ℂ) (s H y : ℝ) := residual γ (fun _ => γ y) s H

def ver (γ : ℝ → ℂ) (s H x : ℝ) := residual (fun _ => γ x) γ s H

variable {γ : ℝ → ℂ} {s H M x y d : ℝ} {L : ℝ≥0}

theorem periodic_hor (hp : Function.Periodic γ 1) (s H : ℝ) : periodic (hor γ s H) := by
  intro y a b
  simp only [hor, hp y]

theorem periodic_ver (hp : Function.Periodic γ 1) (s H : ℝ) : periodic (ver γ s H) := by
  intro x a b
  simp only [ver, hp x]

private theorem area_const (c : ℂ) (a b : ℝ) : edgeArea (fun _ => c) a b = 0 := by
  simp [edgeArea, det]

/-- The endpoint actions on opposite sides agree, and all four changes
of the primitive cancel. -/
theorem residual_cell (γ : ℝ → ℂ) (s H x y d : ℝ) :
    cellSum (hor γ s H) (ver γ s H) x y d =
      cellArea (fun p => record H (γ p.1) (γ p.2)) x y d -
      H * s ^ 2 * cellAngle (fun p => γ p.2 - γ p.1) x y d 0 := by
  simp only [cellSum, cellArea, cellAngle, hor, ver, residual, area_const]
  delta horizontal vertical
  ring

def errorCoeff (M L H s : ℝ) : ℝ :=
  (2 * M + s) * (4 * |H| * L / s + 3 * M * L) * (3 * L)

theorem errorCoeff_nonneg (hM : 0 ≤ M) (H : ℝ)
    (hs : 0 < s) : 0 ≤ errorCoeff M L H s := by unfold errorCoeff; positivity

private theorem const_lip (c : ℂ) : LipschitzWith L (fun _ : ℝ => c) := by
  apply LipschitzWith.of_dist_le_mul
  intro x y
  rw [dist_self]
  positivity

theorem residual_bounds (hl : LipschitzWith L γ) (hm : ∀ t, ‖γ t‖ ≤ M)
    (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (hs : 0 < s) (hd : 0 ≤ d) (hε : 3 * (L : ℝ) * d ≤ s / 2)
    (hρ : |‖γ y - γ x‖ - s| ≤ 2 * (L : ℝ) * d) :
    |hor γ s H y x (x+d)| ≤ errorCoeff M L H s * d ^ 2 ∧
    |ver γ s H x y (y+d)| ≤ errorCoeff M L H s * d ^ 2 := by
  have hedge (a t : ℝ) (ht : t ∈ uIcc a (a + d)) :
      ‖γ t - γ a‖ ≤ L * d := by
    rw [uIcc_of_le (le_add_of_nonneg_right hd)] at ht
    rw [← dist_eq_norm]
    refine (hl.dist_le_mul _ _).trans (mul_le_mul_of_nonneg_left ?_ L.coe_nonneg)
    rw [Real.dist_eq, abs_of_nonneg (sub_nonneg.mpr ht.1)]
    linarith [ht.2]
  have aux (z : ℂ) (hz : ‖z - (γ y - γ x)‖ ≤ L * d) :
      |‖z‖ - s| ≤ 3 * (L : ℝ) * d := by
    calc
      _ ≤ |‖z‖ - ‖γ y - γ x‖| + |‖γ y - γ x‖ - s| := abs_sub_le _ _ _
      _ ≤ L * d + 2 * L * d := add_le_add ((abs_norm_sub_norm_le _ _).trans hz) hρ
      _ = _ := by ring
  have hor' (t) (ht : t ∈ uIcc x (x+d)) : |‖γ y - γ t‖ - s| ≤ 3 * (L : ℝ) * d := by
    apply aux
    rw [sub_sub_sub_cancel_left, norm_sub_rev]
    exact hedge x t ht
  have ver' (t) (ht : t ∈ uIcc y (y+d)) : |‖γ t - γ x‖ - s| ≤ 3 * (L : ℝ) * d := by
    apply aux
    rw [sub_sub_sub_cancel_right]
    exact hedge y t ht
  constructor
  · refine (edge_action_bound hl (const_lip (γ y)) hm (fun _ => hm y)
      (fun t => hH _ (mem_range_self t) _ (mem_range_self y)) hs hε hor').trans ?_
    rw [add_sub_cancel_left, abs_of_nonneg hd]
    exact le_of_eq (by unfold errorCoeff; ring)
  · refine (edge_action_bound (const_lip (γ x)) hl (fun _ => hm x) hm
      (fun t => hH _ (mem_range_self x) _ (mem_range_self t)) hs hε ver').trans ?_
    rw [add_sub_cancel_left, abs_of_nonneg hd]
    exact le_of_eq (by unfold errorCoeff; ring)

end L292.Grid
