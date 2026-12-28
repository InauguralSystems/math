import L292.DomainStatement

/-! # Local form of the domain lemma

Only the restriction of the chord record to the compact set K is
required to be injective. There may be collisions elsewhere on the
same level, even between a point in K and a point outside K.
-/

open Set
open scoped NNReal

namespace L292

local notation "𝕋" => UnitAddCircle

/-- On a positive chord level below the diameter, any compact subset
with exactly one nonpolar complementary component contains a collision. -/
def LocalDomainLemma : Prop :=
  ∀ (γ : ℝ → ℂ) (L : ℝ≥0), LipschitzWith L γ → Function.Periodic γ 1 →
    InjOn γ (Ico 0 1) → ∀ s : ℝ, 0 < s → s < Metric.diam (range γ) →
    ∀ K : Set (𝕋 × 𝕋), IsCompact K → K ⊆ {p | ‖torusChord γ p‖ = s} →
      InjOn (chordRecord γ) K → ¬ ∃! U : Set (𝕋 × 𝕋), Nonpolar K U

/-- Restrict whole-level injectivity to the compact set in question. -/
theorem LocalDomainLemma.domainLemma (h : LocalDomainLemma) : DomainLemma := by
  intro γ L hl hp hi s hs hD hinj K hk hsub
  exact h γ L hl hp hi s hs hD K hk hsub (hinj.mono hsub)

end L292
