import PairedCuts.Approx
import Mathlib.Topology.MetricSpace.HausdorffDistance

/-!
# Samples near a target

Samples may lie anywhere in a fixed compact window. We charge the sum of
the four distances to the target in addition to the geometric defect.
The target must be nonempty for the diagonal criterion because real-valued
`Metric.infDist` is zero on the empty set.
-/

set_option autoImplicit false

open Set Metric

namespace PairedCuts

/-- The defect of a candidate with vertices possibly outside the target. -/
noncomputable def nearbyError (Γ : Set ℂ) (A B C D : ℂ) : ℝ :=
  squareError A B C D + (infDist A Γ + infDist B Γ + infDist C Γ + infDist D Γ)

/-- As before the short length records scale and the gap records the full defect. -/
noncomputable def nearbyReport (Γ : Set ℂ) (A B C D : ℂ) : ℝ × ℝ :=
  (shortLength A B D + nearbyError Γ A B C D, shortLength A B D)

/-- Reports from ordered quadruples in a window Ω, scored against the target Γ. -/
noncomputable def nearbySet (Γ Ω : Set ℂ) : Set (ℝ × ℝ) :=
  insert (0, 0) ((fun z : ℂ × ℂ × ℂ × ℂ => nearbyReport Γ z.1 z.2.1 z.2.2.1 z.2.2.2) ''
    (Ω ×ˢ (Ω ×ˢ (Ω ×ˢ Ω))))

theorem nearbySet_zero (Γ Ω : Set ℂ) : (0, 0) ∈ nearbySet Γ Ω := Or.inl rfl

theorem nearbyReport_mem {Γ Ω : Set ℂ} {A B C D : ℂ}
    (ha : A ∈ Ω) (hb : B ∈ Ω) (hc : C ∈ Ω) (hd : D ∈ Ω) :
    nearbyReport Γ A B C D ∈ nearbySet Γ Ω :=
  Or.inr ⟨(A, B, C, D), ⟨ha, hb, hc, hd⟩, rfl⟩

theorem nearbyReport_gap (Γ : Set ℂ) (A B C D : ℂ) :
    (nearbyReport Γ A B C D).1 - (nearbyReport Γ A B C D).2 = nearbyError Γ A B C D :=
  add_sub_cancel_left _ _

private theorem totalDist_nonneg (Γ : Set ℂ) (A B C D : ℂ) :
    0 ≤ infDist A Γ + infDist B Γ + infDist C Γ + infDist D Γ :=
  add_nonneg (add_nonneg (add_nonneg infDist_nonneg infDist_nonneg)
    infDist_nonneg) infDist_nonneg

theorem nearbyError_nonneg (Γ : Set ℂ) (A B C D : ℂ) : 0 ≤ nearbyError Γ A B C D :=
  add_nonneg (squareError_nonneg A B C D) (totalDist_nonneg Γ A B C D)

theorem nearbySet_order {Γ Ω : Set ℂ} {p : ℝ × ℝ} (hp : p ∈ nearbySet Γ Ω) :
    0 ≤ p.2 ∧ p.2 ≤ p.1 := by
  rcases hp with rfl | ⟨⟨A, B, C, D⟩, _, rfl⟩
  · exact ⟨le_rfl, le_rfl⟩
  · exact ⟨le_min (norm_nonneg _) (norm_nonneg _),
      le_add_of_nonneg_right (nearbyError_nonneg Γ A B C D)⟩

theorem nearbySet_compact {Γ Ω : Set ℂ} (hc : IsCompact Ω) : IsCompact (nearbySet Γ Ω) := by
  have h : Continuous (fun z : ℂ × ℂ × ℂ × ℂ => nearbyReport Γ z.1 z.2.1 z.2.2.1 z.2.2.2) := by
    unfold nearbyReport shortLength nearbyError squareError
    fun_prop
  exact ((hc.prod (hc.prod (hc.prod hc))).image h).insert (0, 0)

theorem nearbyReport_eq_approxReport {Γ : Set ℂ} {A B C D : ℂ}
    (ha : A ∈ Γ) (hb : B ∈ Γ) (hc : C ∈ Γ) (hd : D ∈ Γ) :
    nearbyReport Γ A B C D = approxReport A B C D := by
  simp only [nearbyReport, nearbyError, approxReport, infDist_zero_of_mem ha,
    infDist_zero_of_mem hb, infDist_zero_of_mem hc, infDist_zero_of_mem hd, add_zero]

theorem approxSet_subset_nearby {Γ Ω : Set ℂ} (sub : Γ ⊆ Ω) :
    approxSet Γ ⊆ nearbySet Γ Ω := by
  intro p hp
  rcases hp with rfl | ⟨⟨A, B, C, D⟩, ⟨ha, hb, hc, hd⟩, rfl⟩
  · exact nearbySet_zero Γ Ω
  · exact Or.inr ⟨(A, B, C, D), ⟨sub ha, sub hb, sub hc, sub hd⟩,
      nearbyReport_eq_approxReport ha hb hc hd⟩

theorem nearbyError_eq_zero_iff {Γ : Set ℂ} (hclosed : IsClosed Γ) (hne : Γ.Nonempty)
    (A B C D : ℂ) :
    nearbyError Γ A B C D = 0 ↔
      squareError A B C D = 0 ∧ A ∈ Γ ∧ B ∈ Γ ∧ C ∈ Γ ∧ D ∈ Γ := by
  unfold nearbyError
  rw [add_eq_zero_iff_of_nonneg (squareError_nonneg A B C D) (totalDist_nonneg Γ A B C D),
    add_eq_zero_iff_of_nonneg (add_nonneg (add_nonneg infDist_nonneg infDist_nonneg)
      infDist_nonneg) infDist_nonneg,
    add_eq_zero_iff_of_nonneg (add_nonneg infDist_nonneg infDist_nonneg) infDist_nonneg,
    add_eq_zero_iff_of_nonneg infDist_nonneg infDist_nonneg]
  simp only [hclosed.mem_iff_infDist_zero hne, and_assoc]

/-- A zero-defect candidate of positive scale is a square on the target itself. -/
theorem nearby_diagonal_iff_square {Γ Ω : Set ℂ} (hclosed : IsClosed Γ) (hne : Γ.Nonempty)
    (sub : Γ ⊆ Ω) {s : ℝ} (hs : 0 < s) :
    (s, s) ∈ nearbySet Γ Ω ↔ InscribedSquare Γ s := by
  rw [← approx_diagonal_iff_square Γ hs]
  refine ⟨?_, fun hp => approxSet_subset_nearby sub hp⟩
  rintro (h | ⟨⟨A, B, C, D⟩, _, he⟩)
  · exact (hs.ne' (congrArg Prod.snd h)).elim
  · change nearbyReport Γ A B C D = (s, s) at he
    have hzero : nearbyError Γ A B C D = 0 := by
      rw [← nearbyReport_gap, he]
      exact sub_self _
    obtain ⟨_, ha, hb, hc, hd⟩ := (nearbyError_eq_zero_iff hclosed hne A B C D).mp hzero
    rw [nearbyReport_eq_approxReport ha hb hc hd] at he
    exact he ▸ approxReport_mem ha hb hc hd

end PairedCuts
