import L292.DomainStatement
import Mathlib.Topology.Algebra.Module.LocallyConvex
import Mathlib.Topology.UrysohnsLemma

/-! # Connected boundary of the extra domain in §6

The complement of the diagonal is an open cylinder. A circle map on
the torus constant on the diagonal lifts on this cylinder. A separation
of the frontier of O would give such a map with incompatible lifts on
the closures of O and U.
-/

open Set

namespace L292

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

private theorem lift_off_diagonal (g : T → 𝕋) (hg : Continuous g)
    (hd : ∀ a, g (a,a) = 0) :
    ∃ H : T → ℝ, ContinuousOn H (diagonal 𝕋)ᶜ ∧ ∀ p, (H p : 𝕋) = g p := by
  let q (p : ℝ × ℝ) : T := (p.1, (p.1 : 𝕋) + (p.2 : 𝕋))
  have hc : Continuous (fun x : ℝ => (x : 𝕋)) := AddCircle.continuous_mk' 1
  have hq : Continuous q := (hc.comp continuous_fst).prodMk
    ((hc.comp continuous_fst).add (hc.comp continuous_snd))
  have h0 (t : ℝ) : g (q (t,0)) = 0 := by simp only [q, AddCircle.coe_zero, add_zero, hd]
  have cov := AddCircle.isCoveringMap_coe (1 : ℝ)
  obtain ⟨h, ⟨hs, he⟩, _⟩ := cov.existsUnique_continuousMap_lifts
    ⟨g ∘ q, hg.comp hq⟩ (0,0) 0 ((AddCircle.coe_zero 1).trans (h0 0).symm)
  have eq (p : ℝ × ℝ) : (h p : 𝕋) = g (q p) := congrFun he p
  -- On the bottom edge the lift stays zero. The two vertical edges
  -- then agree as lifts with the same initial point.
  have bot : (fun t => h (t,0)) = fun _ => 0 := by
    refine cov.eq_of_comp_eq (h.continuous.comp (continuous_id.prodMk continuous_const))
      continuous_const (funext fun t => ?_) 0 hs
    exact (eq (t,0)).trans ((h0 t).trans (AddCircle.coe_zero 1).symm)
  have seam : (fun d => h (0,d)) = fun d => h (0+1,d) := by
    refine cov.eq_of_comp_eq (h.continuous.comp (continuous_const.prodMk continuous_id))
      (h.continuous.comp (continuous_const.prodMk continuous_id)) (funext fun d => ?_)
      0 (hs.trans (congrFun bot (0+1)).symm)
    change (h (0,d) : 𝕋) = (h (0+1,d) : 𝕋)
    simp only [eq, q, zero_add, AddCircle.coe_zero, AddCircle.coe_period]
  have hcurry : h.curry 0 = h.curry (0+1) := ContinuousMap.ext fun d => congrFun seam d
  have hfst := AddCircle.liftIco_continuous hcurry h.curry.continuous.continuousOn
  let rep (x : 𝕋) := (AddCircle.equivIco 1 0 x).val
  refine ⟨fun p => h (rep p.1, rep (p.2 - p.1)), ?_, ?_⟩
  · intro p hp
    have hn : p.2 - p.1 ≠ ((0 : ℝ) : 𝕋) := by
      rw [AddCircle.coe_zero, sub_ne_zero]
      exact fun e => hp (mem_diagonal_iff.mpr e.symm)
    have hrep : ContinuousAt rep (p.2 - p.1) :=
      continuous_subtypeVal.continuousAt.comp (AddCircle.continuousAt_equivIco 1 0 hn)
    exact ((hfst.comp continuous_fst).continuousAt.eval
      (hrep.comp (f := fun p : T => p.2 - p.1) (continuous_snd.sub continuous_fst).continuousAt)).continuousWithinAt
  · intro p
    simp only [eq, q, rep, AddCircle.coe_equivIco, add_sub_cancel, Prod.mk.eta]

theorem proper_frontier_nonempty {O : Set T} (hne : O.Nonempty)
    (hd : Disjoint O (diagonal 𝕋)) : (frontier O).Nonempty := by
  apply ne_empty_iff_nonempty.mp
  intro he
  rcases isClopen_iff.mp (isClopen_iff_frontier_eq_empty.mpr he) with h | h
  · exact hne.ne_empty h
  · exact disjoint_left.mp hd (h.symm ▸ mem_univ ((0 : 𝕋), (0 : 𝕋))) rfl

/-- If the frontier of O lies in the frontier of a second connected
domain U and their closures avoid the diagonal, it is connected. -/
theorem connected_extra_frontier {U O : Set T}
    (hU : IsConnected U) (hO : IsConnected O) (ho : IsOpen O)
    (hdis : Disjoint U O) (hu : Disjoint (closure U) (diagonal 𝕋))
    (hd : Disjoint (closure O) (diagonal 𝕋)) (hsub : frontier O ⊆ frontier U) :
    IsConnected (frontier O) := by
  classical
  refine ⟨proper_frontier_nonempty hO.1 (hd.mono_left subset_closure),
    isPreconnected_iff_subset_of_disjoint_closed.mpr ?_⟩
  intro E F hE hF hcover hempty
  by_contra! hn
  obtain ⟨a, ha, han⟩ := not_subset.mp hn.2
  obtain ⟨b, hb, hbn⟩ := not_subset.mp hn.1
  have hdj : Disjoint (frontier O ∩ E) (frontier O ∩ F) := by
    rintro s hs he x hx
    exact (show x ∈ (∅ : Set T) by
      rw [← hempty]; exact ⟨(hs hx).1, (hs hx).2, (he hx).2⟩).elim
  obtain ⟨f, he, hf, _⟩ := exists_continuous_zero_one_of_isClosed
    (isClosed_frontier.inter hE) (isClosed_frontier.inter hF) hdj
  have hfa : f a = 0 := he ⟨ha, (hcover ha).resolve_right han⟩
  have hfb : f b = 1 := hf ⟨hb, (hcover hb).resolve_left hbn⟩
  have hbdy (x) (hx : x ∈ frontier O) : (f x : 𝕋) = 0 := by
    rcases hcover hx with hxE | hxF
    · rw [show f x = 0 from he ⟨hx, hxE⟩, AddCircle.coe_zero]
    · rw [show f x = 1 from hf ⟨hx, hxF⟩, AddCircle.coe_period]
  let g (x : T) : 𝕋 := if x ∈ O then (f x : 𝕋) else 0
  have hg : Continuous g := Continuous.if hbdy
    ((AddCircle.continuous_mk' 1).comp f.continuous) continuous_const
  obtain ⟨H, hH, hproj⟩ := lift_off_diagonal g hg (fun t => ite_eq_right
    (fun ht => disjoint_left.mp hd (subset_closure ht) rfl))
  have cov := AddCircle.isCoveringMap_coe (1 : ℝ)
  have hau := frontier_subset_closure (hsub ha)
  have hao := frontier_subset_closure ha
  have hzero (x) (hx : x ∈ closure U) : (H x : 𝕋) = 0 :=
    (hproj x).trans (ite_eq_right (disjoint_left.mp (hdis.closure_left ho) hx))
  have hconst : EqOn H (fun _ => H a) (closure U) :=
    cov.eqOn_of_comp_eqOn hU.2.closure (hH.mono (disjoint_left.mp hu))
      continuousOn_const (fun x hx => (hzero x hx).trans (hzero a hau).symm) hau rfl
  have hfplus : EqOn H (fun x => f x + H a) (closure O) := by
    refine cov.eqOn_of_comp_eqOn hO.2.closure (hH.mono (disjoint_left.mp hd))
      (f.continuous.continuousOn.add continuousOn_const) ?_ hao (by simp [hfa])
    intro x hx
    change (H x : 𝕋) = ((f x + H a : ℝ) : 𝕋)
    rw [hproj, AddCircle.coe_add, hzero a hau, add_zero]
    by_cases hxo : x ∈ O
    · exact ite_eq_left hxo
    · exact (ite_eq_right hxo).trans (hbdy x (ho.frontier_eq.symm ▸ ⟨hx, hxo⟩)).symm
  have contra : f b + H a = H a := (hfplus (frontier_subset_closure hb)).symm.trans
    (hconst (frontier_subset_closure (hsub hb)))
  simp [hfb] at contra

end L292
