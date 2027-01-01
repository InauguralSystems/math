import Mathlib.Analysis.InnerProductSpace.Continuous

/-!
# Paired side lengths of inscribed rectangles

We work with any compact subset of the complex plane. The three vertices
`(A,B,D)` determine the fourth vertex `C = B + (D - A)`. Allowing a
zero-width rectangle makes the constraints closed. The genuine reports
discard these degeneracies except for the dummy pair `(0,0)`.
-/

set_option autoImplicit false

open Set

namespace PairedCuts

/-- Ordered side pairs, including degenerate rectangles and a dummy at the origin. -/
noncomputable def sideSet (Γ : Set ℂ) : Set (ℝ × ℝ) :=
  insert (0, 0) ((fun z : ℂ × ℂ × ℂ => (‖z.2.1 - z.1‖, ‖z.2.2 - z.1‖)) ''
    ((Γ ×ˢ (Γ ×ˢ Γ)) ∩
      ((fun z : ℂ × ℂ × ℂ => z.2.1 + (z.2.2 - z.1)) ⁻¹' Γ ∩
        ({z | inner ℝ (z.2.1 - z.1) (z.2.2 - z.1) = 0} ∩
         {z | ‖z.2.2 - z.1‖ ≤ ‖z.2.1 - z.1‖}))))

/-- Genuine reports plus the dummy, without positive-length collapsed segments. -/
noncomputable def genuineSet (Γ : Set ℂ) : Set (ℝ × ℝ) :=
  {p ∈ sideSet Γ | 0 < p.2 ∨ p = (0, 0)}

theorem genuineSet_subset (Γ : Set ℂ) : genuineSet Γ ⊆ sideSet Γ := fun _ hp => hp.1

theorem sideSet_zero (Γ : Set ℂ) : (0, 0) ∈ sideSet Γ := Or.inl rfl

theorem genuineSet_zero (Γ : Set ℂ) : (0, 0) ∈ genuineSet Γ :=
  ⟨sideSet_zero Γ, Or.inr rfl⟩

theorem sideSet_order {Γ : Set ℂ} {p : ℝ × ℝ} (hp : p ∈ sideSet Γ) :
    0 ≤ p.2 ∧ p.2 ≤ p.1 := by
  rcases hp with rfl | ⟨z, hz, rfl⟩
  · exact ⟨le_rfl, le_rfl⟩
  · exact ⟨norm_nonneg _, hz.2.2.2⟩

theorem sideSet_compact {Γ : Set ℂ} (hc : IsCompact Γ) : IsCompact (sideSet Γ) := by
  have hu : Continuous (fun z : ℂ × ℂ × ℂ => z.2.1 - z.1) :=
    continuous_snd.fst.sub continuous_fst
  have hv : Continuous (fun z : ℂ × ℂ × ℂ => z.2.2 - z.1) :=
    continuous_snd.snd.sub continuous_fst
  have hC := hc.isClosed.preimage (continuous_snd.fst.add hv)
  have horth := isClosed_eq (hu.inner (𝕜 := ℝ) hv) (continuous_const (y := 0))
  have hle := isClosed_le hv.norm hu.norm
  exact (((hc.prod (hc.prod hc)).inter_right (hC.inter (horth.inter hle))).image
    (hu.norm.prodMk hv.norm)).insert (0, 0)

/-- A positive lower cutoff on the short side makes the genuine reports compact. -/
theorem genuineSet_compact_above {Γ : Set ℂ} (hc : IsCompact Γ) {a : ℝ} (ha : 0 < a) :
    IsCompact (genuineSet Γ ∩ {p | a ≤ p.2}) := by
  have he : genuineSet Γ ∩ {p | a ≤ p.2} = sideSet Γ ∩ {p | a ≤ p.2} := by
    ext p
    exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h => ⟨⟨h.1, Or.inl (ha.trans_le h.2)⟩, h.2⟩⟩
  rw [he]
  exact (sideSet_compact hc).inter_right (isClosed_le continuous_const continuous_snd)

/-- L292's four-vertex witness, recording the lengths of both perpendicular sides. -/
def InscribedRectangle (Γ : Set ℂ) (x y : ℝ) : Prop :=
  ∃ A u v : ℂ, A ∈ Γ ∧ A + u ∈ Γ ∧ A + u + v ∈ Γ ∧ A + v ∈ Γ ∧
    [A, A + u, A + u + v, A + v].Nodup ∧ ‖u‖ = x ∧ ‖v‖ = y ∧ inner ℝ u v = 0

/-- The two measured sides belong to the same rectangle. -/
def InscribedSquare (Γ : Set ℂ) (s : ℝ) : Prop := InscribedRectangle Γ s s

private theorem distinct_vertices {A u v : ℂ}
    (hu : 0 < ‖u‖) (hv : 0 < ‖v‖) (ho : inner ℝ u v = 0) :
    [A, A + u, A + u + v, A + v].Nodup := by
  have hune := norm_pos_iff.mp hu
  have hvne := norm_pos_iff.mp hv
  have huv : u ≠ v := by
    intro e
    rw [e] at ho
    exact hvne (inner_self_eq_zero.mp ho)
  have hsum : u + v ≠ 0 := by
    intro e
    rw [eq_neg_of_add_eq_zero_left e, inner_neg_left, neg_eq_zero] at ho
    exact hvne (inner_self_eq_zero.mp ho)
  simp [List.nodup_cons, add_assoc, hune, hvne, huv, hsum]

/-- Away from zero width the compact set records exactly the ordered rectangles. -/
theorem mem_sideSet_iff {Γ : Set ℂ} {x y : ℝ} (hy : 0 < y) :
    (x, y) ∈ sideSet Γ ↔ y ≤ x ∧ InscribedRectangle Γ x y := by
  constructor
  · rintro (h | ⟨⟨A, B, D⟩, ⟨⟨hA, hB, hD⟩, hC, ho, hle⟩, he⟩)
    · exact (hy.ne' (congrArg Prod.snd h)).elim
    · obtain ⟨rfl, rfl⟩ := Prod.mk.inj he
      refine ⟨hle, A, B - A, D - A, hA, ?_, ?_, ?_,
        distinct_vertices (hy.trans_le hle) hy ho, rfl, rfl, ho⟩
      · simpa only [add_sub_cancel] using hB
      · simpa only [mem_preimage, add_sub_cancel] using hC
      · simpa only [add_sub_cancel] using hD
  · rintro ⟨hle, A, u, v, hA, hB, hC, hD, _, rfl, rfl, ho⟩
    refine Or.inr ⟨(A, A + u, A + v), ⟨⟨hA, hB, hD⟩, ?_, ?_, ?_⟩, ?_⟩
    · simpa only [mem_preimage, add_sub_cancel_left] using hC
    · simpa only [mem_ofPred_eq, add_sub_cancel_left] using ho
    · simpa only [mem_ofPred_eq, add_sub_cancel_left] using hle
    · simp only [add_sub_cancel_left]

theorem mem_genuineSet_iff {Γ : Set ℂ} {x y : ℝ} :
    (x, y) ∈ genuineSet Γ ↔
      (x, y) = (0, 0) ∨ (0 < y ∧ y ≤ x ∧ InscribedRectangle Γ x y) := by
  constructor
  · rintro ⟨hp, hy | h0⟩
    · exact Or.inr ⟨hy, (mem_sideSet_iff hy).mp hp⟩
    · exact Or.inl h0
  · rintro (h0 | ⟨hy, h⟩)
    · rw [h0]
      exact genuineSet_zero Γ
    · exact ⟨(mem_sideSet_iff hy).mpr h, Or.inl hy⟩

/-- Including all collapsed segments leaves the entire diagonal unchanged. -/
theorem diagonal_mem_genuineSet {Γ : Set ℂ} {s : ℝ} (h : (s, s) ∈ sideSet Γ) :
    (s, s) ∈ genuineSet Γ := by
  rcases (sideSet_order h).1.eq_or_lt with he | hs
  · have h0 : 0 = s := he
    rw [← h0]
    exact genuineSet_zero Γ
  · exact ⟨h, Or.inl hs⟩

theorem diagonal_iff_square (Γ : Set ℂ) {s : ℝ} (hs : 0 < s) :
    (s, s) ∈ sideSet Γ ↔ InscribedSquare Γ s := by
  rw [mem_sideSet_iff hs, and_iff_right le_rfl]
  rfl

theorem genuine_diagonal_iff_square (Γ : Set ℂ) {s : ℝ} (hs : 0 < s) :
    (s, s) ∈ genuineSet Γ ↔ InscribedSquare Γ s :=
  ⟨fun h => (diagonal_iff_square Γ hs).mp h.1,
   fun h => ⟨(diagonal_iff_square Γ hs).mpr h, Or.inl hs⟩⟩

end PairedCuts
