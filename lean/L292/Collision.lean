import L292.Record
import Mathlib.Topology.Instances.Real.Lemmas

/-! # L292. Recovering a rectangle from two equal records -/

namespace L292

/-- The conclusion of the smooth statement for a given traversal and length. -/
def Rectangle (γ : ℝ → ℂ) (s : ℝ) : Prop :=
  ∃ A u v : ℂ, A ∈ Set.range γ ∧ A + u ∈ Set.range γ ∧
    A + u + v ∈ Set.range γ ∧ A + v ∈ Set.range γ ∧
    ‖u‖ = s ∧ v ≠ 0 ∧ inner ℝ u v = 0

/-- One choice of height makes the radial scale positive for every chord. -/
theorem exists_height {γ : ℝ → ℂ} (hc : Continuous γ) (hp : Function.Periodic γ 1) :
    ∃ H : ℝ, ∀ V ∈ Set.range γ, ∀ R ∈ Set.range γ,
      0 < H + inner ℝ ((V + R) / 2) (R - V) := by
  have hΓ := hp.compact_of_continuous one_ne_zero hc
  have hf : Continuous (fun p : ℂ × ℂ => -inner ℝ ((p.1 + p.2) / 2) (p.2 - p.1)) :=
    (((continuous_fst.add continuous_snd).div_const 2).inner (continuous_snd.sub continuous_fst)).neg
  obtain ⟨K, hK⟩ := ((hΓ.prod hΓ).image hf).bddAbove
  refine ⟨K + 1, fun V hV R hR => neg_lt_iff_pos_add.mp ?_⟩
  exact lt_of_le_of_lt (hK ⟨(V, R), ⟨hV, hR⟩, rfl⟩) (lt_add_one K)

/-- Without a rectangle, equal records at length `s` must have identical
ordered endpoints. The other possibility gives the rectangle `V, R, S, W`. -/
theorem records_injective {γ : ℝ → ℂ} {s H : ℝ} (hs : 0 < s)
    (hH : ∀ V ∈ Set.range γ, ∀ R ∈ Set.range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (h : ¬ Rectangle γ s) {V R W S : ℂ} (hV : V ∈ Set.range γ) (hR : R ∈ Set.range γ)
    (hW : W ∈ Set.range γ) (hS : S ∈ Set.range γ) (hVR : ‖R - V‖ = s) (hWS : ‖S - W‖ = s)
    (he : record H V R = record H W S) : (V, R) = (W, S) := by
  obtain ⟨hu, hv⟩ := record_collision hs hVR hWS (hH _ hV _ hR) (hH _ hW _ hS) he
  by_cases heq : W = V
  · subst W
    exact Prod.ext rfl (sub_left_inj.mp hu)
  exfalso
  refine h ⟨V, R - V, W - V, hV, ?_, ?_, ?_, hVR, sub_ne_zero.mpr heq, hv⟩
  · rwa [add_sub_cancel]
  · rw [hu, show V + (S - W) + (W - V) = S by ring]
    exact hS
  · rwa [add_sub_cancel]

end L292
