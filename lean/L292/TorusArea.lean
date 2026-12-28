import L292.Collision
import L292.LipLoopArea
import L292.Period
import Mathlib.Analysis.Normed.Group.AddCircle
import Mathlib.Topology.Covering.AddCircle
import Mathlib.Topology.Homotopy.Lifting

/-!
# Area and winding of simple loops in the chord level on the parameter torus

A real lift of either parameter inherits the local Lipschitz condition,
since the covering is isometric on short intervals. Positive chord length
keeps the two lifts apart modulo one, giving equal increments on return.
-/

noncomputable section

namespace L292

open Set Function Isoperimetric
local notation "𝕋" => UnitAddCircle

/-- Ordered endpoints, using the representative of each parameter in [0,1). -/
def torusEnds (γ : ℝ → ℂ) (p : 𝕋 × 𝕋) : ℂ × ℂ :=
  (AddCircle.liftIco 1 0 γ p.1, AddCircle.liftIco 1 0 γ p.2)

/-- The oriented chord vector. -/
def torusChord (γ : ℝ → ℂ) (p : 𝕋 × 𝕋) : ℂ :=
  (torusEnds γ p).2 - (torusEnds γ p).1

/-- The point in the record plane corresponding to one parameter pair. -/
def torusPlot (H : ℝ) (γ : ℝ → ℂ) (p : 𝕋 × 𝕋) : Plane :=
  let z := record H (torusEnds γ p).1 (torusEnds γ p).2
  !₂[z.re, z.im]

variable {γ : ℝ → ℂ} {s H : ℝ}

lemma torusEnds_coe (hp : Periodic γ 1) (a b : ℝ) :
    torusEnds γ (a, b) = (γ a, γ b) := by
  simp only [torusEnds, AddCircle.liftIco_coe_apply_of_periodic hp]

lemma torusEnds_continuous (hc : Continuous γ) (hp : Periodic γ 1) :
    Continuous (torusEnds γ) := by
  have h := AddCircle.liftIco_continuous (hp 0).symm hc.continuousOn
  exact (h.comp continuous_fst).prodMk (h.comp continuous_snd)

lemma torusChord_continuous (hc : Continuous γ) (hp : Periodic γ 1) :
    Continuous (torusChord γ) :=
  (torusEnds_continuous hc hp).snd.sub (torusEnds_continuous hc hp).fst

lemma torusEnds_swap (γ : ℝ → ℂ) (p : 𝕋 × 𝕋) :
    torusEnds γ p.swap = (torusEnds γ p).swap := rfl

lemma torusChord_swap (γ : ℝ → ℂ) (p : 𝕋 × 𝕋) :
    torusChord γ p.swap = -torusChord γ p := by
  rw [torusChord, torusEnds_swap, torusChord, neg_sub]
  rfl

lemma torusChord_diag (γ : ℝ → ℂ) (a : 𝕋) : torusChord γ (a, a) = 0 := sub_self _

lemma torusEnds_mem_range (γ : ℝ → ℂ) (p : 𝕋 × 𝕋) :
    (torusEnds γ p).1 ∈ range γ ∧ (torusEnds γ p).2 ∈ range γ :=
  ⟨⟨(AddCircle.equivIco 1 0 p.1).val, rfl⟩, ⟨(AddCircle.equivIco 1 0 p.2).val, rfl⟩⟩

lemma torusEnds_injective (hi : InjOn γ (Ico 0 1)) : Injective (torusEnds γ) := by
  have hinj : Injective (AddCircle.liftIco 1 0 γ) := by
    intro x y h
    apply (AddCircle.equivIco 1 0).injective
    apply Subtype.ext
    have hm (u : 𝕋) : (AddCircle.equivIco 1 0 u).val ∈ Ico 0 1 := by
      simpa only [zero_add] using (AddCircle.equivIco 1 0 u).property
    exact hi (hm x) (hm y) h
  intro p q h
  exact Prod.ext (hinj (congrArg Prod.fst h)) (hinj (congrArg Prod.snd h))

/-- In the absence of a rectangle the record is one-to-one on the chord level. -/
theorem torus_plot_injective (hi : InjOn γ (Ico 0 1)) (hs : 0 < s)
    (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (h : ¬ Rectangle γ s) :
    InjOn (torusPlot H γ) {p | ‖torusChord γ p‖ = s} := by
  intro p hp q hq he
  obtain ⟨hV, hR⟩ := torusEnds_mem_range γ p
  obtain ⟨hW, hS⟩ := torusEnds_mem_range γ q
  apply torusEnds_injective hi
  exact records_injective hs hH h hV hR hW hS hp hq
    (Complex.ext (congrArg (fun z : Plane => z 0) he) (congrArg (fun z : Plane => z 1) he))

/-- A path on the unit circle has a real lift which retains its local
Lipschitz bound on a sufficiently short neighborhood of each point. -/
theorem exists_locallyLipschitz_circle_lift {f : ℝ → 𝕋} (hf : LocallyLipschitz f) :
    ∃ g : ℝ → ℝ, LocallyLipschitz g ∧ ∀ t, (g t : 𝕋) = f t := by
  obtain ⟨x, _, hx⟩ := AddCircle.eq_coe_Ico (f 0)
  obtain ⟨g, ⟨_, hg⟩, _⟩ := (AddCircle.isCoveringMap_coe (1 : ℝ)).existsUnique_continuousMap_lifts
    (⟨f, hf.continuous⟩ : C(ℝ, 𝕋)) 0 x hx
  have hl (t : ℝ) : (g t : 𝕋) = f t := congrFun hg t
  refine ⟨g, ?_, hl⟩
  intro t
  obtain ⟨K, U, hU, hK⟩ := hf t
  have hb := g.continuous.continuousAt.preimage_mem_nhds
    (Metric.ball_mem_nhds (g t) (show (0 : ℝ) < 1 / 4 by norm_num))
  refine ⟨K, U ∩ g ⁻¹' Metric.ball (g t) (1 / 4), Filter.inter_mem hU hb, ?_⟩
  apply LipschitzOnWith.of_dist_le_mul
  intro a ha b hb
  have hd : |g a - g b| ≤ |(1 : ℝ)| / 2 := by
    rw [← Real.dist_eq, abs_one]
    have ha' : dist (g a) (g t) < 1 / 4 := ha.2
    have hb' : dist (g b) (g t) < 1 / 4 := hb.2
    exact (dist_triangle_right _ _ (g t)).trans ((add_lt_add ha' hb').le.trans (by norm_num))
  rw [Real.dist_eq, ← (AddCircle.norm_coe_eq_abs_iff 1 one_ne_zero).mpr hd,
    AddCircle.coe_sub, hl, hl, ← dist_eq_norm]
  exact hK.dist_le_mul a ha.1 b hb.1

lemma torusPlot_comp (H : ℝ) (γ : ℝ → ℂ) (p : ℝ → 𝕋 × 𝕋) :
    torusPlot H γ ∘ p =
      plot H (fun t => (torusEnds γ (p t)).1) (fun t => (torusEnds γ (p t)).2) := rfl

/-- A simple locally Lipschitz loop in the positive chord level has a simple
record enclosing zero, with fixed area and unit winding up to sign.
The record path is the endpoint plot by `torusPlot_comp`. -/
theorem torus_loop_area (hγ : ContDiff ℝ 2 γ) (hp : Periodic γ 1) (hi : InjOn γ (Ico 0 1))
    (hs : 0 < s) (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (h : ¬ Rectangle γ s) {p : ℝ → 𝕋 × 𝕋} (hl : LocallyLipschitz p)
    (hc : p 0 = p 1) (hinj : InjOn p (Ico 0 1)) (hn : ∀ t, ‖torusChord γ (p t)‖ = s) :
    RectifiableJordan (torusPlot H γ ∘ p) ∧ (0 : Plane) ∈ enclosed (torusPlot H γ ∘ p) ∧
      area (torusPlot H γ ∘ p) = H * s ^ 2 * Real.pi ∧
      (MovingSofa.curveWinding zero_le_one (fun t => torusPlot H γ (p t)) 0 = 1 ∨
       MovingSofa.curveWinding zero_le_one (fun t => torusPlot H γ (p t)) 0 = -1) := by
  obtain ⟨a, ha, hA⟩ := exists_locallyLipschitz_circle_lift
    (LipschitzWith.prod_fst.locallyLipschitz.comp hl)
  obtain ⟨b, hb, hB⟩ := exists_locallyLipschitz_circle_lift
    (LipschitzWith.prod_snd.locallyLipschitz.comp hl)
  have hE (t : ℝ) : (γ (a t), γ (b t)) = torusEnds γ (p t) := by
    rw [← torusEnds_coe hp, hA, hB]
    rfl
  have hn' (t : ℝ) : ‖γ (b t) - γ (a t)‖ = s := by
    have ht := hn t
    rw [torusChord, ← hE] at ht
    exact ht
  have hne (t : ℝ) : γ (a t) ≠ γ (b t) := by
    intro he
    exact hs.ne (by simpa only [he, sub_self, norm_zero] using hn' t)
  have hclose : (γ (a 1), γ (b 1)) = (γ (a 0), γ (b 0)) := by rw [hE, hE, hc]
  obtain ⟨n, ha1, hb1⟩ :=
    equal_turns hp hi (ha.continuous.prodMk hb.continuous) hne (T := 1) hclose
  have hγ₁ : ContDiff ℝ 1 γ := hγ.of_le (by decide)
  have hplot : plot H (γ ∘ a) (γ ∘ b) = torusPlot H γ ∘ p := by
    funext t
    rw [Function.comp_apply, torusPlot, ← hE]
    rfl
  have hpc : plot H (γ ∘ a) (γ ∘ b) 0 = plot H (γ ∘ a) (γ ∘ b) 1 := by
    rw [hplot, Function.comp_apply, Function.comp_apply, hc]
  have hpi : InjOn (plot H (γ ∘ a) (γ ∘ b)) (Ico 0 1) := by
    rw [hplot]
    exact (torus_plot_injective hi hs hH h).comp hinj (fun t _ => hn t)
  have result := loop_area_lip (hγ₁.locallyLipschitz.comp ha) (hγ₁.locallyLipschitz.comp hb) hs
    (fun t => hH _ (mem_range_self _) _ (mem_range_self _)) hn'
    (chord_action_lip hγ₁ hp ha hb ha1 hb1) hpc hpi
  rw [hplot] at result
  exact result

end L292
