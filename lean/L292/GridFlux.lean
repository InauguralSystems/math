import L292.Edge
import Mathlib.Analysis.Normed.Group.AddCircle
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! # Summing oriented edges on a periodic grid

A cell is selected by its lower left corner. Every edge between cells
with equal labels cancels. All remaining edges are close to the frontier.
-/

noncomputable section
open Set Filter Topology
namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

def w (n : ℕ) : ℝ := 1 / (n : ℝ)
def coord (n i : ℕ) : ℝ := (i : ℝ) * w n
def point (x y : ℝ) : T := (x, y)

open Classical in
def mark (U : Set T) (x y : ℝ) : ℝ := if point x y ∈ U then 1 else 0

def total (n : ℕ) (f : ℝ → ℝ → ℝ) : ℝ :=
  ∑ i ∈ Finset.range n, ∑ j ∈ Finset.range n, f (coord n i) (coord n j)

def fill (n : ℕ) (U : Set T) (f : ℝ → ℝ → ℝ) : ℝ :=
  total n (fun x y => mark U x y * f x y)

def flux (n : ℕ) (U : Set T) (h v : ℝ → ℝ → ℝ → ℝ) : ℝ :=
  fill n U (fun x y => cellSum h v x y (w n))

def turn (n : ℕ) (U : Set T) (f : ℝ × ℝ → ℂ) (z : ℂ) : ℝ :=
  fill n U (fun x y => cellAngle f x y (w n) z)

def periodic (e : ℝ → ℝ → ℝ → ℝ) : Prop :=
  ∀ x a b : ℝ, e (x + 1) a b = e x a b

variable {n : ℕ}

theorem w_pos (hn : 0 < n) : 0 < w n := by unfold w; positivity

theorem w_zero : Tendsto w atTop (𝓝 0) := tendsto_one_div_atTop_nhds_zero_nat

theorem coord_succ (n i : ℕ) : coord n (i+1) = coord n i + w n := by
  simp [coord, add_mul]

@[simp] theorem coord_zero (n : ℕ) : coord n 0 = 0 := by simp [coord]

theorem coord_self (hn : 0 < n) : coord n n = 1 := by
  unfold coord w
  field_simp

@[simp] theorem point_add_fst (x y : ℝ) : point (x+1) y = point x y := by
  simp [point]

@[simp] theorem point_add_snd (x y : ℝ) : point x (y+1) = point x y := by
  simp [point]

theorem shift (hn : 0 < n) (f : ℝ → ℝ) (he : f 1 = f 0) :
    ∑ i ∈ Finset.range n, f (coord n i + w n) =
      ∑ i ∈ Finset.range n, f (coord n i) := by
  apply sub_eq_zero.mp
  rw [← Finset.sum_sub_distrib]
  simp_rw [← coord_succ]
  simpa only [coord_self hn, coord_zero, he, sub_self] using
    Finset.sum_range_sub (fun i => f (coord n i)) n

theorem mark_congr {U : Set T} {x y a b : ℝ} (h : point x y = point a b) :
    mark U x y = mark U a b := by
  unfold mark
  split <;> split <;> first | rfl | grind

/-- Periodic summation by parts on both axes. -/
theorem flux_eq (hn : 0 < n) (U : Set T) {h v : ℝ → ℝ → ℝ → ℝ}
    (hh : periodic h) (hv : periodic v) :
    flux n U h v = total n (fun x y =>
      (mark U x y - mark U x (y-w n)) * h y x (x+w n) +
      (mark U (x-w n) y - mark U x y) * v x y (y+w n)) := by
  have horiz : total n (fun x y => mark U x y * h (y+w n) x (x+w n)) =
      total n (fun x y => mark U x (y-w n) * h y x (x+w n)) := by
    apply Finset.sum_congr rfl
    intro i _
    let x := coord n i
    have he := shift hn (fun y => mark U x (y-w n) * h y x (x+w n)) (by
      rw [show (1:ℝ) - w n = 0 - w n + 1 by ring]
      rw [mark_congr (point_add_snd _ _), show h 1 x (x+w n) = h 0 x (x+w n) by
        simpa using hh 0 x (x+w n)])
    simpa only [add_sub_cancel_right] using he
  have vert : total n (fun x y => mark U x y * v (x+w n) y (y+w n)) =
      total n (fun x y => mark U (x-w n) y * v x y (y+w n)) := by
    have he := shift hn (fun x => ∑ j ∈ Finset.range n,
        mark U (x-w n) (coord n j) * v x (coord n j) (coord n j+w n)) (by
      rw [show (1:ℝ) - w n = 0 - w n + 1 by ring]
      apply Finset.sum_congr rfl
      intro j _
      rw [mark_congr (point_add_fst _ _), show v 1 (coord n j) (coord n j+w n) =
          v 0 (coord n j) (coord n j+w n) by simpa using hv 0 (coord n j) (coord n j+w n)])
    simpa only [total, add_sub_cancel_right] using he
  unfold total at horiz vert
  simp only [flux, fill, total, cellSum, mul_sub, mul_add, sub_mul,
    Finset.sum_sub_distrib, Finset.sum_add_distrib, horiz, vert]
  ring

end L292.Grid
