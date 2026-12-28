import L292.CriticalChord
import L292.GraphPatches
import L292.LiftChain

/-!
# Linear packing of a positive chord level

A continuous real projection is bounded on the compact lifted level. On each
graph patch the inverse Lipschitz inequality turns this into a packing bound.
Compactness reduces the problem to finitely many such patches. Passing to
the torus can only decrease distances.
-/

namespace L292

open Set
open scoped Topology

/-- Remove the smallest point. Each remaining point lies at least `δ` farther
to the right. Allow `a = b + δ` at the final step when the interval is empty. -/
private theorem interval_packing (I : Finset ℕ) (y : ℕ → ℝ) {δ a b : ℝ}
    (hab : a ≤ b + δ) (hy : ∀ i ∈ I, y i ∈ Icc a b)
    (hsep : (I : Set ℕ).Pairwise fun i j => δ < dist (y i) (y j)) :
    I.card * δ ≤ b - a + δ := by
  induction I using Finset.strongInductionOn generalizing a with
  | _ I ih =>
    rcases I.eq_empty_or_nonempty with rfl | hI
    · simp only [Finset.card_empty, Nat.cast_zero, zero_mul]
      linarith
    obtain ⟨i, hi, hmin⟩ := I.exists_min_image y hI
    have hrest : ∀ j ∈ I.erase i, y j ∈ Icc (y i + δ) b := by
      intro j hj
      obtain ⟨hne, hj⟩ := Finset.mem_erase.mp hj
      have h : δ < dist (y j) (y i) := hsep hj hi hne
      rw [Real.dist_eq, abs_of_nonneg (sub_nonneg.mpr (hmin j hj))] at h
      exact ⟨by linarith, (hy j hj).2⟩
    have h := ih _ (Finset.erase_ssubset hi) (add_le_add_left (hy i hi).2 δ)
      hrest (hsep.mono (Finset.erase_subset i I))
    rw [← Finset.card_erase_add_one hi, Nat.cast_add, Nat.cast_one]
    linarith [(hy i hi).1]

/-- Use arbitrary finite sets of indices so that a packing can be split
along a finite cover. -/
private def Packs (K : Set (ℝ × ℝ)) : Prop :=
  ∃ B : ℝ, 0 ≤ B ∧ ∀ δ : ℝ, 0 < δ → δ ≤ 1 → ∀ (I : Finset ℕ) (x : ℕ → ℝ × ℝ),
    (∀ i ∈ I, x i ∈ K) → ((I : Set ℕ).Pairwise fun i j => δ < dist (x i) (x j)) →
    I.card * δ ≤ B

variable {K S T : Set (ℝ × ℝ)}

private theorem packs_empty : Packs ∅ := by
  refine ⟨0, le_rfl, fun _ _ _ I x hx _ => ?_⟩
  have he : I = ∅ := Finset.eq_empty_of_forall_notMem fun i hi => hx i hi
  simp [he]

private theorem Packs.mono (h : Packs T) (hs : S ⊆ T) : Packs S := by
  obtain ⟨B, hB, h⟩ := h
  exact ⟨B, hB, fun δ hδ hδ' I x hx => h δ hδ hδ' I x (fun i hi => hs (hx i hi))⟩

private theorem Packs.union (hS : Packs S) (hT : Packs T) : Packs (S ∪ T) := by
  classical
  obtain ⟨A, hA, hS⟩ := hS
  obtain ⟨B, hB, hT⟩ := hT
  refine ⟨A + B, add_nonneg hA hB, fun δ hδ hδ' I x hx hsep => ?_⟩
  let P (i : ℕ) := x i ∈ S
  have h₁ := hS δ hδ hδ' (I.filter P) x (fun _ hi => (Finset.mem_filter.mp hi).2)
    (hsep.mono (Finset.filter_subset _ _))
  have h₂ := hT δ hδ hδ' (I.filter fun i => ¬ P i) x (fun i hi =>
    (hx i (Finset.mem_filter.mp hi).1).resolve_left (Finset.mem_filter.mp hi).2)
    (hsep.mono (Finset.filter_subset _ _))
  rw [← Finset.card_filter_add_card_filter_not (s := I) P, Nat.cast_add, add_mul]
  exact add_le_add h₁ h₂

/-- The real projection can be rescaled to expand distances on a patch. -/
private theorem packs_graph (hK : IsCompact K) {g : ℝ × ℝ → ℝ} (hg : Continuous g)
    {C : ℝ} (h : ∀ x ∈ S, ∀ y ∈ S, dist x y ≤ C * dist (g x) (g y)) : Packs (K ∩ S) := by
  let u (x : ℝ × ℝ) := C * g x
  have hu : Continuous u := continuous_const.mul hg
  obtain ⟨M, hM⟩ := hK.exists_bound_of_continuousOn hu.continuousOn
  have hM' := abs_nonneg M
  refine ⟨|M| - -|M| + 1, by linarith, fun δ hδ hδ' I x hx hsep => ?_⟩
  have hy : ∀ i ∈ I, u (x i) ∈ Icc (-|M|) |M| := by
    intro i hi
    have hm := hM _ (hx i hi).1
    rw [Real.norm_eq_abs] at hm
    exact abs_le.mp (hm.trans (le_abs_self M))
  refine (interval_packing I (u ∘ x) (by linarith : -|M| ≤ |M| + δ) hy ?_).trans
    (add_le_add le_rfl hδ')
  intro i hi j hj hij
  refine (hsep hi hj hij).trans_le ((h _ (hx i hi).2 _ (hx j hj).2).trans ?_)
  simp only [Function.comp_apply, u, Real.dist_eq, ← mul_sub, abs_mul]
  exact mul_le_mul_of_nonneg_right (le_abs_self C) (abs_nonneg _)

private theorem packs_finite_graphs (hK : IsCompact K) {D : Finset (Set (ℝ × ℝ))} {C : ℝ}
    (h : ∀ s ∈ D, ∃ g : ℝ × ℝ → ℝ, Continuous g ∧
      ∀ x ∈ s, ∀ y ∈ s, dist x y ≤ C * dist (g x) (g y)) :
    Packs (K ∩ ⋃₀ (D : Set (Set (ℝ × ℝ)))) := by
  classical
  induction D using Finset.induction_on with
  | empty => simpa using packs_empty
  | insert s D _ ih =>
    obtain ⟨g, hg, hg'⟩ := h s (Finset.mem_insert_self _ _)
    rw [Finset.coe_insert, sUnion_insert, inter_union_distrib_left]
    exact (packs_graph hK hg hg').union (ih fun t ht => h t (Finset.mem_insert_of_mem ht))

/-- Compactness combines the local graph covers. -/
private theorem packs_level (hK : IsCompact K) {f : ℝ × ℝ → ℝ} (hf : ContDiff ℝ 2 f)
    (hconst : ∀ p ∈ K, ∀ q ∈ K, f p = f q)
    (hgood : ∀ p ∈ K, fderiv ℝ f p ≠ 0 ∨ fderiv ℝ (fderiv ℝ f) p (0, 1) (1, 0) ≠ 0) :
    Packs K := by
  refine hK.induction_on packs_empty (fun _ _ hs h => h.mono hs)
    (fun _ _ hs ht => hs.union ht) ?_
  intro z hz
  obtain ⟨U, hU, D, C, hD, h⟩ := local_graph_patches hf (hgood z hz)
  refine ⟨_, mem_nhdsWithin_iff_exists_mem_nhds_inter.mpr ⟨U, hU, ?_⟩, packs_finite_graphs hK h⟩
  exact fun p hp => ⟨hp.2, hD ⟨hp.1, hconst p hp.2 z hz⟩⟩

private theorem dist_coe_circle (x y : ℝ) :
    dist (x : UnitAddCircle) (y : UnitAddCircle) ≤ dist x y := by
  rw [dist_eq_norm, ← AddCircle.coe_sub, dist_eq_norm]
  exact QuotientAddGroup.norm_mk_le_norm

/-- A positive level of the chord length on the parameter torus has a linear
packing bound, including at critical lengths. -/
theorem level_packing {γ : ℝ → ℂ} (hc : ContDiff ℝ 2 γ) (hv : ∀ t, deriv γ t ≠ 0)
    {s : ℝ} (hs : 0 < s) (r : UnitAddCircle × UnitAddCircle → ℝ)
    (hr : ∀ a b : ℝ, r (a, b) = rho γ (a, b)) :
    LinearPacking {p : UnitAddCircle × UnitAddCircle // r p = s} := by
  let K := (Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1) ∩ {p | rho γ p = s}
  have hρ : Continuous (rho γ) :=
    ((hc.continuous.comp continuous_snd).sub (hc.continuous.comp continuous_fst)).norm
  have hK : IsCompact K :=
    (isCompact_Icc.prod isCompact_Icc).inter_right (isClosed_eq hρ continuous_const)
  have hpack : Packs K := by
    refine packs_level hK (rho_sq_contDiff hc) ?_ ?_
    · intro p hp q hq
      exact congrArg (fun t : ℝ => t ^ 2) (hp.2.trans hq.2.symm)
    · intro p hp
      by_cases h : fderiv ℝ (fun q => rho γ q ^ 2) p = 0
      · exact .inr (rho_sq_mixed_ne_zero hc hv (hs.trans_eq hp.2.symm) h)
      · exact .inl h
  obtain ⟨B, hB, h⟩ := hpack
  refine ⟨B, hB, fun δ hδ hδ' n x hsep => ?_⟩
  choose a ha ha' using fun i => AddCircle.eq_coe_Ico (x i).val.1
  choose b hb hb' using fun i => AddCircle.eq_coe_Ico (x i).val.2
  let y (i : ℕ) := (a i, b i)
  have hy (i : ℕ) : y i ∈ K := by
    refine ⟨⟨Ico_subset_Icc_self (ha i), Ico_subset_Icc_self (hb i)⟩, ?_⟩
    change rho γ (a i, b i) = s
    rw [← hr, ha', hb']
    exact (x i).property
  have hd (i j : ℕ) : dist (x i) (x j) ≤ dist (y i) (y j) := by
    change dist (x i).val (x j).val ≤ _
    rw [Prod.dist_eq, Prod.dist_eq (x := y i), ← ha', ← ha', ← hb', ← hb']
    exact max_le_max (dist_coe_circle _ _) (dist_coe_circle _ _)
  rw [← Finset.card_range n]
  apply h δ hδ hδ' _ y (fun i _ => hy i)
  intro i hi j hj hij
  rcases hij.lt_or_gt with hij | hji
  · exact (hsep i j hij (Finset.mem_range.mp hj)).trans_le (hd i j)
  · rw [dist_comm]
    exact (hsep j i hji (Finset.mem_range.mp hi)).trans_le (hd j i)

end L292

/-- info: 'L292.level_packing' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.level_packing
