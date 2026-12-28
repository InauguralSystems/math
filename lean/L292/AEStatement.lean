import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Topology.EMetricSpace.BoundedVariation
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

open Set MeasureTheory

namespace L292

/-- The almost-every-length assertion for a rectifiable Jordan curve.
Only the traversal on [0,1] is used. The exceptional set has Lebesgue
measure zero in the length variable. The four vertices are in rectangle
order, with no condition on their order along the curve. -/
def RectifiableAEPrescribedSide : Prop :=
  ∀ γ : ℝ → ℂ, ContinuousOn γ (Icc 0 1) → γ 0 = γ 1 →
    InjOn γ (Ico 0 1) → BoundedVariationOn γ (Icc 0 1) →
    ∀ᵐ s : ℝ ∂volume.restrict (Ioo 0 (Metric.diam (γ '' Icc 0 1))),
      ∃ A u v : ℂ, A ∈ γ '' Icc 0 1 ∧ A + u ∈ γ '' Icc 0 1 ∧
        A + u + v ∈ γ '' Icc 0 1 ∧ A + v ∈ γ '' Icc 0 1 ∧
        [A, A + u, A + u + v, A + v].Nodup ∧
        ‖u‖ = s ∧ v ≠ 0 ∧ inner ℝ u v = 0

end L292
