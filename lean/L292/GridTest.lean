import L292.GridStripLift

/-! # A class with a nonzero winding on the grid

The lower and upper horizontal edges have different increments only
where the square crosses one of the two heights. Within the strip U
contains one end and misses the other. For a fine grid the only
surviving increments therefore sum to one complete turn.
-/

open Set Filter Topology Metric
open scoped Real

namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

namespace Strip

variable {U K : Set T} (c : Strip U K)

private theorem lift_distance {x d : ℝ} (hd : d < c.d) (hd' : 0 ≤ d) (hx : x ∈ Icc 0 1)
    (hx' : x+d ∈ Icc 0 1) (hne : c.lift (x+d) ≠ c.lift x) :
    dist x c.a < 3*c.d := by
  rw [c.lift_on hx', c.lift_on hx] at hne
  have h₁ : c.a - c.d < x+d := lt_of_not_ge (fun h =>
    hne ((c.ramp_left h).trans (c.ramp_left (by linarith [c.hd])).symm))
  have h₂ : x < c.a+c.d := lt_of_not_ge (fun h =>
    hne ((c.ramp_right (by linarith [c.hd])).trans (c.ramp_right h).symm))
  rw [Real.dist_eq, abs_lt]
  constructor <;> linarith [c.hd]

private theorem step_distance {y z d : ℝ} (hd : d < c.d) (hd' : 0 ≤ d)
    (hne : step z y ≠ step z (y+d)) : dist y z < 3*c.d := by
  have h₁ : y < z := lt_of_not_ge (fun h =>
    hne (by simp [step, not_lt.mpr h, not_lt.mpr (by linarith : z ≤ y+d)]))
  have h₂ : z ≤ y+d := le_of_not_gt (fun h => hne (by simp [step, h₁, h]))
  rw [Real.dist_eq, abs_lt]
  constructor <;> linarith [c.hd]

private theorem marked {x y d : ℝ} (hd : d < c.d) (hd' : 0 ≤ d)
    (hx : x ∈ Icc 0 1) (hx' : x+d ∈ Icc 0 1) (hy : y ∈ Icc 0 1) (hy' : y+d ∈ Icc 0 1) :
    mark U x y * cellSum c.horiz (fun _ _ _ => 0) x y d =
      2 * π * (c.lift (x+d) - c.lift x) * (step c.b y - step c.b (y+d)) := by
  by_cases he : c.lift (x+d) = c.lift x
  · simp [cellSum, horiz, he]
  have hdx := c.lift_distance hd hd' hx hx' he
  have ha : mark U x y * (step c.a y - step c.a (y+d)) = 0 := by
    by_cases h : step c.a y = step c.a (y+d)
    · rw [h, sub_self, mul_zero]
    have hball : point x y ∈ ball (point c.a c.a) (3*c.d) :=
      mem_ball.mpr ((point_dist _ _ _ _).trans_lt (max_lt hdx (c.step_distance hd hd' h)))
    have hnot : point x y ∉ U := fun hm => c.low hball (Or.inl (subset_closure hm))
    simp [mark, hnot]
  have hb : mark U x y * (step c.b y - step c.b (y+d)) =
      step c.b y - step c.b (y+d) := by
    by_cases h : step c.b y = step c.b (y+d)
    · rw [h, sub_self, mul_zero]
    have hball : point x y ∈ ball (point c.a c.b) (3*c.d) :=
      mem_ball.mpr ((point_dist _ _ _ _).trans_lt (max_lt hdx (c.step_distance hd hd' h)))
    simp [mark, (c.high hball).1]
  simp only [cellSum, horiz, c.flag_on hy, c.flag_on hy', add_zero, sub_zero]
  calc
    _ = 2 * π * (c.lift (x+d) - c.lift x) *
        (mark U x y * (step c.b y - step c.b (y+d)) -
          mark U x y * (step c.a y - step c.a (y+d))) := by ring
    _ = _ := by rw [ha, hb, sub_zero]

private theorem summed_difference {n : ℕ} (hn : 0 < n) (f : ℝ → ℝ) :
    ∑ i ∈ Finset.range n, (f (coord n i + w n) - f (coord n i)) = f 1 - f 0 := by
  simp_rw [← coord_succ]
  simpa only [coord_self hn, coord_zero] using Finset.sum_range_sub (fun i => f (coord n i)) n

/-- The selected horizontal increments sum to a full turn. -/
theorem flux_turn {n : ℕ} (hn : 0 < n) (hd : w n < c.d) :
    flux n U c.horiz (fun _ _ _ => 0) = 2 * π := by
  have hbound (i : ℕ) (hi : i ≤ n) : coord n i ∈ Icc 0 1 := by
    have he : coord n i ≤ coord n n :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast hi) (w_pos hn).le
    exact ⟨mul_nonneg (by positivity) (w_pos hn).le, he.trans (coord_self hn).le⟩
  have hbound' (i : ℕ) (hi : i ∈ Finset.range n) : coord n i + w n ∈ Icc 0 1 := by
    rw [← coord_succ]
    exact hbound (i+1) (Finset.mem_range.mp hi)
  have hb : ∑ j ∈ Finset.range n, (step c.b (coord n j) - step c.b (coord n j + w n)) = 1 := by
    have h := summed_difference hn (fun t => -step c.b t)
    simpa only [neg_sub_neg, step, ite_eq_right (not_lt.mpr c.hb.2.le),
      ite_eq_left c.hb.1, sub_zero] using h
  have hl : c.lift 1 - c.lift 0 = 1 := by
    rw [c.lift_on (by simp : (1:ℝ) ∈ Icc 0 1), c.lift_on (by simp : (0:ℝ) ∈ Icc 0 1),
      c.ramp_right c.right.le, c.ramp_left c.left.le, sub_zero]
  unfold flux fill total
  calc
    _ = ∑ i ∈ Finset.range n, 2 * π * (c.lift (coord n i + w n) - c.lift (coord n i)) := by
      refine Finset.sum_congr rfl fun i hi => ?_
      conv_rhs => rw [← mul_one (2 * π * _), ← hb, Finset.mul_sum]
      exact Finset.sum_congr rfl fun j hj =>
        c.marked hd (w_pos hn).le (hbound i (Finset.mem_range.mp hi).le) (hbound' i hi)
          (hbound j (Finset.mem_range.mp hj).le) (hbound' j hj)
    _ = _ := by rw [← Finset.mul_sum, summed_difference hn, hl, mul_one]

end Strip

/-- A nonvanishing map continuous at K whose grid increments along the
boundary of U have nonzero total for every sufficiently fine grid. -/
theorem test_map {U K : Set T} (hu : IsOpen U) (hne : U.Nonempty)
    (_hsub : frontier U ⊆ K) (hk : IsClosed K) (hdis : Disjoint U K)
    (hd : Disjoint (closure U ∪ K) (diagonal 𝕋)) :
    ∃ (f : T → ℂ) (h v : ℝ → ℝ → ℝ → ℝ), (∀ p ∈ K, ContinuousAt f p) ∧
      (∀ p, f p ≠ 0) ∧ ∀ᶠ n in atTop, Realizes U n f h v ∧ flux n U h v ≠ 0 := by
  obtain ⟨c⟩ := Strip.exists_strip hu hne hk hdis hd
  refine ⟨c.test, c.horiz, fun _ _ _ => 0, c.test_cont, fun _ => Complex.exp_ne_zero _, ?_⟩
  filter_upwards [eventually_gt_atTop (0 : ℕ), w_zero.eventually_lt_const c.hd] with n hn hw
  exact ⟨c.realizes hn hw, by rw [c.flux_turn hn hw]; positivity⟩

end L292.Grid

/-- info: 'L292.Grid.test_map' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.Grid.test_map
