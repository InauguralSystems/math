import Mathlib.Analysis.Calculus.ContDiff.Defs
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Topology.MetricSpace.Bounded
import Mathlib.Algebra.Ring.Periodic

namespace L292

/-- The first assertion of *Inscribed rectangles with a prescribed side*.
A regular C² traversal runs once around the Jordan curve in one period.
The four vertices are written in rectangle order, independently of their
order on the curve. Both edge vectors are nonzero since `s > 0` and `v ≠ 0`. -/
def SmoothPrescribedSide : Prop :=
  ∀ γ : ℝ → ℂ, ContDiff ℝ 2 γ → (∀ t, deriv γ t ≠ 0) →
    Function.Periodic γ 1 → Set.InjOn γ (Set.Ico 0 1) →
    ∀ s : ℝ, 0 < s → s < Metric.diam (Set.range γ) →
      ∃ A u v : ℂ, A ∈ Set.range γ ∧ A + u ∈ Set.range γ ∧
        A + u + v ∈ Set.range γ ∧ A + v ∈ Set.range γ ∧
        ‖u‖ = s ∧ v ≠ 0 ∧ inner ℝ u v = 0

end L292
