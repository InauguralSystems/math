import L292.Smooth
import L292.ContinuousAction
import L292.ThreeDomains
import L292.IsolatedVisits
import L292.PartnerNormal
import L292.MeshPacking
import L292.SwapPacking
import L292.BoundaryLevel

/-! # The finite-length argument of §§6–7 given the domain lemma

For a fixed side length, the set we pack is the frontier of the union
of the extra domain with its swap. No exceptional lengths are discarded.
The almost-everywhere statements here concern lines of the parameter grid.
-/

open Set MeasureTheory
open scoped NNReal

namespace L292

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

variable {γ : ℝ → ℂ} {L : ℝ≥0} {s : ℝ}

private theorem chordRecord_injective (hc : Continuous γ) (hp : Function.Periodic γ 1)
    (hi : InjOn γ (Ico 0 1)) (hs : 0 < s) (hn : ¬ Rectangle γ s) :
    InjOn (chordRecord γ) {p | ‖torusChord γ p‖ = s} := by
  obtain ⟨H, hH⟩ := exists_height hc hp
  intro p h q h' he
  apply torus_plot_injective hi hs hH hn h h'
  have eq : record H (torusEnds γ p).1 (torusEnds γ p).2 =
      record H (torusEnds γ q).1 (torusEnds γ q).2 :=
    congrArg (fun z : ℂ × ℝ => Real.sqrt (H + z.2) • z.1) he
  simp only [torusPlot, eq]

private theorem swap_level {E : Set T} (he : E ⊆ {p | ‖torusChord γ p‖ = s}) :
    Prod.swap ⁻¹' E ⊆ {p | ‖torusChord γ p‖ = s} := by
  intro p hp
  have hs : ‖torusChord γ p.swap‖ = s := he hp
  simpa only [mem_ofPred_eq, torusChord_swap, norm_neg] using hs

/-- On the extra frontier, countably many exceptional lines from §6 and
a null set of lines from §7 suffice for the two-partner bound. -/
theorem ThreeDomains.ae_vertical {K U V O : Set T} (h : ThreeDomains K U V O)
    (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1) (hi : InjOn γ (Ico 0 1))
    (hv : ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1), deriv γ a ≠ 0)
    (hs : 0 < s) (hK : K ⊆ {p | ‖torusChord γ p‖ = s}) :
    ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1),
      ∃ b c : 𝕋, ∀ y : 𝕋, ((a : 𝕋), y) ∈ frontier O → y = b ∨ y = c := by
  have ha := ae_nonisolated h.closed h.openU h.openV h.openO h.connU h.connV h.connO
    h.disjUV h.disjUO h.disjVO h.frontU h.frontV h.frontO h.disjOK
  filter_upwards [ha, ae_normal_partners hl hp hi hv hs] with a hacc hnorm
  obtain ⟨b, c, hbc⟩ := hnorm
  refine ⟨b, c, fun y hy => ?_⟩
  obtain ⟨t, _, rfl⟩ := AddCircle.eq_coe_Ico y
  apply hbc t
  intro ε hε
  obtain ⟨z, hn, hz, hk⟩ := hacc t hy ε hε
  refine ⟨z, hn, hz, ?_⟩
  have eq : ‖torusChord γ (a,z)‖ = s := hK hk
  simpa only [torusChord, torusEnds_coe hp] using eq

theorem ThreeDomains.packing {K U V O : Set T} (h : ThreeDomains K U V O)
    (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1) (hi : InjOn γ (Ico 0 1))
    (hv : ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1), deriv γ a ≠ 0)
    (hs : 0 < s) (hK : K ⊆ {p | ‖torusChord γ p‖ = s}) (hc : IsConnected (frontier O)) :
    FinePacking (frontier O) := by
  refine boundary_finePacking hc (h.ae_vertical hl hp hi hv hs hK) ?_
  have he : Prod.swap ⁻¹' frontier O = frontier (Prod.swap ⁻¹' O) :=
    (Homeomorph.prodComm 𝕋 𝕋).preimage_frontier O
  have hh := h.swap.ae_vertical hl hp hi hv hs (swap_level hK)
  rw [← he] at hh
  exact hh

/-- The Lipschitz step. A chord longer than s and the diagonal lie in
different components by the intermediate value theorem. The only input
about the number of other components is the explicit hypothesis hd. -/
theorem rectangle_of_domain_lemma (hd : DomainLemma)
    (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1) (hi : InjOn γ (Ico 0 1))
    (hv : ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1), deriv γ a ≠ 0)
    (hs : 0 < s) (hD : s < Metric.diam (range γ)) : Rectangle γ s := by
  by_contra hn
  let f (p : T) := ‖torusChord γ p‖
  let X := {p | f p = s}
  have hc : Continuous f := (torusChord_continuous hl.continuous hp).norm
  have hf (a : 𝕋) : f (a,a) = 0 := by simp only [f, torusChord_diag, norm_zero]
  have hdiag : Disjoint X (diagonal 𝕋) := by
    rw [disjoint_left]
    rintro ⟨a,b⟩ hx h
    obtain rfl : a = b := h
    exact hs.ne ((hf a).symm.trans hx)
  obtain ⟨x, hx⟩ := larger_chord hp hD
  have hx' : x ∉ X := fun e => hx.ne' e
  have hsep : ((0 : 𝕋), (0 : 𝕋)) ∉ connectedComponentIn Xᶜ x := by
    intro h
    obtain ⟨p, hmem, he⟩ := isPreconnected_connectedComponentIn.intermediate_value
      h (mem_connectedComponentIn (show x ∈ Xᶜ from hx')) hc.continuousOn
      (show s ∈ Icc (f (0,0)) (f x) from ⟨(hf 0).le.trans hs.le, hx.le⟩)
    exact connectedComponentIn_subset _ _ hmem he
  have hinj := chordRecord_injective hl.continuous hp hi hs hn
  obtain ⟨K, U, V, O, hK, h, hcl, hconn⟩ := exists_three_domains
    (isClosed_eq hc continuous_const) hdiag hx' hsep (hd γ L hl hp hi s hs hD hinj)
  have hP := h.packing hl hp hi hv hs hK hconn
  obtain ⟨r, hr, hswap, hz, hbig, heq, hsub⟩ := boundary_level h.openO h.connO.1 hcl hs
  have hW : FinePacking (frontier (O ∪ Prod.swap ⁻¹' O)) :=
    swap_finePacking hP (heq.symm.subset.trans hsub)
  have hlevel : frontier O ⊆ X := h.frontO.trans hK
  apply hn
  refine rectangle_of_packing hl.locallyLipschitz (chord_action_lipschitz hl hp)
    hp hi hs hr hswap hz hbig (hsub.trans (union_subset hlevel (swap_level hlevel))) ?_
  rw [← heq] at hW
  exact hW

end L292
