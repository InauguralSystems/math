import L292.GridRefinement

/-! # Stabilization away from the image of the boundary

A change in the label under refinement requires the containing coarse
cell to be near K. The preimages of a fixed target off the image of K
in the unit square have positive distance to K on the parameter torus.
-/

open Set Filter Topology MeasureTheory Metric
open scoped NNReal

namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

variable {f : ℝ × ℝ → ℂ} {L : ℝ≥0} {n m : ℕ} {U K : Set T}

theorem near_of_part_change (hn : 0 < n) (hm : 0 < m)
    (hsub : frontier U ⊆ K) (x y : ℝ) {i j : ℕ} (hi : i ≤ m) (hj : j ≤ m)
    (he : mark U x y ≠ mark U (part n m x i) (part n m y j)) :
    near K (w n) x y := by
  apply near_of_mark hsub he
  rw [dist_comm]
  exact cell_dist ⟨part_mem hn hm x hi, part_mem hn hm y hj⟩

private theorem coord_bounds (hn : 0 < n) {i : ℕ} (hi : i ∈ Finset.range n) :
    0 ≤ coord n i ∧ coord n i + w n ≤ 1 := by
  constructor
  · exact mul_nonneg (Nat.cast_nonneg _) (w_pos hn).le
  · rw [← coord_succ, ← coord_self hn]
    exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Finset.mem_range.mp hi)) (w_pos hn).le

private theorem inside_parent (hn : 0 < n) (hm : 0 < m) {i : ℕ} (hi : i ∈ Finset.range m)
    {x t : ℝ} (ht : t ∈ Icc (part n m x i) (part n m x i + w (n*m))) :
    t ∈ Icc x (x + w n) := by
  rw [← part_step] at ht
  have h := Finset.mem_range.mp hi
  exact ⟨(part_mem hn hm x h.le).1.trans ht.1,
    ht.2.trans (part_mem hn hm x (Nat.succ_le_of_lt h)).2⟩

private theorem stable_scale (hf : LipschitzWith L f) (hk : IsClosed K)
    (hsub : frontier U ⊆ K) {z : ℂ} (hz : z ∉ f '' {p | point p.1 p.2 ∈ K}) :
    ∀ᶠ n in atTop, ∀ m, 0 < m →
      total n (fun x y => pieces n m x y (fun u v => defect n m U f x y u v z)) = 0 := by
  let B := Icc (0:ℝ) 1 ×ˢ Icc (0:ℝ) 1
  let A := (fun p : ℝ × ℝ => point p.1 p.2) '' (B ∩ f ⁻¹' {z})
  have ha : IsClosed A := (((isCompact_Icc.prod isCompact_Icc).inter_right
    (isClosed_singleton.preimage hf.continuous)).image point_continuous).isClosed
  have hs : K ⊆ Aᶜ := by
    rintro _ h ⟨p, hp, rfl⟩
    exact hz ⟨p, h, hp.2⟩
  obtain ⟨δ, hδ, hsmall⟩ := hk.isCompact.exists_cthickening_subset_open ha.isOpen_compl hs
  filter_upwards [eventually_gt_atTop 0, w_zero.eventually_le_const (half_pos hδ)]
    with n hn hw m hm
  unfold total pieces
  refine Finset.sum_eq_zero (fun i hi => Finset.sum_eq_zero (fun j hj =>
    Finset.sum_eq_zero (fun k hki => Finset.sum_eq_zero (fun l hlj => ?_))))
  let x := coord n i
  let y := coord n j
  by_cases h : mark U x y = mark U (part n m x k) (part n m y l)
  · exact mul_eq_zero_of_left (sub_eq_zero.mpr h.symm) _
  obtain ⟨q, hq, hd⟩ := near_of_part_change hn hm hsub x y
    (Finset.mem_range.mp hki).le (Finset.mem_range.mp hlj).le h
  apply mul_eq_zero_of_right
  apply cellAngle_eq_zero hf (w_pos (Nat.mul_pos hn hm)).le
  intro t ht he
  have ht' : t ∈ Icc x (x+w n) ×ˢ Icc y (y+w n) :=
    ⟨inside_parent hn hm hki ht.1, inside_parent hn hm hlj ht.2⟩
  have htx := (Icc_subset_Icc (coord_bounds hn hi).1 (coord_bounds hn hi).2) ht'.1
  have hty := (Icc_subset_Icc (coord_bounds hn hj).1 (coord_bounds hn hj).2) ht'.2
  have hdist : dist (point t.1 t.2) q ≤ δ := by
    have he' := (point_dist t.1 t.2 x y).trans (cell_dist ht')
    exact (dist_triangle _ (point x y) _).trans ((add_le_add he' hd).trans (by linarith))
  exact hsmall (mem_cthickening_of_dist_le _ _ _ _ hq hdist) ⟨t, ⟨⟨htx,hty⟩, he⟩, rfl⟩

/-- Almost every target admits a stationary winding sum. Compare two
fine enough grids by refining both to their product. -/
theorem turn_stable (hf : LipschitzWith L f) (hk : IsClosed K)
    (hsub : frontier U ⊆ K) (hnull : volume {p : ℝ × ℝ | point p.1 p.2 ∈ K} = 0) :
    ∃ g : ℂ → ℝ, ∀ᵐ z : ℂ, ∀ᶠ n in atTop, turn n U f z = g z := by
  have hre : ∀ᵐ z : ℂ, ∀ n m : ℕ, 0 < n → 0 < m →
      turn (n*m) U f z - turn n U f z =
        total n (fun x y => pieces n m x y (fun u v => defect n m U f x y u v z)) := by
    refine ae_all_iff.mpr fun n => ae_all_iff.mpr fun m => ?_
    by_cases h : 0 < n ∧ 0 < m
    · exact (turn_refine hf h.1 h.2 U).mono fun _ he _ _ => he
    exact Filter.Eventually.of_forall (fun _ hn hm => (h ⟨hn,hm⟩).elim)
  refine ⟨fun z => limUnder atTop (fun n => turn n U f z), ?_⟩
  filter_upwards [hre, measure_eq_zero_iff_ae_notMem.mp (image_null hf hnull)] with z hr hz
  have hs : ∀ᶠ n in atTop, 0 < n ∧ ∀ m, 0 < m → turn (n*m) U f z = turn n U f z := by
    filter_upwards [eventually_gt_atTop 0, stable_scale hf hk hsub hz] with n hn he
    exact ⟨hn, fun m hm => sub_eq_zero.mp ((hr n m hn hm).trans (he m hm))⟩
  obtain ⟨m, hm, hm'⟩ := hs.exists
  have hval : ∀ᶠ n in atTop, turn n U f z = turn m U f z := by
    filter_upwards [hs] with n hn
    rw [← hn.2 m hm, Nat.mul_comm, hm' n hn.1]
  have ht : Tendsto (fun n => turn n U f z) atTop (𝓝 (turn m U f z)) :=
    tendsto_const_nhds.congr' (hval.mono fun _ he => he.symm)
  rw [ht.limUnder_eq]
  exact hval

end L292.Grid
