import L292.LocalDomainStatement

/-! # Part 2 of L292

First prove LocalDomainLemma as stated in LocalDomainStatement.
The target below has no domain hypothesis and no exceptional lengths.
-/

open Set

namespace L292

/-- Every side length strictly between zero and the diameter occurs
on every rectifiable simple closed plane curve. -/
def RectifiablePrescribedSide : Prop :=
  ∀ γ : ℝ → ℂ, ContinuousOn γ (Icc 0 1) → γ 0 = γ 1 →
    InjOn γ (Ico 0 1) → BoundedVariationOn γ (Icc 0 1) →
    ∀ s : ℝ, 0 < s → s < Metric.diam (γ '' Icc 0 1) →
      ∃ A u v : ℂ, A ∈ γ '' Icc 0 1 ∧ A + u ∈ γ '' Icc 0 1 ∧
        A + u + v ∈ γ '' Icc 0 1 ∧ A + v ∈ γ '' Icc 0 1 ∧
        [A, A + u, A + u + v, A + v].Nodup ∧
        ‖u‖ = s ∧ v ≠ 0 ∧ inner ℝ u v = 0

end L292
