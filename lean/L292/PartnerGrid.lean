import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.MeasureTheory.Integral.Lebesgue.Markov
import Mathlib.MeasureTheory.Integral.Lebesgue.Add
import Mathlib.Topology.MetricSpace.Lipschitz
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-!
# Finite fibers for one-dimensional Lipschitz graphs

The one-dimensional version of the grid argument in `GridPacking`.
Cover a unit interval with N cells. The number of cell images meeting a
given level is bounded by a measurable count with integral at most 2K.
Fatou yields finite liminf, and any finite number of distinct points in
one fiber eventually occupy distinct cells.
-/

noncomputable section

open scoped ENNReal NNReal
open MeasureTheory Set Filter

namespace L292.Partner

variable {N : ℕ} {f : ℝ → ℝ} {K : ℝ≥0} {q a : ℝ}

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

private def band (f : ℝ → ℝ) (K : ℝ≥0) (q : ℝ) (i : Fin N) : Set ℝ :=
  Icc (f (q + center i) - K / N) (f (q + center i) + K / N)

private theorem cell_exists (hf : LipschitzWith K f) (hN : 0 < N)
    {x : ℝ} (hx : x ∈ Ico q (q + 1)) :
    ∃ i : Fin N, dist x (q + center i) ≤ (1 / (N : ℝ)) / 2 ∧ f x ∈ band f K q i := by
  obtain ⟨i, hi⟩ := near_center hN (a := x - q) ⟨sub_nonneg.mpr hx.1, by linarith [hx.2]⟩
  rw [sub_sub, ← Real.dist_eq] at hi
  refine ⟨i, hi, ?_⟩
  have h : |f x - f (q + center i)| ≤ K / N := by
    rw [← Real.dist_eq]
    refine (hf.dist_le_mul x _).trans ?_
    rw [div_eq_mul_one_div (K : ℝ)]
    exact mul_le_mul_of_nonneg_left (by linarith [dist_nonneg (x := x) (y := q + center i)]) K.2
  rw [abs_le] at h
  simp only [band, mem_Icc]
  constructor <;> linarith

private def count (f : ℝ → ℝ) (K : ℝ≥0) (q : ℝ) (N : ℕ) (a : ℝ) : ℝ≥0∞ :=
  ∑ i : Fin N, (band f K q i).indicator (fun _ => 1) a

private theorem measurable_count (f : ℝ → ℝ) (K : ℝ≥0) (q : ℝ) (N : ℕ) :
    Measurable (count f K q N) :=
  Finset.measurable_fun_sum _ fun _ _ => measurable_const.indicator measurableSet_Icc

private theorem integral_count (f : ℝ → ℝ) (K : ℝ≥0) (q : ℝ) (hN : 0 < N) :
    ∫⁻ a, count f K q N a = ENNReal.ofReal (2 * K) := by
  have hn : (0 : ℝ) < N := by exact_mod_cast hN
  unfold count
  rw [lintegral_finsetSum _ (f := fun i : Fin N =>
    (band f K q i).indicator (fun _ => (1 : ℝ≥0∞)))
    (fun _ _ => measurable_const.indicator measurableSet_Icc)]
  have term (i : Fin N) :
      ∫⁻ a, (band f K q i).indicator (fun _ => (1 : ℝ≥0∞)) a =
        ENNReal.ofReal (2 * (K : ℝ) / N) := by
    rw [band, lintegral_indicator_const measurableSet_Icc, Real.volume_Icc, one_mul]
    congr 1
    ring
  simp_rw [term]
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    ← ENNReal.ofReal_natCast, ← ENNReal.ofReal_mul (by positivity)]
  congr 1
  field_simp

private theorem ae_frequently_bounded (f : ℝ → ℝ) (K : ℝ≥0) (q : ℝ) :
    ∀ᵐ a : ℝ ∂volume, ∃ B : ℝ, ∃ᶠ N in atTop, count f K q N a < ENNReal.ofReal B := by
  have hmeas := measurable_count f K q
  have hf : (∫⁻ a, liminf (fun N => count f K q N a) atTop) < ∞ := by
    refine (lintegral_liminf_le hmeas).trans_lt ?_
    refine lt_of_le_of_lt ?_ (ENNReal.ofReal_lt_top (r := 2 * K))
    apply liminf_le_of_frequently_le'
    apply Eventually.frequently
    filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
    exact (integral_count f K q hN).le
  filter_upwards [ae_lt_top (Measurable.liminf hmeas) hf.ne] with a ha
  obtain ⟨B, hB, hB'⟩ := exists_between ha
  refine ⟨B.toReal, ?_⟩
  rw [ENNReal.ofReal_toReal hB'.ne]
  exact frequently_lt_of_liminf_lt (h := hB)

private theorem eventually_card_le_count (hf : LipschitzWith K f) (t : Finset ℝ)
    (ht : (t : Set ℝ) ⊆ {b | b ∈ Ico q (q + 1) ∧ f b = a}) :
    ∀ᶠ N in atTop, ENNReal.ofReal t.card ≤ count f K q N a := by
  classical
  have hsep : ∀ᶠ N : ℕ in atTop, ∀ i j : t, i ≠ j → 1 / (N : ℝ) < dist i.val j.val := by
    refine eventually_all.mpr fun i => eventually_all.mpr fun j => ?_
    by_cases hij : i = j
    · exact Eventually.of_forall fun _ h => (h hij).elim
    have hd := dist_pos.mpr (mt Subtype.ext hij)
    filter_upwards [tendsto_one_div_atTop_nhds_zero_nat.eventually_lt_const hd] with N hN
    exact fun _ => hN
  filter_upwards [hsep, eventually_gt_atTop (0 : ℕ)] with N hs hN
  choose c hd hm using fun i : t => cell_exists hf hN (ht i.property).1
  let cells : Finset (Fin N) := Finset.univ.filter fun i => a ∈ band f K q i
  have hi (i : t) : c i ∈ cells := by
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
    rw [← (ht i.property).2]
    exact hm i
  have hinj : Function.Injective (fun i : t => (⟨c i, hi i⟩ : cells)) := by
    intro i j he
    have h : c i = c j := congrArg Subtype.val he
    have hi' := hd i
    rw [h] at hi'
    by_contra hij
    apply not_le.mpr (hs i j hij)
    exact (dist_triangle_right i.val j.val (q + center (c j))).trans
      ((add_le_add hi' (hd j)).trans (by linarith))
  have hcard : t.card ≤ cells.card := by simpa using Fintype.card_le_of_injective _ hinj
  have heq : count f K q N a = ∑ _i ∈ cells, (1 : ℝ≥0∞) := by
    unfold count cells
    rw [Finset.sum_filter]
    simp only [indicator_apply]
  rw [heq, Finset.sum_const, nsmul_eq_mul, mul_one, ← ENNReal.ofReal_natCast]
  exact ENNReal.ofReal_le_ofReal (by exact_mod_cast hcard)

private theorem ae_finite_fiber (hf : LipschitzWith K f) (q : ℝ) :
    ∀ᵐ a : ℝ ∂volume, {b | b ∈ Ico q (q + 1) ∧ f b = a}.Finite := by
  filter_upwards [ae_frequently_bounded f K q] with a ha
  obtain ⟨B, hfreq⟩ := ha
  obtain ⟨n, hn⟩ := exists_nat_gt B
  by_contra hinf
  obtain ⟨t, ht, hcard⟩ := Set.Infinite.exists_subset_card_eq hinf n
  obtain ⟨N, hN, htN⟩ := (hfreq.and_eventually (eventually_card_le_count hf t ht)).exists
  rw [hcard] at htN
  exact not_le.mpr hN ((ENNReal.ofReal_le_ofReal hn.le).trans htN)

/-- A relation with a Lipschitz bound on the first coordinate in terms of
the second has locally finite fibers over almost every first coordinate. -/
theorem ae_finite_graph (R : ℝ → ℝ → Prop) {C : ℝ} (hC : 0 ≤ C)
    (hR : ∀ a b c d, R a b → R c d → |a - c| ≤ C * |b - d|) :
    ∀ᵐ a : ℝ ∂volume, ∀ q : ℚ, {b | b ∈ Ico (q : ℝ) (q + 1) ∧ R a b}.Finite := by
  classical
  let S := {b | ∃ a, R a b}
  let g (b : ℝ) : ℝ := if h : ∃ a, R a b then h.choose else 0
  have hg (b : ℝ) (hb : b ∈ S) : R (g b) b := by
    change ∃ a, R a b at hb
    rw [show g b = hb.choose from dite_eq_left hb]
    exact hb.choose_spec
  have hl : LipschitzOnWith ⟨C, hC⟩ g S := by
    apply LipschitzOnWith.of_dist_le_mul
    intro b hb d hd
    rw [Real.dist_eq, Real.dist_eq]
    exact hR _ _ _ _ (hg b hb) (hg d hd)
  obtain ⟨f, hf, he⟩ := hl.extend_real
  apply ae_all_iff.mpr
  intro q
  filter_upwards [ae_finite_fiber hf q] with a ha
  apply ha.subset
  rintro b ⟨hb, hr⟩
  have hbs : b ∈ S := ⟨a, hr⟩
  refine ⟨hb, ?_⟩
  rw [← he hbs]
  have h := hR _ _ _ _ (hg b hbs) hr
  simpa [sub_eq_zero] using h

end L292.Partner
