import L292.TorusArea
import Mathlib.Topology.EMetricSpace.BoundedVariation

/-! # The conditional finite-length statement and the domain lemma of §4

The open cylinder of distinct ordered parameters is the complement of the
diagonal in the parameter torus. When the two ends are joined along the
diagonal, the two polar domains become one (they may already coincide).
The other complementary domains are unchanged. -/

open Set
open scoped NNReal

namespace L292

local notation "𝕋" => UnitAddCircle

/-- On the level of positive length s this is the record of the paper
with both the direction vector and the midpoint projection multiplied by s. -/
noncomputable def chordRecord (γ : ℝ → ℂ) (p : 𝕋 × 𝕋) : ℂ × ℝ :=
  (torusChord γ p,
    inner ℝ (((torusEnds γ p).1 + (torusEnds γ p).2) / 2) (torusChord γ p))

/-- A complementary component missing the diagonal. For compact K off
the diagonal, these are exactly the domains with neither pole. -/
def Nonpolar (K U : Set (𝕋 × 𝕋)) : Prop :=
  (∃ x ∈ Kᶜ, U = connectedComponentIn Kᶜ x) ∧ Disjoint U (diagonal 𝕋)

/-- The hypothesis from §4. When the record is injective on the chord
level, no compact subset of it has exactly one nonpolar complementary domain. -/
def DomainLemma : Prop :=
  ∀ (γ : ℝ → ℂ) (L : ℝ≥0), LipschitzWith L γ → Function.Periodic γ 1 →
    InjOn γ (Ico 0 1) → ∀ s : ℝ, 0 < s → s < Metric.diam (range γ) →
    InjOn (chordRecord γ) {p | ‖torusChord γ p‖ = s} →
    ∀ K : Set (𝕋 × 𝕋), IsCompact K → K ⊆ {p | ‖torusChord γ p‖ = s} →
      ¬ ∃! U : Set (𝕋 × 𝕋), Nonpolar K U

/-- Part 2 of L292, conditional on the domain lemma. -/
def RectifiableSideOfDomainLemma : Prop :=
  DomainLemma →
  ∀ γ : ℝ → ℂ, ContinuousOn γ (Icc 0 1) → γ 0 = γ 1 →
    InjOn γ (Ico 0 1) → BoundedVariationOn γ (Icc 0 1) →
    ∀ s : ℝ, 0 < s → s < Metric.diam (γ '' Icc 0 1) →
      ∃ A u v : ℂ, A ∈ γ '' Icc 0 1 ∧ A + u ∈ γ '' Icc 0 1 ∧
        A + u + v ∈ γ '' Icc 0 1 ∧ A + v ∈ γ '' Icc 0 1 ∧
        [A, A + u, A + u + v, A + v].Nodup ∧
        ‖u‖ = s ∧ v ≠ 0 ∧ inner ℝ u v = 0

end L292
