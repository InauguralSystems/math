import L292.LogClass
import Mathlib.Analysis.Convex.Contractible
import Mathlib.Topology.Algebra.Module.LocallyConvex
import Mathlib.Topology.MetricSpace.Thickening

/-! # Lifting on narrow strips

Extend the function to the plane and contract a sufficiently narrow
strip horizontally. This reduces the lift to the components of an open
subset of a line, where the logarithm always exists.
-/

open Set Complex

namespace L292

/-- On an open subset of a line, choose a branch on each open interval. -/
theorem log_on_line {S : Set ℝ} {f : ℝ → ℂ} (ho : IsOpen S)
    (hc : ContinuousOn f S) (hn : ∀ x ∈ S, f x ≠ 0) : HasLog S f := by
  have localLift (U : Set ℝ) : ∃ l, IsOpen U → IsConnected U → U ⊆ S →
      ContinuousOn l U ∧ ∀ z ∈ U, exp (l z) = f z := by
    by_cases h : IsOpen U ∧ IsConnected U ∧ U ⊆ S
    · have hs : IsSimplyConnected U := by
        have : ContractibleSpace U :=
          (convex_iff_ordConnected.mpr h.2.1.2.ordConnected).contractibleSpace h.2.1.1
        unfold IsSimplyConnected
        infer_instance
      obtain ⟨l, hl, he⟩ := exists_continuousOn_eqOn_exp_comp hs h.1 (hc.mono h.2.2)
        (by rintro ⟨z, hz, e⟩; exact hn z (h.2.2 hz) e)
      exact ⟨l, fun _ _ _ => ⟨hl, fun x hx => he hx⟩⟩
    · exact ⟨0, fun hu hv hw => (h ⟨hu,hv,hw⟩).elim⟩
  choose l hl using localLift
  have branch (x) (hx : x ∈ S) := hl (connectedComponentIn S x) ho.connectedComponentIn
    ⟨⟨x, mem_connectedComponentIn hx⟩, isPreconnected_connectedComponentIn⟩
    (connectedComponentIn_subset _ _)
  refine ⟨fun x => l (connectedComponentIn S x) x, continuousOn_of_locally_continuousOn ?_,
    fun x hx => (branch x hx).2 x (mem_connectedComponentIn hx)⟩
  intro x hx
  refine ⟨_, ho.connectedComponentIn, mem_connectedComponentIn hx, ?_⟩
  exact ((branch x hx).1.mono inter_subset_right).congr
    (fun z hz => by rw [connectedComponentIn_eq hz.2])

/-- A uniform strip width works for all vertical positions. -/
theorem exists_strip_log {K : Set ℂ} {f : ℂ → ℂ} (hk : IsCompact K)
    (hc : ContinuousOn f K) (hn : ∀ z ∈ K, f z ≠ 0) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ c : ℝ, HasLog {z ∈ K | c ≤ z.re ∧ z.re ≤ c + δ} f := by
  obtain ⟨F, hF, he⟩ := extend_complex hk.isClosed hc
  obtain ⟨δ, hδ, hth⟩ := hk.exists_cthickening_subset_open (isOpen_ne_fun hF continuous_const)
    (show K ⊆ {z | F z ≠ 0} from fun z hz => fun h => hn z hz ((he hz).symm.trans h))
  refine ⟨δ, hδ, fun c => ?_⟩
  let S := {z ∈ K | c ≤ z.re ∧ z.re ≤ c + δ}
  let G (y : ℝ) := F (c + y * I)
  have hG : Continuous G := by unfold G; fun_prop
  let H (p : unitInterval × ℂ) := F (p.2 - ((1 - p.1.val) * (p.2.re - c) : ℝ))
  have hH : Continuous H := by unfold H; fun_prop
  have hnH (t : unitInterval) (z) (hz : z ∈ S) : H (t,z) ≠ 0 := by
    apply hth
    apply Metric.mem_cthickening_of_dist_le _ z _ _ hz.1
    rw [dist_eq_norm, sub_right_comm, sub_self, zero_sub, norm_neg,
      norm_real, Real.norm_eq_abs, abs_of_nonneg
        (mul_nonneg (sub_nonneg.mpr t.property.2) (sub_nonneg.mpr hz.2.1))]
    exact (mul_le_of_le_one_left (sub_nonneg.mpr hz.2.1)
      (sub_le_self _ t.property.1)).trans (by linarith [hz.2.2])
  have h0 (z : ℂ) : H (0,z) = G z.im := by
    change F (z - ((1 - (0 : unitInterval).val) * (z.re - c) : ℝ)) = _
    unfold G
    apply congrArg F
    apply Complex.ext <;> simp
  have hlog := log_on_line (S := {y | G y ≠ 0}) (isOpen_ne_fun hG continuous_const)
    hG.continuousOn (fun _ h => h)
  have hl : HasLog S (fun z => H (0,z)) := by
    refine (hlog.comp continuous_im.continuousOn ?_).congr (fun z _ => (h0 z).symm)
    intro z hz
    exact fun h => hnH 0 z hz ((h0 z).trans h)
  refine (HasLog.homotopy hH.continuousOn hnH hl).congr ?_
  intro z hz
  simpa [H] using he hz.1

end L292
