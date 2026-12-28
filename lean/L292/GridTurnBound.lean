import L292.GridTurnLimit

/-! # Control of the winding error under refinement

On any changed square the L¹ cost is bounded by the area of that
square times a fixed constant. Sum over the fine grid, charging the
changed labels only to coarse squares meeting the collar.
-/

open Set MeasureTheory Filter Topology
open scoped NNReal

namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

variable {f : ℝ × ℝ → ℂ} {L : ℝ≥0} {n m : ℕ} {U K : Set T}

private theorem sum_bound {s : Finset ℕ} (g : ℕ → ℂ → ℝ) (B : ℕ → ℝ)
    (h : ∀ i ∈ s, Integrable (g i) ∧ (∫ z, |g i z|) ≤ B i) :
    Integrable (fun z => ∑ i ∈ s, g i z) ∧
      (∫ z, |∑ i ∈ s, g i z|) ≤ ∑ i ∈ s, B i := by
  have hi := integrable_finsetSum s (fun i hi => (h i hi).1)
  have ha := fun i hi => (h i hi).1.abs
  refine ⟨hi, (integral_mono hi.abs (integrable_finsetSum s ha)
    (fun _ => Finset.abs_sum_le_sum_abs _ _)).trans ?_⟩
  rw [integral_finsetSum s ha]
  exact Finset.sum_le_sum (fun i hi => (h i hi).2)

open Classical in
private theorem bound_piece (hf : LipschitzWith L f) (hn : 0 < n) (hm : 0 < m)
    (hsub : frontier U ⊆ K) (x y : ℝ) :
    Integrable (fun z => pieces n m x y (fun u v => defect n m U f x y u v z)) ∧
      (∫ z, |pieces n m x y (fun u v => defect n m U f x y u v z)|) ≤
        24 * Real.pi * (L:ℝ)^2 * (if near K (w n) x y then (w n)^2 else 0) := by
  classical
  let C := 24 * Real.pi * (L:ℝ)^2
  let d (i j : ℕ) := defect n m U f x y (part n m x i) (part n m y j)
  let B := C * (if near K (w n) x y then (w (n*m))^2 else 0)
  have hw := w_pos (Nat.mul_pos hn hm)
  have small (i : ℕ) (hi : i ∈ Finset.range m) (j : ℕ) (hj : j ∈ Finset.range m) :
      Integrable (d i j) ∧ (∫ z, |d i j z|) ≤ B := by
    let u := part n m x i
    let v := part n m y j
    refine ⟨(cellAngle_integral hf u v hw).1.const_mul _, ?_⟩
    by_cases he : mark U x y = mark U u v
    · have hB : 0 ≤ B := by unfold B C; split <;> positivity
      simpa only [d, defect, ← show mark U x y =
        mark U (part n m x i) (part n m y j) from he, sub_self, zero_mul, abs_zero,
        integral_zero] using hB
    · have hnear := near_of_part_change hn hm hsub x y
        (Finset.mem_range.mp hi).le (Finset.mem_range.mp hj).le he
      have hmark : |mark U u v - mark U x y| = 1 := by
        unfold mark at he ⊢
        split_ifs at * <;> norm_num at *
      change (∫ z, |(mark U u v - mark U x y) * cellAngle f u v (w (n*m)) z|) ≤ _
      simp only [B, ite_eq_left hnear, abs_mul, hmark, one_mul]
      exact cellAngle_bound hf u v hw
  have h := sum_bound (s := Finset.range m)
    (fun i z => ∑ j ∈ Finset.range m, d i j z)
    (fun _ => ∑ _j ∈ Finset.range m, B)
    (fun i hi => sum_bound (d i) (fun _ => B) (small i hi))
  refine ⟨h.1, h.2.trans ?_⟩
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul, B, C]
  split
  · unfold w
    push_cast
    exact le_of_eq (by field_simp)
  · simp

/-- The integral on a finite grid is the signed area sum times π. -/
theorem turn_integral (hf : LipschitzWith L f) (hn : 0 < n) (U : Set T) :
    Integrable (turn n U f) ∧
    (∫ z, turn n U f z) = Real.pi * fill n U (fun x y => cellArea f x y (w n)) := by
  let g (i j : ℕ) (z : ℂ) := mark U (coord n i) (coord n j) *
    cellAngle f (coord n i) (coord n j) (w n) z
  have hi (i j : ℕ) (_ : j ∈ Finset.range n) : Integrable (g i j) :=
    (cellAngle_integral hf _ _ (w_pos hn)).1.const_mul _
  have hrow := fun i => integrable_finsetSum (Finset.range n) (hi i)
  refine ⟨integrable_finsetSum (Finset.range n) (fun i _ => hrow i), ?_⟩
  have row (i : ℕ) := integral_finsetSum (Finset.range n) (hi i)
  refine (integral_finsetSum (Finset.range n) (fun i _ => hrow i)).trans ?_
  simp only [row, g, integral_const_mul, (cellAngle_integral hf _ _ (w_pos hn)).2,
    fill, total, Finset.mul_sum]
  exact Finset.sum_congr rfl (fun _ _ => Finset.sum_congr rfl (fun _ _ => by ring))

/-- The bound is independent of the refinement factor. -/
theorem turn_refine_bound (hf : LipschitzWith L f) (hn : 0 < n) (hm : 0 < m)
    (hsub : frontier U ⊆ K) :
    (∫ z, |turn (n*m) U f z - turn n U f z|) ≤ 24 * Real.pi * (L:ℝ)^2 * collar n K := by
  classical
  let g (i j : ℕ) (z : ℂ) := pieces n m (coord n i) (coord n j)
    (fun u v => defect n m U f (coord n i) (coord n j) u v z)
  let B (i j : ℕ) := 24 * Real.pi * (L:ℝ)^2 *
    (if near K (w n) (coord n i) (coord n j) then (w n)^2 else 0)
  have h := sum_bound (s := Finset.range n)
    (fun i z => ∑ j ∈ Finset.range n, g i j z)
    (fun i => ∑ j ∈ Finset.range n, B i j)
    (fun i _ => sum_bound (g i) (B i) (fun j _ => bound_piece hf hn hm hsub _ _))
  refine (integral_congr_ae ((turn_refine hf hn hm U).mono
    (fun _ he => congrArg abs he))).trans_le ?_
  simpa only [collar, total, Finset.mul_sum, B, g] using h.2

end L292.Grid
