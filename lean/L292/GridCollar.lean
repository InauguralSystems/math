import L292.GridFlux
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.Analysis.Convex.Topology

/-! # The grid collar of a null set has vanishing area -/

noncomputable section
open Set Filter Topology MeasureTheory Metric
namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

def near (K : Set T) (r x y : ℝ) : Prop :=
  ∃ p ∈ K, dist (point x y) p ≤ r

open Classical in
def collar (n : ℕ) (K : Set T) : ℝ :=
  total n (fun x y => if near K (w n) x y then (w n)^2 else 0)

theorem point_dist (x y a b : ℝ) : dist (point x y) (point a b) ≤ dist (x,y) (a,b) := by
  have h (s t : ℝ) : dist (s : 𝕋) (t : 𝕋) ≤ dist s t := by
    rw [dist_eq_norm, ← AddCircle.coe_sub, dist_eq_norm]
    exact QuotientAddGroup.norm_mk_le_norm
  exact max_le_max (h x a) (h y b)

theorem point_continuous : Continuous (fun p : ℝ × ℝ => point p.1 p.2) :=
  (LipschitzWith.of_dist_le_mul (K := 1) (fun p q => by
    simpa using point_dist p.1 p.2 q.1 q.2)).continuous

/-- If two corners disagree, the ball about the first one meets K. -/
theorem near_of_mark {x y x' y' r : ℝ} {U K : Set T} (hsub : frontier U ⊆ K)
    (hne : mark U x y ≠ mark U x' y') (hd : dist (x,y) (x',y') ≤ r) :
    near K r x y := by
  by_contra h
  let S := (fun p : ℝ × ℝ => point p.1 p.2) '' closedBall (x,y) r
  have hc : IsPreconnected S := (convex_closedBall _ _).isPreconnected.image _
    point_continuous.continuousOn
  have hx : point x y ∈ S := ⟨(x,y), mem_closedBall_self (dist_nonneg.trans hd), rfl⟩
  have hy : point x' y' ∈ S := ⟨(x',y'), mem_closedBall'.mpr hd, rfl⟩
  have hf {p} (hp : p ∈ S) : p ∉ frontier U := by
    obtain ⟨⟨a,b⟩, hm, rfl⟩ := hp
    exact fun e => h ⟨_, hsub e, (point_dist x y a b).trans (mem_closedBall'.mp hm)⟩
  have hi {p} (hp : p ∈ S) (hu : p ∈ closure U) : p ∈ interior U := by
    by_contra hn
    exact hf hp ⟨hu, hn⟩
  have hall {p} (hp : p ∈ S) (hu : p ∈ U) : S ⊆ U :=
    (hc.subset_of_closure_inter_subset isOpen_interior
      ⟨p,hp,hi hp (subset_closure hu)⟩ (fun _ he => hi he.2 (closure_mono interior_subset he.1))).trans
      interior_subset
  apply hne
  have he : point x y ∈ U ↔ point x' y' ∈ U :=
    ⟨fun hm => hall hx hm hy, fun hm => hall hy hm hx⟩
  unfold mark
  split <;> split <;> first | rfl | grind

variable {n : ℕ}

private def tile (n i : ℕ) := Ico (coord n i) (coord n (i+1))

private def box (n : ℕ) (ij : ℕ × ℕ) := tile n ij.1 ×ˢ tile n ij.2

private theorem coord_mono (hn : 0 < n) : Monotone (coord n) :=
  fun _ _ hij => mul_le_mul_of_nonneg_right (by exact_mod_cast hij) (w_pos hn).le

private theorem boxes_disjoint (hn : 0 < n) (s : Finset (ℕ × ℕ)) :
    (↑s : Set (ℕ × ℕ)).PairwiseDisjoint (box n) := by
  have eq {i j : ℕ} {x : ℝ} (hi : x ∈ tile n i) (hj : x ∈ tile n j) : i = j := by
    rcases lt_trichotomy i j with hij | h | hji
    · exact ((hi.2.trans_le (coord_mono hn hij)).not_ge hj.1).elim
    · exact h
    · exact ((hj.2.trans_le (coord_mono hn hji)).not_ge hi.1).elim
  rw [Set.pairwiseDisjoint_iff]
  rintro i _ j _ ⟨x,hi,hj⟩
  exact Prod.ext (eq hi.1 hj.1) (eq hi.2 hj.2)

private theorem box_area (hn : 0 < n) (ij : ℕ × ℕ) :
    volume.real (box n ij) = (w n)^2 := by
  rw [box, Measure.volume_eq_prod, measureReal_prod_prod]
  simp only [tile, Real.volume_real_Ico, coord_succ, add_sub_cancel_left, max_eq_left (w_pos hn).le,
    sq]

/-- Outer regularity supplies an open cover of arbitrarily small area.
A fixed collar of K pulls back inside that cover on the unit square. -/
theorem collar_zero {K : Set T} (hk : IsClosed K)
    (hnull : volume {p : ℝ × ℝ | point p.1 p.2 ∈ K} = 0) :
    Tendsto (fun n => collar n K) atTop (𝓝 0) := by
  classical
  rw [Metric.tendsto_nhds]
  intro ε hε
  obtain ⟨G, hG, ho, hvol⟩ := Set.exists_isOpen_lt_of_lt _
    (ENNReal.ofReal ε) (hnull.trans_lt (ENNReal.ofReal_pos.mpr hε))
  let B := (Icc (0:ℝ) 1) ×ˢ (Icc (0:ℝ) 1)
  let A := (fun p : ℝ × ℝ => point p.1 p.2) '' (B \ G)
  have ha : IsClosed A :=
    (((isCompact_Icc.prod isCompact_Icc).diff ho).image point_continuous).isClosed
  have hs : K ⊆ Aᶜ := by
    rintro _ h ⟨p,hp,rfl⟩
    exact hp.2 (hG h)
  obtain ⟨δ, hδ, hsmall⟩ := hk.isCompact.exists_cthickening_subset_open ha.isOpen_compl hs
  filter_upwards [eventually_gt_atTop 0, w_zero.eventually_le_const (half_pos hδ)] with n hn hw
  let s := ((Finset.range n) ×ˢ (Finset.range n)).filter fun ij =>
    near K (w n) (coord n ij.1) (coord n ij.2)
  have sub : (⋃ ij ∈ s, box n ij) ⊆ G := by
    have inside {i : ℕ} {x : ℝ} (hi : i ∈ Finset.range n) (hx : x ∈ tile n i) :
        x ∈ Icc (0:ℝ) 1 ∧ dist x (coord n i) ≤ w n := by
      refine ⟨⟨?_, ?_⟩, ?_⟩
      · exact le_trans (by simpa using coord_mono hn (Nat.zero_le i)) hx.1
      · have := coord_mono hn (Nat.succ_le_of_lt (Finset.mem_range.mp hi))
        exact (hx.2.le.trans this).trans (coord_self hn).le
      · rw [Real.dist_eq, abs_of_nonneg (sub_nonneg.mpr hx.1), sub_le_iff_le_add', ← coord_succ]
        exact hx.2.le
    intro p hp
    obtain ⟨ij, h⟩ := mem_iUnion.mp hp
    obtain ⟨hi, hij⟩ := mem_iUnion.mp h
    obtain ⟨hm,q,hq,hd⟩ := Finset.mem_filter.mp hi
    obtain ⟨hi,hj⟩ := Finset.mem_product.mp hm
    obtain ⟨h₁,d₁⟩ := inside hi hij.1
    obtain ⟨h₂,d₂⟩ := inside hj hij.2
    by_contra hnot
    have dp := (point_dist p.1 p.2 (coord n ij.1) (coord n ij.2)).trans
      (max_le d₁ d₂)
    have dq := (dist_triangle _ _ _).trans (add_le_add dp hd)
    exact hsmall (mem_cthickening_of_dist_le _ q δ K hq (dq.trans (by linarith)))
      ⟨p, ⟨⟨h₁,h₂⟩,hnot⟩, rfl⟩
  have harea : volume.real (⋃ ij ∈ s, box n ij) = collar n K := by
    rw [measureReal_biUnion_finset (boxes_disjoint hn s)
      (fun _ _ => measurableSet_Ico.prod measurableSet_Ico)
      (fun ij _ => (measure_mono (show box n ij ⊆
          Icc (coord n ij.1) (coord n (ij.1+1)) ×ˢ Icc (coord n ij.2) (coord n (ij.2+1)) from
         Set.prod_mono Ico_subset_Icc_self Ico_subset_Icc_self)).trans_lt
          (isCompact_Icc.prod isCompact_Icc).measure_lt_top |>.ne)]
    simp_rw [box_area hn]
    unfold s
    rw [Finset.sum_filter, Finset.sum_product]
    rfl
  have hfin := hvol.trans_le (le_top)
  rw [Real.dist_eq, sub_zero, ← harea, abs_of_nonneg measureReal_nonneg]
  refine (measureReal_mono sub hfin.ne).trans_lt ?_
  simpa only [measureReal_def, ENNReal.toReal_ofReal hε.le] using
    (ENNReal.toReal_lt_toReal hfin.ne ENNReal.ofReal_ne_top).mpr hvol

end L292.Grid
