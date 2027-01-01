import PairedCuts.Geometry

/-!
# Reports on arbitrary ordered quadruples

A report uses all four vertices of a single candidate, with repetitions allowed.
The short length measures scale. The defect adds three lengths measuring unequal
sides, failure of parallelogram closure, and failure of orthogonality. The square
root gives the inner product term the same units as the other two.
-/

set_option autoImplicit false

open Set

namespace PairedCuts

/-- The shorter of the two candidate edges incident to A. -/
noncomputable def shortLength (A B D : ℂ) : ℝ := min ‖B - A‖ ‖D - A‖

/-- A nonnegative defect in length units. It can vanish on collapsed candidates. -/
noncomputable def squareError (A B C D : ℂ) : ℝ :=
  |‖B - A‖ - ‖D - A‖| + ‖C - (B + (D - A))‖ + Real.sqrt |inner ℝ (B - A) (D - A)|

/-- The difference between the coordinates is exactly the defect. -/
noncomputable def approxReport (A B C D : ℂ) : ℝ × ℝ :=
  (shortLength A B D + squareError A B C D, shortLength A B D)

/-- Allow every ordered quadruple on the set, including repeated vertices. -/
noncomputable def approxSet (Γ : Set ℂ) : Set (ℝ × ℝ) :=
  insert (0, 0) ((fun z : ℂ × ℂ × ℂ × ℂ => approxReport z.1 z.2.1 z.2.2.1 z.2.2.2) ''
    (Γ ×ˢ (Γ ×ˢ (Γ ×ˢ Γ))))

theorem approxSet_zero (Γ : Set ℂ) : (0, 0) ∈ approxSet Γ := Or.inl rfl

theorem approxReport_mem {Γ : Set ℂ} {A B C D : ℂ}
    (ha : A ∈ Γ) (hb : B ∈ Γ) (hc : C ∈ Γ) (hd : D ∈ Γ) :
    approxReport A B C D ∈ approxSet Γ :=
  Or.inr ⟨(A, B, C, D), ⟨ha, hb, hc, hd⟩, rfl⟩

theorem approxReport_gap (A B C D : ℂ) :
    (approxReport A B C D).1 - (approxReport A B C D).2 = squareError A B C D :=
  add_sub_cancel_left _ _

theorem squareError_nonneg (A B C D : ℂ) : 0 ≤ squareError A B C D :=
  add_nonneg (add_nonneg (abs_nonneg _) (norm_nonneg _)) (Real.sqrt_nonneg _)

theorem squareError_eq_zero_iff (A B C D : ℂ) :
    squareError A B C D = 0 ↔
      (‖B - A‖ = ‖D - A‖ ∧ C = B + (D - A)) ∧ inner ℝ (B - A) (D - A) = 0 := by
  unfold squareError
  rw [add_eq_zero_iff_of_nonneg (add_nonneg (abs_nonneg _) (norm_nonneg _)) (Real.sqrt_nonneg _),
    add_eq_zero_iff_of_nonneg (abs_nonneg _) (norm_nonneg _), Real.sqrt_eq_zero (abs_nonneg _),
    abs_eq_zero, abs_eq_zero, norm_eq_zero, sub_eq_zero, sub_eq_zero]

theorem approxSet_order {Γ : Set ℂ} {p : ℝ × ℝ} (hp : p ∈ approxSet Γ) :
    0 ≤ p.2 ∧ p.2 ≤ p.1 := by
  rcases hp with rfl | ⟨⟨A, B, C, D⟩, _, rfl⟩
  · exact ⟨le_rfl, le_rfl⟩
  · exact ⟨le_min (norm_nonneg _) (norm_nonneg _),
      le_add_of_nonneg_right (squareError_nonneg A B C D)⟩

theorem approxSet_compact {Γ : Set ℂ} (hc : IsCompact Γ) : IsCompact (approxSet Γ) := by
  have hu : Continuous (fun z : ℂ × ℂ × ℂ × ℂ => z.2.1 - z.1) :=
    continuous_snd.fst.sub continuous_fst
  have hv : Continuous (fun z : ℂ × ℂ × ℂ × ℂ => z.2.2.2 - z.1) :=
    continuous_snd.snd.snd.sub continuous_fst
  have hy := hu.norm.min hv.norm
  have hclose := (continuous_snd.snd.fst.sub (continuous_snd.fst.add hv)).norm
  have he := (((hu.norm.sub hv.norm).abs).add hclose).add (hu.inner (𝕜 := ℝ) hv).abs.sqrt
  exact ((hc.prod (hc.prod (hc.prod hc))).image ((hy.add he).prodMk hy)).insert (0, 0)

/-- On rectangles, the report reduces to the original ordered side pair. -/
theorem sideSet_subset_approx (Γ : Set ℂ) : sideSet Γ ⊆ approxSet Γ := by
  intro p hp
  rcases hp with rfl | ⟨⟨A, B, D⟩, ⟨⟨hA, hB, hD⟩, hC, ho, hle⟩, rfl⟩
  · exact approxSet_zero Γ
  · refine Or.inr ⟨(A, B, B + (D - A), D), ⟨hA, hB, hC, hD⟩, ?_⟩
    change inner ℝ (B - A) (D - A) = 0 at ho
    change ‖D - A‖ ≤ ‖B - A‖ at hle
    simp [approxReport, shortLength, squareError, min_eq_right hle, ho,
      abs_of_nonneg (sub_nonneg.mpr hle)]

theorem genuineSet_subset_approx (Γ : Set ℂ) : genuineSet Γ ⊆ approxSet Γ :=
  (genuineSet_subset Γ).trans (sideSet_subset_approx Γ)

/-- Zero defect at a positive scale forces four distinct vertices of one square. -/
theorem approx_diagonal_iff_square (Γ : Set ℂ) {s : ℝ} (hs : 0 < s) :
    (s, s) ∈ approxSet Γ ↔ InscribedSquare Γ s := by
  rw [← diagonal_iff_square Γ hs]
  refine ⟨?_, fun hp => sideSet_subset_approx Γ hp⟩
  rintro (h | ⟨⟨A, B, C, D⟩, ⟨hA, hB, hC, hD⟩, he⟩)
  · exact (hs.ne' (congrArg Prod.snd h)).elim
  · change (shortLength A B D + squareError A B C D, shortLength A B D) = (s, s) at he
    obtain ⟨hx, hy⟩ := Prod.mk.inj he
    obtain ⟨⟨hlen, rfl⟩, ho⟩ :=
      (squareError_eq_zero_iff A B C D).mp (add_eq_left.mp (hx.trans hy.symm))
    rw [shortLength, hlen, min_self] at hy
    exact Or.inr ⟨(A, B, D), ⟨⟨hA, hB, hD⟩, hC, ho, hlen.ge⟩,
      Prod.ext (hlen.trans hy) hy⟩

end PairedCuts
