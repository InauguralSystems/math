import L292.CellAngle
import L292.GridAction
import L292.GridCollar
import L292.TorusArea

/-! # The limiting signed area over the nonpolar domain is zero

Each occupied square has zero angular increment about the origin for
fine enough grids. The area sum therefore equals the sum of residuals.
Only edges across which the label changes can contribute. Both residuals
at a corner near K cost at most a constant times the area of the square,
and the total area of this collar tends to zero.
-/

open Set Filter Topology MeasureTheory
open scoped NNReal

namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

variable {γ : ℝ → ℂ} {s H M x y d : ℝ} {L : ℝ≥0} {U K : Set T} {n : ℕ}

private theorem endpoint_dist (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1)
    (x y : ℝ) : dist (γ x) (γ y) ≤ L * dist (x : 𝕋) (y : 𝕋) := by
  let k := round (x-y)
  have hk : Function.Periodic γ (k : ℝ) := by simpa using hp.int_mul k
  have h := hl.dist_le_mul x (y+k)
  rw [hk y, Real.dist_eq, ← sub_sub] at h
  rw [dist_eq_norm (x : 𝕋), ← AddCircle.coe_sub, UnitAddCircle.norm_eq]
  exact h

private theorem near_level (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1)
    (hK : K ⊆ {p | ‖torusChord γ p‖ = s}) (hne : near K d x y) :
    |‖γ y - γ x‖ - s| ≤ 2 * (L : ℝ) * d := by
  obtain ⟨⟨a,b⟩, hk, hd⟩ := hne
  obtain ⟨a', _, rfl⟩ := AddCircle.eq_coe_Ico a
  obtain ⟨b', _, rfl⟩ := AddCircle.eq_coe_Ico b
  have hs : ‖γ b' - γ a'‖ = s := by
    have h : ‖torusChord γ (a',b')‖ = s := hK hk
    simpa only [torusChord, torusEnds_coe hp] using h
  have ha := (endpoint_dist hl hp x a').trans
    (mul_le_mul_of_nonneg_left (le_trans (le_max_left _ _) hd) L.coe_nonneg)
  have hb := (endpoint_dist hl hp y b').trans
    (mul_le_mul_of_nonneg_left (le_trans (le_max_right _ _) hd) L.coe_nonneg)
  rw [← hs]
  refine (abs_norm_sub_norm_le _ _).trans ?_
  rw [show γ y - γ x - (γ b' - γ a') = γ y - γ b' - (γ x - γ a') by abel]
  refine (norm_sub_le _ _).trans ?_
  rw [← dist_eq_norm, ← dist_eq_norm]
  linarith

private theorem angle_zero (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1)
    (hi : InjOn γ (Ico 0 1)) (hs : 0 < s)
    (hK : K ⊆ {p | ‖torusChord γ p‖ = s}) (hsub : frontier U ⊆ K)
    (hdiag : Disjoint (closure U) (diagonal 𝕋)) (hxy : point x y ∈ U)
    (hd : 0 ≤ d) (hε : 3 * (L : ℝ) * d ≤ s / 2) :
    cellAngle (fun p => γ p.2 - γ p.1) x y d 0 = 0 := by
  have hc : LipschitzWith (L+L) (fun p : ℝ × ℝ => γ p.2 - γ p.1) := by
    have h := (hl.comp (LipschitzWith.prod_snd (α := ℝ))).sub
      (hl.comp (LipschitzWith.prod_fst (β := ℝ)))
    simpa only [mul_one, Function.comp_def] using h
  refine cellAngle_eq_zero hc hd ?_
  rintro ⟨a,b⟩ ⟨ha,hb⟩ he
  have he' : γ b = γ a := sub_eq_zero.mp he
  have eq : point a b = point a a := by
    apply torusEnds_injective hi
    simp only [point, torusEnds_coe hp, he']
  have hout : point a b ∉ U := fun h =>
    disjoint_left.mp hdiag (subset_closure h) (eq.symm ▸ (show point a a ∈ diagonal 𝕋 from rfl))
  have hdist : dist (x,y) (a,b) ≤ d := by
    rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq, max_le_iff]
    exact ⟨abs_le.mpr (by constructor <;> linarith [ha.1, ha.2]),
      abs_le.mpr (by constructor <;> linarith [hb.1, hb.2])⟩
  have hne : mark U x y ≠ mark U a b := by simp [mark, hxy, hout]
  have hnear := near_of_mark hsub hne hdist
  have low := (abs_le.mp (near_level hl hp hK hnear)).1
  have high := hc.dist_le_mul (x,y) (a,b)
  change dist (γ y - γ x) (γ b - γ a) ≤ _ at high
  rw [he', sub_self, dist_zero_right, NNReal.coe_add] at high
  have := high.trans (mul_le_mul_of_nonneg_left hdist (by positivity))
  linarith

private theorem mark_mul_le (U : Set T) (x y a b t : ℝ) :
    |(mark U x y - mark U a b) * t| ≤ |t| := by
  unfold mark
  split <;> split <;> simp

open Classical in
private theorem vertex_bound (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1)
    (hm : ∀ t, ‖γ t‖ ≤ M)
    (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (hs : 0 < s) (hK : K ⊆ {p | ‖torusChord γ p‖ = s}) (hsub : frontier U ⊆ K)
    (hd : 0 ≤ d) (hε : 3 * (L : ℝ) * d ≤ s / 2) (x y : ℝ) :
    |(mark U x y - mark U x (y-d)) * hor γ s H y x (x+d) +
      (mark U (x-d) y - mark U x y) * ver γ s H x y (y+d)| ≤
      2 * errorCoeff M L H s * (if near K d x y then d^2 else 0) := by
  split
  · next hn =>
    obtain ⟨hh,hv⟩ := residual_bounds hl hm hH hs hd hε (near_level hl hp hK hn)
    refine (abs_add_le _ _).trans ((add_le_add ((mark_mul_le _ _ _ _ _ _).trans hh)
      ((mark_mul_le _ _ _ _ _ _).trans hv)).trans ?_)
    exact le_of_eq (by ring)
  · next hn =>
    have hd₁ : dist (x,y) (x,y-d) ≤ d := by simp [Prod.dist_eq, abs_of_nonneg hd, hd]
    have hd₂ : dist (x,y) (x-d,y) ≤ d := by simp [Prod.dist_eq, abs_of_nonneg hd, hd]
    have he₁ : mark U x y = mark U x (y-d) := by
      by_contra he
      exact hn (near_of_mark hsub he hd₁)
    have he₂ : mark U x y = mark U (x-d) y := by
      by_contra he
      exact hn (near_of_mark hsub he hd₂)
    simp only [← he₁, ← he₂, sub_self, zero_mul, add_zero, abs_zero, mul_zero, le_refl]

private theorem grid_area_bound (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1)
    (hi : InjOn γ (Ico 0 1)) (hm : ∀ t, ‖γ t‖ ≤ M)
    (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (hs : 0 < s) (hK : K ⊆ {p | ‖torusChord γ p‖ = s}) (hsub : frontier U ⊆ K)
    (hdiag : Disjoint (closure U) (diagonal 𝕋)) (hn : 0 < n)
    (hε : 3 * (L : ℝ) * w n ≤ s / 2) :
    |fill n U (fun x y => cellArea (fun p => record H (γ p.1) (γ p.2)) x y (w n))| ≤
      2 * errorCoeff M L H s * collar n K := by
  have hd := (w_pos hn).le
  have he : fill n U (fun x y => cellArea (fun p => record H (γ p.1) (γ p.2)) x y (w n)) =
      flux n U (hor γ s H) (ver γ s H) := by
    unfold flux fill
    apply congrArg (total n)
    funext x y
    simp only [residual_cell]
    by_cases hxy : point x y ∈ U
    · rw [angle_zero hl hp hi hs hK hsub hdiag hxy hd hε, mul_zero, sub_zero]
    · simp [mark, hxy]
  rw [he, flux_eq hn U (periodic_hor hp s H) (periodic_ver hp s H)]
  unfold collar total
  rw [Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum (fun i _ => ?_))
  rw [Finset.mul_sum]
  exact (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum (fun j _ =>
    vertex_bound hl hp hm hH hs hK hsub hd hε _ _))

/-- For fixed s, the determinant integral of the record around the
selected squares tends to zero. The nullity hypothesis concerns the
compact set of parameters K, independently of its record image. -/
theorem area_zero (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1)
    (hi : InjOn γ (Ico 0 1)) (hs : 0 < s)
    (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (hk : IsClosed K) (hdiag : Disjoint (closure U) (diagonal 𝕋))
    (hsub : frontier U ⊆ K) (hnull : volume {p : ℝ × ℝ | point p.1 p.2 ∈ K} = 0)
    (hK : K ⊆ {p | ‖torusChord γ p‖ = s}) :
    Tendsto (fun n => fill n U (fun x y =>
      cellArea (fun p => record H (γ p.1) (γ p.2)) x y (w n))) atTop (𝓝 0) := by
  obtain ⟨M,hm⟩ := (hp.compact_of_continuous one_ne_zero hl.continuous).exists_bound_of_continuousOn
    (f := id) continuousOn_id
  have he : Tendsto (fun n => 3 * (L : ℝ) * w n) atTop (𝓝 0) := by
    simpa only [mul_zero] using w_zero.const_mul (3 * (L : ℝ))
  have harea : Tendsto (fun n => 2 * errorCoeff M L H s * collar n K) atTop (𝓝 0) := by
    simpa only [mul_zero] using (collar_zero hk hnull).const_mul (2 * errorCoeff M L H s)
  rw [Metric.tendsto_nhds]
  intro ε hε
  filter_upwards [eventually_gt_atTop (0 : ℕ), he.eventually_le_const (half_pos hs),
    harea.eventually_lt_const hε] with n hn hsmall hbound
  rw [Real.dist_eq, sub_zero]
  exact (grid_area_bound hl hp hi (fun t => hm _ (mem_range_self t)) hH hs hK hsub hdiag
    hn hsmall).trans_lt hbound

end L292.Grid

/-- info: 'L292.Grid.area_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.Grid.area_zero
