import PairedCuts.Bounds
import Mathlib.Analysis.SpecialFunctions.Pow.Real

set_option autoImplicit false

namespace PairedCuts

variable {b c d ν : ℝ}

/-- The radius box gives b³ < c. The identity
3(1−t) − (1−t³) = (t+2)(1−t)², with t=b^ν, then gives the comparison
for every positive real exponent. -/
private theorem compare_powers (box : RadiusBox b c d) (hn : 0 < ν) :
    1 - c^ν < 3 * (1 - b^ν) := by
  have hb : 0 < b := by linarith only [box.b_lo]
  have cube : b^3 < c := by
    linarith only [pow_le_pow_left₀ hb.le box.b_hi 3, box.c_lo]
  have small : (b^ν)^3 < c^ν := by
    rw [Real.rpow_pow_comm hb.le]
    exact Real.rpow_lt_rpow (pow_nonneg hb.le _) cube hn
  have ht : 0 ≤ b^ν + 2 := by linarith only [Real.rpow_nonneg hb.le ν]
  linarith only [small, mul_nonneg ht (sq_nonneg (1 - b^ν))]

/-- A quantitative version of U > V > 0 in §7, at every real ν > 0.
The last two conclusions supply an explicit positive lower bound for the
defect magnitude when both drift coefficients are −1. -/
theorem power_separation (box : RadiusBox b c d)
    (par : 1 + c^2 = b^2 + d^2) (hn : 0 < ν) :
    let U := 1 - d^(2 + ν)
    let V := b^(2 + ν) - c^(2 + ν)
    let gap := d^2 * (1 - d^ν) + (b^2 - 3 * c^2) * (1 - b^ν)
    0 < V ∧ V < U ∧ 0 < gap ∧ gap < U - V := by
  dsimp
  have hb : 0 < b := by linarith only [box.b_lo]
  have hc : 0 < c := by linarith only [box.c_lo]
  have hd : 0 < d := by linarith only [box.d_lo]
  have vp := Real.rpow_lt_rpow hc.le (show c < b by linarith only [box.b_lo, box.c_hi])
    (show 0 < 2 + ν by linarith only [hn])
  have bc : 0 < b^2 - 3 * c^2 := by
    linarith only [pow_le_pow_left₀ (by norm_num) box.b_lo 2,
      pow_le_pow_left₀ hc.le box.c_hi 2]
  have bp := Real.rpow_lt_one hb.le (by linarith only [box.b_hi]) hn
  have dp := Real.rpow_lt_one hd.le (by linarith only [box.d_hi]) hn
  have gp := add_pos (mul_pos (pow_pos hd 2) (sub_pos.mpr dp))
    (mul_pos bc (sub_pos.mpr bp))
  refine ⟨sub_pos.mpr vp, ?_, gp, ?_⟩
  all_goals
    rw [Real.rpow_add hb, Real.rpow_add hc, Real.rpow_add hd,
      Real.rpow_two b, Real.rpow_two c, Real.rpow_two d]
    linarith only [par, gp, mul_lt_mul_of_pos_left (compare_powers box hn) (pow_pos hc 2)]

end PairedCuts
