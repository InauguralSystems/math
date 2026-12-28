import L292.ChordNull
import L292.CellDisk

/-! # Refining the grid in the degree integral

We can subdivide a coarse square into m² smaller ones without changing
its angular increment for almost every target. Each internal edge
cancels and each outer edge contributes exactly its original increment.
-/

noncomputable section
open Set MeasureTheory Filter Topology Finset
open scoped NNReal

namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

variable {f : ℝ × ℝ → ℂ} {L : ℝ≥0} {n m : ℕ}

def part (n m : ℕ) (x : ℝ) (i : ℕ) := x + coord (n*m) i

def pieces (n m : ℕ) (x y : ℝ) (g : ℝ → ℝ → ℝ) :=
  ∑ i ∈ range m, ∑ j ∈ range m, g (part n m x i) (part n m y j)

@[simp] theorem part_zero (n m : ℕ) (x : ℝ) : part n m x 0 = x := by simp [part]

theorem part_step (n m : ℕ) (x : ℝ) (i : ℕ) :
    part n m x (i+1) = part n m x i + w (n*m) := by
  rw [part, coord_succ, part, add_assoc]

theorem part_end (hn : 0 < n) (hm : 0 < m) (x : ℝ) : part n m x m = x + w n := by
  unfold part coord w
  push_cast
  field_simp

theorem part_mono (hn : 0 < n) (hm : 0 < m) (x : ℝ) : Monotone (part n m x) := by
  intro i j hij
  exact add_le_add_right
    (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hij) (w_pos (Nat.mul_pos hn hm)).le) _

theorem part_mem (hn : 0 < n) (hm : 0 < m) (x : ℝ) {i : ℕ} (hi : i ≤ m) :
    part n m x i ∈ Icc x (x+w n) :=
  ⟨(part_zero n m x).symm.le.trans (part_mono hn hm x (Nat.zero_le i)),
    (part_mono hn hm x hi).trans (part_end hn hm x).le⟩

private theorem sum_blocks (n m : ℕ) (g : ℕ → ℝ) :
    ∑ i ∈ range (n*m), g i = ∑ i ∈ range n, ∑ k ∈ range m, g (i*m+k) := by
  induction n with
  | zero => simp
  | succ n ih => rw [Nat.succ_mul, sum_range_add, sum_range_succ, ih]

theorem total_refine (hn : 0 < n) (hm : 0 < m) (g : ℝ → ℝ → ℝ) :
    total (n*m) g = total n (fun x y => pieces n m x y g) := by
  have he (i k : ℕ) : coord (n*m) (i*m+k) = part n m (coord n i) k := by
    unfold part coord w
    push_cast
    field_simp
  unfold total pieces
  simp only [sum_blocks n m, he]
  exact sum_congr rfl (fun _ _ => sum_comm)

private theorem angle_parts {e : ℝ → ℂ} (he : LipschitzWith L e)
    (hn : 0 < n) (hm : 0 < m) (x : ℝ) {z : ℂ} (hz : ∀ t, e t ≠ z) :
    ∑ i ∈ range m, ang e (part n m x i) (part n m x (i+1)) z =
      ang e x (x+w n) z := by
  let g (i : ℕ) := ang e x (part n m x i) z
  have hs (i : ℕ) : ang e (part n m x i) (part n m x (i+1)) z = g (i+1) - g i := by
    have hx := (part_zero n m x).symm.le.trans (part_mono hn hm x (Nat.zero_le i))
    rw [eq_sub_iff_add_eq, add_comm]
    exact ang_add he hx (part_mono hn hm x (Nat.le_succ _)) (fun t _ => hz t)
  simp only [hs, sum_range_sub]
  simp [g, part_end hn hm, ang]

private theorem line_avoidance (hf : LipschitzWith L f) (t : ℝ) :
    ∀ᵐ z : ℂ, (∀ u, horizontal f t u ≠ z) ∧ (∀ v, vertical f t v ≠ z) := by
  have hn : volume ((univ : Set ℝ) ×ˢ {t}) = 0 := by
    rw [Measure.volume_eq_prod, Measure.prod_prod]; simp
  have hm : volume ({t} ×ˢ (univ : Set ℝ)) = 0 := by
    rw [Measure.volume_eq_prod, Measure.prod_prod]; simp
  filter_upwards [measure_eq_zero_iff_ae_notMem.mp (image_null hf hn),
    measure_eq_zero_iff_ae_notMem.mp (image_null hf hm)] with z hz hw
  exact ⟨fun u e => hz ⟨(u,t), ⟨mem_univ _, rfl⟩, e⟩,
    fun v e => hw ⟨(t,v), ⟨rfl, mem_univ _⟩, e⟩⟩

private theorem around_grid (m : ℕ) (h v : ℕ → ℕ → ℝ) :
    (∑ i ∈ range m, ∑ j ∈ range m,
      (h j i + v (i+1) j - h (j+1) i - v i j)) =
      (∑ i ∈ range m, h 0 i) + (∑ j ∈ range m, v m j) -
      (∑ i ∈ range m, h m i) - ∑ j ∈ range m, v 0 j := by
  have ha (i j : ℕ) : h j i + v (i+1) j - h (j+1) i - v i j =
      (v (i+1) j - v i j) - (h (j+1) i - h j i) := by ring
  simp_rw [ha]
  have he (i : ℕ) := sum_sub_distrib (s := range m)
    (fun j => v (i+1) j - v i j) (fun j => h (j+1) i - h j i)
  simp_rw [he]
  rw [sum_sub_distrib, sum_comm]
  have hv (j : ℕ) := sum_range_sub (fun i => v i j) m
  have hh (i : ℕ) := sum_range_sub (fun j => h j i) m
  simp_rw [hv, hh, sum_sub_distrib]
  ring

/-- The angle sum for a square equals the sum over its m² subcells.
The exceptional set is contained in the images of the grid lines. -/
theorem cellAngle_refine (hf : LipschitzWith L f) (hn : 0 < n) (hm : 0 < m)
    (x y : ℝ) :
    ∀ᵐ z : ℂ, cellAngle f x y (w n) z =
      pieces n m x y (fun u v => cellAngle f u v (w (n*m)) z) := by
  filter_upwards [line_avoidance hf x, line_avoidance hf y,
    line_avoidance hf (x+w n), line_avoidance hf (y+w n)] with z hx hy hx' hy'
  let h (j i) := ang (horizontal f (part n m y j)) (part n m x i) (part n m x (i+1)) z
  let v (i j) := ang (vertical f (part n m x i)) (part n m y j) (part n m y (j+1)) z
  have haux := around_grid m h v
  have hc (i j) : cellAngle f (part n m x i) (part n m y j) (w (n*m)) z =
      h j i + v (i+1) j - h (j+1) i - v i j := by
    simp only [cellAngle, cellSum, h, v, part_step]
  unfold pieces
  simp_rw [hc]
  rw [haux]
  simp only [h, v, part_zero, part_end hn hm]
  rw [angle_parts (horizontal_lipschitz hf y) hn hm x hy.1,
    angle_parts (vertical_lipschitz hf (x+w n)) hn hm y hx'.2,
    angle_parts (horizontal_lipschitz hf (y+w n)) hn hm x hy'.1,
    angle_parts (vertical_lipschitz hf x) hn hm y hx.2]
  rfl

/-- The defect compares fine and coarse labels on each fine square. -/
def defect (n m : ℕ) (U : Set T) (f : ℝ × ℝ → ℂ) (x y u v : ℝ) (z : ℂ) :=
  (mark U u v - mark U x y) * cellAngle f u v (w (n*m)) z

theorem turn_refine (hf : LipschitzWith L f) (hn : 0 < n) (hm : 0 < m) (U : Set T) :
    ∀ᵐ z : ℂ, turn (n*m) U f z - turn n U f z =
      total n (fun x y => pieces n m x y (fun u v => defect n m U f x y u v z)) := by
  have h : ∀ᵐ z : ℂ, ∀ i j, cellAngle f (coord n i) (coord n j) (w n) z =
      pieces n m (coord n i) (coord n j) (fun u v => cellAngle f u v (w (n*m)) z) :=
    ae_all_iff.mpr fun i => ae_all_iff.mpr fun j => cellAngle_refine hf hn hm _ _
  filter_upwards [h] with z hz
  unfold turn fill
  rw [total_refine hn hm]
  simp only [total, hz, pieces, defect, sub_mul, sum_sub_distrib, mul_sum]

end L292.Grid
