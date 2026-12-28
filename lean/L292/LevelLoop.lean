import L292.ChainLimit
import L292.Obstruction
import L292.SimpleLoop

/-! # A minimizing loop on a symmetric level of the parameter torus

The test function is antisymmetric under exchange of the two endpoints.
On its real cover we can minimize with a metric for which exchange and
reversal together preserve speed.
-/

open Set
namespace L292

local notation "𝕋" => UnitAddCircle

/-- A rectifiable Jordan loop on the level, in a locally Lipschitz
parametrization extended along the level to all real times. -/
structure LevelLoop (r : 𝕋 × 𝕋 → ℝ) (s : ℝ) (p : ℝ → 𝕋 × 𝕋) : Prop where
  lip : LocallyLipschitz p
  closed : p 0 = p 1
  simple : InjOn p (Ico 0 1)
  level : ∀ t, r (p t) = s

variable {r : 𝕋 × 𝕋 → ℝ} {s : ℝ}

theorem LevelLoop.swap {p : ℝ → 𝕋 × 𝕋} (h : LevelLoop r s p)
    (hsym : ∀ x, r x.swap = r x) : LevelLoop r s (fun t => (p t).swap) := by
  refine ⟨?_, congrArg Prod.swap h.closed, ?_, fun t => (hsym _).trans (h.level t)⟩
  · exact (LipschitzWith.prod_snd.prodMk LipschitzWith.prod_fst).locallyLipschitz.comp h.lip
  · exact fun x hx y hy e => h.simple hx hy (congrArg Prod.swap e)

namespace Separator

/-- Restrict the test function to the level subtype for the metric construction. -/
theorem level_minimum (hr : Continuous r)
    (hswap : ∀ p, r p.swap = r p) (hdiag : ∀ x, r (x,x) = 0)
    (hs : 0 < s) (hbig : ∃ p, s < r p)
    (hp : LinearPacking {p // r p = s}) :
    ∃ (F : {p // r p = s} → 𝕋) (D : ℝ) (w : ℝ → Cover F),
      (∀ p : {p // r p = s}, F ⟨p.val.swap, (hswap _).trans p.property⟩ = -F p) ∧
      0 < D ∧ point (w 0) = point (w 1) ∧ angle (w 0) ≠ angle (w 1) ∧
      (∀ x y, dist (w x) (w y) ≤ D * dist x y) ∧
      ∀ (C : ℝ) (v : ℝ → Cover F), point (v 0) = point (v 1) →
        angle (v 0) ≠ angle (v 1) → (∀ x y, dist (v x) (v y) ≤ C * dist x y) → D ≤ C := by
  classical
  obtain ⟨f, L, hf, hl, hn⟩ := circle_obstruction r hr hswap hdiag s hs hbig
  let X := {p | r p = s}
  have hx : IsCompact X := (isClosed_eq hr continuous_const).isCompact
  let _ : CompactSpace X := isCompact_iff_compactSpace.mp hx
  let F (p : X) := f p.val
  have hl' (x y : X) : dist (F x) (F y) ≤ L * dist x y :=
    hl x.val x.property y.val y.property
  have hn' : ¬ ∃ g : X → ℝ, Continuous g ∧ ∀ x, (g x : 𝕋) = F x := by
    rintro ⟨g, hg, he⟩
    let G (p : 𝕋 × 𝕋) := if h : p ∈ X then g ⟨p,h⟩ else 0
    have heq (p : 𝕋 × 𝕋) (h : p ∈ X) : G p = g ⟨p,h⟩ := by simp [G, h]
    apply hn
    refine ⟨G, continuousOn_iff_continuous_domRestrict.mpr ?_, fun p h => ?_⟩
    · exact hg.congr fun p => (heq p p.property).symm
    · rw [heq p h]
      exact he ⟨p,h⟩
  obtain ⟨D, w, hw⟩ := shortest_loop hp hl' hn'
  exact ⟨F, D, w, fun p => hf p.val p.property, hw⟩

/-- Minimize once. If the minimizing loop meets its endpoint swap, we
can reverse and swap the intervening arc. This keeps the lifted speed
bound and the change of sheet, so the modified loop is also simple. -/
theorem stable_level_loop (hr : Continuous r) (hswap : ∀ p, r p.swap = r p)
    (hdiag : ∀ x, r (x,x) = 0) (hs : 0 < s) (hbig : ∃ p, s < r p)
    (hp : LinearPacking {p // r p = s}) :
    ∃ p, LevelLoop r s p ∧
      ∀ a b : ℝ, 0 ≤ a → a < b → b ≤ 1 → p a = (p b).swap →
        ∃ q, LevelLoop r s q ∧ (∀ t, t ≤ a ∨ b ≤ t → q t = p t) ∧
          (∀ t ∈ Icc a b, q t = (p (a + b - t)).swap) := by
  obtain ⟨F, D, w, hF, hD, he, ha, hb, hm⟩ := level_minimum hr hswap hdiag hs hbig hp
  let base (v : ℝ → Cover F) (t : ℝ) := (point (v t)).val
  have loop (v : ℝ → Cover F) (he' : point (v 0) = point (v 1))
      (ha' : angle (v 0) ≠ angle (v 1))
      (hb' : ∀ x y, dist (v x) (v y) ≤ D * dist x y) : LevelLoop r s (base v) := by
    have hi := simple_minimal_loop hD he' ha' hb' hm
    refine ⟨?_, congrArg Subtype.val he', fun _ hx _ hy e => hi hx hy (Subtype.ext e),
      fun t => (point (v t)).property⟩
    apply LipschitzWith.locallyLipschitz (K := ⟨D,hD.le⟩)
    refine LipschitzWith.of_dist_le_mul fun x y => ?_
    have hxy := hb' x y
    rw [cover_dist, max_le_iff] at hxy
    exact hxy.1
  refine ⟨base w, loop w he ha hb, ?_⟩
  intro a b h0 hab h1 h
  let S (p : {p // r p = s}) : {p // r p = s} :=
    ⟨p.val.swap, (hswap _).trans p.property⟩
  have hS : Isometry S := by
    apply isometry_iff_dist_eq.mpr
    intro p q
    change dist p.val.swap q.val.swap = dist p.val q.val
    rw [Prod.dist_eq, Prod.dist_eq (x := p.val), max_comm]
    rfl
  obtain ⟨v, hve, hva, hvb, hv, hv'⟩ :=
    reflect_subarc he ha hb hS rfl hF h0 hab h1 (Subtype.ext h)
  exact ⟨base v, loop v hve hva hvb, fun t ht => congrArg Subtype.val (hv t ht),
    fun t ht => congrArg Subtype.val (hv' t ht)⟩

end Separator
end L292

/-- info: 'L292.Separator.stable_level_loop' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.Separator.stable_level_loop
