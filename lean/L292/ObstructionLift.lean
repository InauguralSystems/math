import Mathlib.Analysis.Normed.Group.AddCircle
import Mathlib.Topology.Covering.AddCircle
import Mathlib.Topology.Homotopy.Lifting
import Mathlib.Topology.TietzeExtension
import Mathlib.Tactic.Linarith

/-! # L292. A lifting obstruction on a cylinder

A circle-valued map on a sublevel has opposite degrees on the boundary circles.
A real lift on the level would fill in the superlevel by Tietze extension,
producing a homotopy between these two boundary values.
-/

namespace L292

open scoped unitInterval
local notation "𝕋" => UnitAddCircle

/-- Subtracting the initial map from a homotopy gives a homotopy starting at
zero. Its final map lifts, so it cannot go twice around the circle. -/
private theorem no_double_turn {H : I × 𝕋 → 𝕋} (hc : Continuous H) (z : 𝕋)
    (he : ∀ a, H (1, a) - H (0, a) = (a - z) + (a - z)) : False := by
  let D : C(I × 𝕋, 𝕋) :=
    ⟨fun p => H p - H (0, p.2), hc.sub (hc.comp (continuous_const.prodMk continuous_snd))⟩
  let f : C(𝕋, ℝ) := .const _ 0
  have h0 (a : 𝕋) : D (0, a) = (f a : 𝕋) := by simp [D, f]
  have cov := AddCircle.isCoveringMap_coe (1 : ℝ)
  let G := cov.liftHomotopy D f h0
  have hG (a : 𝕋) : (G (1, a) : 𝕋) = (a - z) + (a - z) :=
    (congrFun (cov.liftHomotopy_lifts D f h0) (1, a)).trans (he a)
  -- On the real line the difference of two lifts is constant.
  let d (t : ℝ) := G (1, (t : 𝕋) + z) - (t + t)
  have hm : Continuous ((↑) : ℝ → 𝕋) := AddCircle.continuous_mk' _
  have hd : Continuous d := (G.continuous.comp
    (continuous_const.prodMk (hm.add continuous_const))).sub (continuous_id.add continuous_id)
  have hz (t : ℝ) : (d t : 𝕋) = 0 := by
    unfold d
    rw [AddCircle.coe_sub, hG, add_sub_cancel_right,
      AddCircle.coe_add, sub_self]
  have h := cov.const_of_comp hd (fun x y => (hz x).trans (hz y).symm) 0 1
  simp only [d, AddCircle.coe_period, AddCircle.coe_zero] at h
  linarith

/-- The sublevel contains both ends of the cylinder. Opposite winding on
these ends obstructs a continuous real lift on the intervening level. -/
theorem no_lift_on_cylinder_level {r : I × 𝕋 → ℝ} (hr : Continuous r) {s : ℝ}
    (h0 : ∀ a, r (0, a) ≤ s) (h1 : ∀ a, r (1, a) ≤ s) {F : I × 𝕋 → 𝕋}
    (hF : ContinuousOn F {p | r p ≤ s}) (z : 𝕋)
    (he : ∀ a, F (1, a) - F (0, a) = (a - z) + (a - z)) :
    ¬ ∃ g : I × 𝕋 → ℝ, ContinuousOn g {p | r p = s} ∧
      ∀ p, r p = s → (g p : 𝕋) = F p := by
  rintro ⟨g, hg, hl⟩
  have hc : IsClosed {p | r p = s} := isClosed_eq hr continuous_const
  obtain ⟨G, hG⟩ := ContinuousMap.exists_restrict_eq hc ⟨_, hg.domRestrict⟩
  let H (p : I × 𝕋) := if r p ≤ s then F p else (G p : 𝕋)
  have hH : Continuous H := by
    have hm : Continuous ((↑) : ℝ → 𝕋) := AddCircle.continuous_mk' _
    refine continuous_if_le hr continuous_const hF (hm.comp G.continuous).continuousOn ?_
    intro p hp
    have e : G p = g p := DFunLike.congr_fun hG ⟨p, hp⟩
    exact (hl p hp).symm.trans (congrArg ((↑) : ℝ → 𝕋) e.symm)
  apply no_double_turn hH z
  intro a
  simpa only [H, ite_eq_left (h0 a), ite_eq_left (h1 a)] using he a

end L292
