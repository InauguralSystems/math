import L292.DomainRecord
import L292.GridArea
import L292.GridTurn
import L292.GridTest
import L292.GridDegree
import L292.TorusDuality

/-! # The local domain lemma of §§4–5

The signed area of the planar record is zero by cancellation of the
chord action. If its restriction to K were injective, the nonzero
boundary class would instead force a nonzero signed area.
-/

open Set MeasureTheory
namespace L292
open Grid

local notation "𝕋" => UnitAddCircle

/-- Injectivity on K alone rules out a unique nonpolar complementary
domain. No assertion about injectivity outside K enters the argument. -/
theorem local_domain_lemma : LocalDomainLemma := by
  intro γ L hl hp hi s hs _hD K hk hK hinj hu
  have hd : Disjoint K (diagonal 𝕋) := by
    rw [disjoint_left]
    rintro ⟨a,b⟩ h hdiag
    obtain rfl : a = b := hdiag
    have e : ‖torusChord γ (a,a)‖ = s := hK h
    rw [torusChord_diag, norm_zero] at e
    exact hs.ne e
  obtain ⟨U,hU⟩ := hu.exists
  obtain ⟨ho,hne,hsub,hdis,hsep⟩ := nonpolar_data hk.isClosed hd hU
  have hdiag := hsep.mono_left (subset_union_left (s := closure U) (t := K))
  -- Choose the same radial record as in the proof for smooth curves.
  obtain ⟨H,hH⟩ := exists_height hl.continuous hp
  have hc := plot_continuous H hl.continuous hp
  have hn := plot_ne_zero hi hH
  have hz : 0 ∉ Grid.plot H γ '' K := by
    rintro ⟨p,hm,he⟩
    exact hn p (disjoint_left.mp hd hm) he
  obtain ⟨B,hB⟩ := record_lipschitz hl hp hH
  rw [← plane_plot H hp] at hB
  -- The two-circle bound makes the source and target exceptional sets null.
  have hnull : volume {p : ℝ × ℝ | point p.1 p.2 ∈ K} = 0 :=
    measure_mono_null (fun _ hm => hK hm) (chord_null hl.continuous hp hi s)
  -- §§4–5. The angle sums stabilize almost everywhere with integral zero.
  have harea := area_zero hl hp hi hs hH hk.isClosed hdiag hsub hnull hK
  rw [← plane_plot H hp] at harea
  obtain ⟨g,hg,hlim,hint⟩ := turn_L1 hB hk.isClosed hsub hnull harea
  -- The only possible nonpolar direction class must carry the test winding.
  obtain ⟨y,hy,hclasses,hgen⟩ := torus_duality hk hd hu hc.continuousOn hn
    (plot_injective hs hH hK hinj) (fun a => plot_swap hH (a,a + ((1/2 : ℝ) : 𝕋)))
  obtain ⟨f,h,v,hf,hf₀,htest⟩ := test_map ho hne hsub hk.isClosed hdis hsep
  obtain ⟨m,n,hlog⟩ := hgen f (continuousOn_of_forall_continuousAt hf) (fun p _ => hf₀ p)
  have ht := turn_zero hB hn hdiag
  have hy' := detected hk hsub hc hB hz hy ht hf htest hlog
  exact degree_contradiction hk hsub hc hB hz hy ht hy' hclasses
    (plot_image_null hB hnull) hg hlim hint

end L292

/-- info: 'L292.local_domain_lemma' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.local_domain_lemma
