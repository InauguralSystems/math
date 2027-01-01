import PairedCuts

/-! Controls on the actual metric and algebraic definitions. -/
open PairedCuts Set
set_option autoImplicit false

example (z : ℂ) : approxReport z z z z = (0,0) := by
  simp [approxReport, shortLength, squareError]

example : approxReport 0 1 (1 + Complex.I) Complex.I = (1,1) := by
  have h : inner ℝ (1 : ℂ) Complex.I = 0 := by simp
  simp [approxReport, shortLength, squareError, h]

-- Equal adjacent lengths, but both edges point in the same direction.
example : shortLength 0 1 1 = 1 ∧ squareError 0 1 2 1 ≠ 0 := by
  rw [Ne, squareError_eq_zero_iff]
  simp [shortLength]

-- A closed target must be nonempty for real-valued infDist.
example : nearbyReport ∅ 0 1 (1 + Complex.I) Complex.I = (1,1) ∧
    ¬ InscribedSquare ∅ 1 := by
  have h : inner ℝ (1 : ℂ) Complex.I = 0 := by simp
  simp [nearbyReport, nearbyError, shortLength, squareError, h, InscribedSquare,
    InscribedRectangle, Metric.infDist_empty]

-- Scale and error computed on different records can give a false success.
example : (∃ p ∈ ({((1:ℝ),1/2), (0,0)} : Set (ℝ × ℝ)), p.2 ≥ 1/2) ∧
    (∃ p ∈ ({((1:ℝ),1/2), (0,0)} : Set (ℝ × ℝ)), p.1 - p.2 = 0) ∧
    ¬ ∃ p ∈ ({((1:ℝ),1/2), (0,0)} : Set (ℝ × ℝ)), p.2 ≥ 1/2 ∧ p.1 - p.2 = 0 := by
  norm_num [Set.mem_insert_iff]

-- The actual continuous interval trace meets the compactness requirement.
example {γ : ℝ → ℂ} (hc : ContinuousOn γ (Icc 0 1)) {a : ℝ} (ha : 0 < a) :
    (∀ ε : ℝ, 0 < ε → ∃ b : Batch, b.errorMean (γ '' Icc 0 1) ≤ ε ∧
      a - ε ≤ b.sizeMean) ↔ ∃ t, a ≤ t ∧ InscribedSquare (γ '' Icc 0 1) t :=
  batch_criterion (isCompact_Icc.image_of_continuousOn hc)
    ⟨γ 0, 0, ⟨le_rfl, zero_le_one⟩, rfl⟩ ha
