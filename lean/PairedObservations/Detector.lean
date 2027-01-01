import Mathlib.Analysis.SpecificLimits.Basic

/-!
# Detector limits along different paths

Write `P n m` for the detection probability along a sequence of decreasing
positive Planck parameters indexed by `n` and expanding windows indexed by
`m`. The three limits are hypotheses. The choice of diagonal need not be
effective.
-/

set_option autoImplicit false

open Filter Topology

namespace PairedObservations

/-- Select a strictly increasing inner index on each row, with an error
tending to zero. No uniform rate of convergence of rows is assumed. -/
private theorem select_diagonal {P : ℕ → ℕ → ℝ} {a : ℕ → ℝ} {s : ℝ}
    (rows : ∀ n, Tendsto (P n) atTop (𝓝 (a n)))
    (outer : Tendsto a atTop (𝓝 s)) :
    ∃ f : ℕ → ℕ, StrictMono f ∧ Tendsto (fun n => P n (f n)) atTop (𝓝 s) := by
  choose cutoff hcut using fun n =>
    Metric.tendsto_atTop.mp (rows n) _ (Nat.one_div_pos_of_nat (n := n))
  let f : ℕ → ℕ := Nat.rec (cutoff 0) (fun n prev => max (cutoff (n+1)) (prev+1))
  have hlarge : ∀ n, cutoff n ≤ f n := by
    rintro (_ | n)
    · exact le_rfl
    · exact le_max_left _ _
  have hmono : StrictMono f := strictMono_nat_of_lt_succ fun n =>
    (Nat.lt_succ_self (f n)).trans_le (le_max_right _ _)
  refine ⟨f, hmono, outer.congr_dist ?_⟩
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds
    tendsto_one_div_add_atTop_nhds_zero_nat (fun _ => dist_nonneg) ?_
  intro n
  exact (dist_comm _ _).trans_le (hcut n (f n) (hlarge n)).le

/-- Both iterated values are attained as limits along paths on which both
indices strictly increase. The two paths may require different rates. -/
theorem detector_diagonals {P : ℕ → ℕ → ℝ} {a : ℕ → ℝ} {s : ℝ}
    (fixedParameter : ∀ n, Tendsto (P n) atTop (𝓝 1))
    (fixedWindow : ∀ m, Tendsto (fun n => P n m) atTop (𝓝 (a m)))
    (survival : Tendsto a atTop (𝓝 s)) :
    ∃ f g : ℕ → ℕ, StrictMono f ∧ StrictMono g ∧
      Tendsto (fun n => P n (f n)) atTop (𝓝 1) ∧
      Tendsto (fun m => P (g m) m) atTop (𝓝 s) := by
  obtain ⟨f, hf, h1⟩ := select_diagonal (a := fun _ => 1) fixedParameter tendsto_const_nhds
  obtain ⟨g, hg, hs⟩ := select_diagonal (P := fun m n => P n m) fixedWindow survival
  exact ⟨f, g, hf, hg, h1, hs⟩

/-- With positive escape probability the joint limit does not exist. -/
theorem no_joint_detector_limit {P : ℕ → ℕ → ℝ} {a : ℕ → ℝ} {s : ℝ}
    (fixedParameter : ∀ n, Tendsto (P n) atTop (𝓝 1))
    (fixedWindow : ∀ m, Tendsto (fun n => P n m) atTop (𝓝 (a m)))
    (survival : Tendsto a atTop (𝓝 s)) (loss : s < 1) :
    ¬ ∃ z : ℝ, Tendsto (fun p : ℕ × ℕ => P p.1 p.2) atTop (𝓝 z) := by
  rintro ⟨z, hz⟩
  obtain ⟨f, g, hf, hg, h1, hs⟩ := detector_diagonals fixedParameter fixedWindow survival
  rw [← prod_atTop_atTop_eq] at hz
  have one : 1 = z := tendsto_nhds_unique h1 (hz.comp (tendsto_id.prodMk hf.tendsto_atTop))
  have surv : s = z := tendsto_nhds_unique hs (hz.comp (hg.tendsto_atTop.prodMk tendsto_id))
  exact loss.ne (surv.trans one.symm)

/-- A window selector with a certified tail error and rational approximations
to each window yield rational approximations to survival. Request one extra
bit from each input. This is an error bound, with no computability premises. -/
theorem detector_survival_approximation {a : ℕ → ℝ} {s : ℝ}
    (window : ℕ → ℕ) (estimate : ℕ → ℕ → ℚ)
    (tail : ∀ k, dist (a (window k)) s ≤ (1 / 2 : ℝ) ^ k)
    (accuracy : ∀ m k, dist (estimate m k : ℝ) (a m) ≤ (1 / 2 : ℝ) ^ k)
    (k : ℕ) :
    dist (estimate (window (k + 1)) (k + 1) : ℝ) s ≤ (1 / 2 : ℝ) ^ k := by
  refine (dist_triangle _ (a (window (k + 1))) _).trans ?_
  refine (add_le_add (accuracy _ _) (tail _)).trans ?_
  rw [pow_succ, ← div_eq_mul_one_div, add_halves]

end PairedObservations
