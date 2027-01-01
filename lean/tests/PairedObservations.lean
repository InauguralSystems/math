import PairedObservations

/-! Deterministic controls. None of these examples simulates gravitational collapse. -/

open PairedObservations Asymptotics Filter Topology

namespace PairedControls

noncomputable section

-- A two-run control with r = 4 and σ = 2. Even correct pairing leaves bias 1.
private def curve (s d : ℝ) := 4 * d + 2 * (s * Real.sqrt d) + 1
private def clock (s x : ℝ) := x / 4 - 2 / 4 * (s * Real.sqrt (x / 4))

private theorem criterion (s u : ℝ) :
    mirrorResidual (curve s) (clock u) 4 =o[atTop] Real.sqrt ↔
      (fun d => s * Real.sqrt d - u * Real.sqrt d) =o[atTop] Real.sqrt := by
  apply residual_iff (σ := 2) (W := fun d => s * Real.sqrt d)
    (V := fun d => u * Real.sqrt d) (by norm_num) (by norm_num)
  · simp only [curve, add_sub_cancel_left]
    exact (isLittleO_const_id_atTop (1 : ℝ)).comp_tendsto Real.tendsto_sqrt_atTop
  · simp only [clock, sub_self]
    exact isLittleO_zero _ _

example (s : ℝ) : mirrorResidual (curve s) (clock s) 4 =o[atTop] Real.sqrt := by
  rw [criterion]
  simp only [sub_self]
  exact isLittleO_zero _ _

example (s d : ℝ) : mirrorResidual (curve s) (clock s) 4 d = 1 := by
  simp only [mirrorResidual, curve, clock, mul_div_cancel_left₀ _ (by norm_num : (4 : ℝ) ≠ 0)]
  ring

-- Swap the +1 and -1 runs in just the clock column.
example (s u : ℝ) (h : s ≠ u) : ¬ mirrorResidual (curve s) (clock u) 4 =o[atTop] Real.sqrt := by
  rw [criterion]
  simp_rw [← sub_mul, isLittleO_const_mul_left_iff (sub_ne_zero.mpr h)]
  apply isLittleO_irrefl
  exact ((eventually_gt_atTop (0 : ℝ)).mono fun _ ht => (Real.sqrt_pos.mpr ht).ne').frequently

-- At d = 100 the + run reads 421 and 95. The two budgets just touch.
private theorem one_scale (l : ℝ) :
    (∃ z : ℝ, |421 - (4 * 100 + z)| ≤ 1 / 2 ∧ |l - (100 - z / 4)| ≤ 1 / 8) ↔
      |421 + 4 * l - 800| ≤ 1 := by
  have h := mirror_compatible_iff (fun _ => 421) (fun _ => l) 100
    (r := 4) (a := 1 / 2) (b := 1 / 8) (by norm_num) (by norm_num) (by norm_num)
  norm_num [mirrorResidual] at h ⊢
  exact h

example : ∃ z : ℝ, |421 - (4 * 100 + z)| ≤ 1 / 2 ∧ |95 - (100 - z / 4)| ≤ 1 / 8 := by
  rw [one_scale]
  norm_num

-- The same budgets reject 105 from the swapped clock.
example : ¬ ∃ z : ℝ, |421 - (4 * 100 + z)| ≤ 1 / 2 ∧ |105 - (100 - z / 4)| ≤ 1 / 8 := by
  rw [one_scale]
  norm_num

-- Touching error intervals still allow one common reading.
example : ∃ y : ℝ → ℝ, ∀ t ∈ Set.Icc (0 : ℝ) 1,
    |0 - y t| ≤ 1 ∧ |2 - y t| ≤ 1 := by
  apply (tidal_overlap_iff (f := fun _ => 0) (g := fun _ => 2)).mpr
  intro t ht
  norm_num

-- A triangular detector table has constant limits down each column and
-- across each row, yet those two limits are different.
example : ¬ ∃ z : ℝ, Tendsto (fun p : ℕ × ℕ => if p.1 ≤ p.2 then (1 : ℝ) else 0)
    atTop (𝓝 z) := by
  apply no_joint_detector_limit (P := fun n m => if n ≤ m then 1 else 0)
    (a := fun _ => 0) (s := 0)
  · intro n
    exact tendsto_const_nhds.congr' ((eventually_ge_atTop n).mono fun _ h => (ite_eq_left h).symm)
  · intro m
    exact tendsto_const_nhds.congr'
      ((eventually_gt_atTop m).mono fun _ h => (ite_eq_right h.not_ge).symm)
  · exact tendsto_const_nhds
  · exact zero_lt_one

end
end PairedControls
