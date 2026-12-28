import L292.LiftChain
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.MeasureTheory.Integral.Lebesgue.Markov
import Mathlib.MeasureTheory.Integral.Lebesgue.Add
import Mathlib.Tactic.FieldSimp

/-!
# Linear packing along small scales for almost all levels

The parameter torus has a grid with `N²` cells of diameter at most `1/N`.
To each cell assign the interval of radius `K/N` about the value at its
center. This interval covers the range on the cell. Count the intervals
covering each level and divide by `N`. This function has integral `2K`,
so Fatou's lemma yields a finite liminf almost everywhere.
-/

noncomputable section

open scoped ENNReal
open MeasureTheory Set Filter

namespace L292

local notation "𝕋" => UnitAddCircle

namespace Grid

variable {N : ℕ} {r : 𝕋 × 𝕋 → ℝ} {K s : ℝ}

private def center (i : Fin N) : ℝ := ((i.val : ℝ) + 1 / 2) / N

private theorem near_center (hN : 0 < N) {a : ℝ} (ha : a ∈ Ico (0 : ℝ) 1) :
    ∃ i : Fin N, |a - center i| ≤ (1 / (N : ℝ)) / 2 := by
  have h : (0 : ℝ) < N := by exact_mod_cast hN
  have hn := mul_nonneg ha.1 h.le
  have hl := Nat.floor_le hn
  have hu := Nat.lt_floor_add_one (a * N)
  have hi : ⌊a * N⌋₊ < N :=
    (Nat.floor_lt hn).mpr (by simpa using mul_lt_mul_of_pos_right ha.2 h)
  refine ⟨⟨_, hi⟩, ?_⟩
  simp only [center, abs_le]
  generalize ⌊a * N⌋₊ = k at hl hu ⊢
  constructor <;> field_simp <;> linarith

private def point (i : Fin N × Fin N) : 𝕋 × 𝕋 := (center i.1, center i.2)

private def band (r : 𝕋 × 𝕋 → ℝ) (K : ℝ) (i : Fin N × Fin N) : Set ℝ :=
  Icc (r (point i) - K / N) (r (point i) + K / N)

private theorem coe_dist_le (x y : ℝ) : dist (x : 𝕋) (y : 𝕋) ≤ |x - y| := by
  rw [dist_eq_norm, ← AddCircle.coe_sub, ← Real.norm_eq_abs]
  exact QuotientAddGroup.norm_mk_le_norm

private theorem cell_exists (hN : 0 < N) (hK : 0 ≤ K)
    (hr : ∀ a b c d : ℝ, |r (a, b) - r (c, d)| ≤ K * (|a - c| + |b - d|))
    (p : 𝕋 × 𝕋) :
    ∃ i : Fin N × Fin N, dist p (point i) ≤ (1 / (N : ℝ)) / 2 ∧ r p ∈ band r K i := by
  obtain ⟨a, ha, ha'⟩ := AddCircle.eq_coe_Ico p.1
  obtain ⟨b, hb, hb'⟩ := AddCircle.eq_coe_Ico p.2
  obtain ⟨i, hi⟩ := near_center hN ha
  obtain ⟨j, hj⟩ := near_center hN hb
  rw [show p = (p.1, p.2) from rfl, ← ha', ← hb']
  refine ⟨(i, j), ?_, ?_⟩
  · rw [Prod.dist_eq]
    exact max_le ((coe_dist_le _ _).trans hi) ((coe_dist_le _ _).trans hj)
  · have h : |r (a, b) - r (center i, center j)| ≤ K / N := by
      refine (hr _ _ _ _).trans ?_
      rw [div_eq_mul_one_div K]
      exact mul_le_mul_of_nonneg_left (by linarith) hK
    rw [abs_le] at h
    simp only [band, point, mem_Icc]
    constructor <;> linarith

/-- The number of bands containing `s`, weighted by the mesh. -/
private def cost (r : 𝕋 × 𝕋 → ℝ) (K : ℝ) (N : ℕ) (s : ℝ) : ℝ≥0∞ :=
  ∑ i : Fin N × Fin N, (band r K i).indicator (fun _ => ENNReal.ofReal (1 / (N : ℝ))) s

private theorem cost_measurable (r : 𝕋 × 𝕋 → ℝ) (K : ℝ) (N : ℕ) :
    Measurable (cost r K N) :=
  Finset.measurable_fun_sum _ fun _ _ => measurable_const.indicator measurableSet_Icc

private theorem integral_cost (r : 𝕋 × 𝕋 → ℝ) (hN : 0 < N) :
    ∫⁻ s, cost r K N s = ENNReal.ofReal (2 * K) := by
  have hn : (0 : ℝ) < N := by exact_mod_cast hN
  unfold cost
  rw [lintegral_finsetSum _ (f := fun i : Fin N × Fin N =>
    (band r K i).indicator (fun _ => ENNReal.ofReal (1 / (N : ℝ))))
    (fun _ _ => measurable_const.indicator measurableSet_Icc)]
  have term (i : Fin N × Fin N) :
      ∫⁻ s, (band r K i).indicator (fun _ => ENNReal.ofReal (1 / (N : ℝ))) s =
        ENNReal.ofReal ((1 / (N : ℝ)) * (2 * K / N)) := by
    rw [band, lintegral_indicator_const measurableSet_Icc, Real.volume_Icc,
      ← ENNReal.ofReal_mul (by positivity : (0 : ℝ) ≤ 1 / N)]
    congr 2
    ring
  simp_rw [term]
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_prod, Fintype.card_fin, nsmul_eq_mul,
    ← ENNReal.ofReal_natCast, ← ENNReal.ofReal_mul (by positivity)]
  congr 1
  push_cast
  field_simp

private theorem ae_frequently_bounded (r : 𝕋 × 𝕋 → ℝ) :
    ∀ᵐ s : ℝ ∂volume, ∃ B : ℝ, 0 ≤ B ∧ ∃ᶠ N in atTop, cost r K N s < ENNReal.ofReal B := by
  have hmeas := cost_measurable r K
  have hf : (∫⁻ s, liminf (fun N => cost r K N s) atTop) < ∞ := by
    refine (lintegral_liminf_le hmeas).trans_lt ?_
    refine lt_of_le_of_lt ?_ (ENNReal.ofReal_lt_top (r := 2 * K))
    apply liminf_le_of_frequently_le'
    apply Eventually.frequently
    filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
    exact (integral_cost r (K := K) hN).le
  filter_upwards [ae_lt_top (Measurable.liminf hmeas) hf.ne] with s hs
  obtain ⟨B, hB, hB'⟩ := exists_between hs
  refine ⟨B.toReal, ENNReal.toReal_nonneg, ?_⟩
  rw [ENNReal.ofReal_toReal hB'.ne]
  exact frequently_lt_of_liminf_lt (h := hB)

/-- Assign separated points to distinct cells whose bands contain the
level, so the scaled count bounds the size of the packing times the mesh. -/
private theorem packing_le_cost (hN : 0 < N) (hK : 0 ≤ K)
    (hr : ∀ a b c d : ℝ, |r (a, b) - r (c, d)| ≤ K * (|a - c| + |b - d|))
    (n : ℕ) (x : ℕ → {p // r p = s})
    (hsep : ∀ i j : ℕ, i < j → j < n → 1 / (N : ℝ) < dist (x i) (x j)) :
    ENNReal.ofReal (n * (1 / (N : ℝ))) ≤ cost r K N s := by
  classical
  choose c hd hm using fun j => cell_exists hN hK hr (x j).val
  let cells : Finset (Fin N × Fin N) := Finset.univ.filter fun i => s ∈ band r K i
  have hs (i j : ℕ) (hij : i < j) (hj : j < n) (he : c i = c j) : False := by
    have h := dist_triangle_right (x i).val (x j).val (point (c j))
    have hi := hd i
    rw [he] at hi
    apply (not_le.mpr (hsep i j hij hj))
    exact h.trans ((add_le_add hi (hd j)).trans (by linarith))
  have hn : n ≤ cells.card := by
    rw [← Finset.card_range n]
    apply Finset.card_le_card_of_injOn c
    · intro j _
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simpa only [(x j).property] using hm j⟩
    · intro i hi j hj he
      by_contra hne
      rcases lt_or_gt_of_ne hne with hij | hji
      · exact hs i j hij (Finset.mem_range.mp hj) he
      · exact hs j i hji (Finset.mem_range.mp hi) he.symm
  have heq : cost r K N s = ∑ _i ∈ cells, ENNReal.ofReal (1 / (N : ℝ)) := by
    unfold cost cells
    rw [Finset.sum_filter]
    simp only [indicator_apply]
  rw [heq, Finset.sum_const, nsmul_eq_mul,
    ← ENNReal.ofReal_natCast, ← ENNReal.ofReal_mul (by positivity)]
  exact ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_right (by exact_mod_cast hn) (by positivity))

end Grid

/-- Almost every level of a Lipschitz function in lifted torus coordinates
satisfies a linear packing bound at arbitrarily small scales. -/
theorem ae_level_packing (r : 𝕋 × 𝕋 → ℝ) {K : ℝ} (hK : 0 ≤ K)
    (hr : ∀ a b c d : ℝ, |r (a, b) - r (c, d)| ≤ K * (|a - c| + |b - d|)) :
    ∀ᵐ s : ℝ ∂volume, FinePacking {p // r p = s} := by
  filter_upwards [Grid.ae_frequently_bounded r (K := K)] with s hs
  obtain ⟨B, hB, hfreq⟩ := hs
  refine ⟨B, hB, fun ε hε => ?_⟩
  obtain ⟨N, hcost, hN, hε'⟩ := (hfreq.and_eventually
    ((eventually_gt_atTop (0 : ℕ)).and
      (tendsto_one_div_atTop_nhds_zero_nat.eventually_le_const hε))).exists
  refine ⟨1 / (N : ℝ), by positivity, hε', fun n x hsep => ?_⟩
  exact (ENNReal.ofReal_le_ofReal_iff hB).mp
    ((Grid.packing_le_cost hN hK hr n x hsep).trans hcost.le)

end L292

/-- info: 'L292.ae_level_packing' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.ae_level_packing
