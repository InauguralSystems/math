import L292.CylinderBoundary
import Mathlib.Topology.MetricSpace.HausdorffDistance
import Mathlib.Topology.Piecewise

/-!
# A symmetric level function for the extra domain (§7)

Set `W = O ∪ S(O)` where `S` swaps endpoints. Use the distances to the
diagonal and to the frontier of `W` to produce a continuous function
whose level `s` is exactly this frontier.
-/

open Set Metric

namespace L292

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

private theorem swap_image_eq {D : Set T} (h : ∀ p : T, p.swap ∈ D ↔ p ∈ D) :
    Prod.swap '' D = D := by
  ext p
  constructor
  · rintro ⟨q, hq, rfl⟩
    exact (h q).mpr hq
  · exact fun hp => ⟨p.swap, (h p).mpr hp, Prod.swap_swap p⟩

private theorem infDist_swap {D : Set T} (h : Prod.swap '' D = D) (p : T) :
    infDist p.swap D = infDist p D := by
  have hi : Isometry (Prod.swap : T → T) := by
    apply isometry_iff_dist_eq.mpr
    intro x y
    rw [Prod.dist_eq, Prod.dist_eq]
    exact max_comm _ _
  simpa only [h] using (infDist_image (x := p) (t := D) hi)

/-- The level for the loop criterion, with the inclusion needed to
transfer the packing bound from the two copies of the frontier. -/
theorem boundary_level {O : Set T} (ho : IsOpen O) (hne : O.Nonempty)
    (hd : Disjoint (closure O) (diagonal 𝕋)) {s : ℝ} (hs : 0 < s) :
    ∃ r : T → ℝ, Continuous r ∧ (∀ p, r p.swap = r p) ∧ (∀ a, r (a,a) = 0) ∧
      (∃ p, s < r p) ∧ {p | r p = s} = frontier (O ∪ Prod.swap ⁻¹' O) ∧
      {p | r p = s} ⊆ frontier O ∪ Prod.swap ⁻¹' (frontier O) := by
  classical
  let W := O ∪ Prod.swap ⁻¹' O
  have hW : IsOpen W := ho.union (ho.preimage continuous_swap)
  have hw : W.Nonempty := hne.mono subset_union_left
  have hdiag : Disjoint (closure W) (diagonal 𝕋) := by
    unfold W
    rw [disjoint_left, closure_union]
    intro p hp he
    rcases hp with h | h
    · exact hd.notMem_of_mem_left h he
    · have h' : p.swap ∈ closure O := continuous_swap.closure_preimage_subset O h
      exact hd.notMem_of_mem_left h' (mem_diagonal_iff.mpr (mem_diagonal_iff.mp he).symm)
  have hneF : (frontier W).Nonempty :=
    proper_frontier_nonempty hw (hdiag.mono_left subset_closure)
  have hswap (p : T) : p.swap ∈ W ↔ p ∈ W := by
    simp only [W, mem_union, mem_preimage, Prod.swap_swap, or_comm]
  have hswapF : Prod.swap '' frontier W = frontier W := by
    have h := (Homeomorph.prodComm 𝕋 𝕋).image_frontier W
    rw [Homeomorph.coe_prodComm, swap_image_eq hswap] at h
    exact h
  have hswapD : Prod.swap '' diagonal 𝕋 = diagonal 𝕋 := by
    exact swap_image_eq (fun _ => eq_comm)
  let d₁ (p : T) := infDist p (diagonal 𝕋)
  let d₂ (p : T) := infDist p (frontier W)
  have hd₁ : Continuous d₁ := continuous_infDist_pt _
  have hd₂ : Continuous d₂ := continuous_infDist_pt _
  have hpos (p) : 0 < d₁ p + d₂ p := by
    by_cases hp : p ∈ frontier W
    · exact add_pos_of_pos_of_nonneg ((isClosed_diagonal.notMem_iff_infDist_pos
        diagonal_nonempty).mp (hdiag.notMem_of_mem_left (frontier_subset_closure hp)))
        infDist_nonneg
    · exact add_pos_of_nonneg_of_pos infDist_nonneg
        ((isClosed_frontier.notMem_iff_infDist_pos hneF).mp hp)
  let r (p : T) := if p ∈ W then s + d₂ p else s * d₁ p / (d₁ p + d₂ p)
  have hlevel : {p | r p = s} = frontier W := by
    ext p
    rw [isClosed_frontier.mem_iff_infDist_zero hneF]
    change r p = s ↔ d₂ p = 0
    unfold r
    split
    · simp
    · rw [div_eq_iff (hpos p).ne', mul_right_inj' hs.ne']
      simp
  refine ⟨r, ?_, ?_, ?_, ?_, hlevel, ?_⟩
  · have he (p) (hp : p ∈ frontier W) : s + d₂ p = s * d₁ p / (d₁ p + d₂ p) := by
      have hz : d₂ p = 0 := infDist_zero_of_mem hp
      rw [eq_div_iff (hpos p).ne', hz, add_zero, add_zero]
    exact Continuous.if he (continuous_const.add hd₂)
      ((continuous_const.mul hd₁).div (hd₁.add hd₂) (fun p => (hpos p).ne'))
  · intro p
    simp only [r, hswap p, d₁, d₂, infDist_swap hswapD, infDist_swap hswapF]
  · intro a
    have ha : (a,a) ∉ W := fun h => hdiag.notMem_of_mem_left (subset_closure h) rfl
    have hz : d₁ (a,a) = 0 := infDist_zero_of_mem rfl
    simp [r, ha, hz]
  · obtain ⟨p, hp⟩ := hw
    have hn : p ∉ frontier W := by
      rw [frontier, hW.interior_eq]
      exact fun h => h.2 hp
    refine ⟨p, ?_⟩
    unfold r
    rw [ite_eq_left hp]
    exact lt_add_of_pos_right _ ((isClosed_frontier.notMem_iff_infDist_pos hneF).mp hn)
  · rw [hlevel]
    intro p hp
    rcases frontier_union_subset O (Prod.swap ⁻¹' O) hp with h | h
    · exact Or.inl h.1
    · exact Or.inr (continuous_swap.frontier_preimage_subset O h.2)

end L292

/-- info: 'L292.boundary_level' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.boundary_level
