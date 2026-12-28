import L292.LogClass
import L292.MinimalSeparator
import Mathlib.Analysis.Convex.Contractible
import Mathlib.Topology.Algebra.Module.LocallyConvex

/-! # Directions on compact plane sets

Moving a pole in a single component preserves its logarithm class. A
pole that can escape to infinity gives the trivial class. Each bounded
component contributes an independent class, detected by extending across
the other components and testing a large circle.
-/

open Set Complex
open scoped Real

namespace L292

variable {K : Set ℂ} {a b : ℂ}

/-- Move a pole along a path in the complement. -/
theorem direction_ratio_log (hk : IsCompact K) (hb : b ∈ connectedComponentIn Kᶜ a) :
    HasLog K (fun z => (z - b) / (z - a)) := by
  have ha : a ∈ Kᶜ := connectedComponentIn_nonempty_iff.mp ⟨b, hb⟩
  obtain ⟨p, hp⟩ := (hk.isClosed.isOpen_compl.connectedComponentIn.isConnected_iff_isPathConnected.mp
    (show IsConnected (connectedComponentIn Kᶜ a) from
      ⟨⟨a, mem_connectedComponentIn ha⟩, isPreconnected_connectedComponentIn⟩)).joinedIn
    a (mem_connectedComponentIn ha) b hb
  let H (q : unitInterval × ℂ) := (q.2 - p q.1) / (q.2 - a)
  have hne (z) (hz : z ∈ K) : z - a ≠ 0 := sub_ne_zero.mpr (fun e => ha (e ▸ hz))
  have hc : ContinuousOn H (univ ×ˢ K) :=
    (continuous_snd.sub (p.continuous.comp continuous_fst)).continuousOn.div
      (continuous_snd.sub continuous_const).continuousOn (fun q hq => hne _ hq.2)
  have hn (t) (z) (hz : z ∈ K) : H (t,z) ≠ 0 :=
    div_ne_zero (sub_ne_zero.mpr (fun he =>
      connectedComponentIn_subset _ _ (hp t) (he ▸ hz))) (hne z hz)
  have h0 : HasLog K (fun z => H (0,z)) :=
    (HasLog.const one_ne_zero).congr (by intro z hz; simp [H, div_self (hne z hz)])
  exact (HasLog.homotopy hc hn h0).congr (by intro z _; simp [H])

theorem unbounded_direction_log (hk : IsCompact K) (_ha : a ∉ K)
    (hu : ¬ Bornology.IsBounded (connectedComponentIn Kᶜ a)) :
    HasLog K (fun z => z - a) := by
  obtain ⟨R, hR⟩ := hk.isBounded.subset_closedBall 0
  let U := connectedComponentIn Kᶜ a
  have hnot : ¬ U ⊆ Metric.closedBall (0 : ℂ) (max R 0) :=
    fun h => hu ((Metric.isBounded_closedBall).subset h)
  obtain ⟨b, hb, hbig⟩ := not_subset.mp hnot
  rw [Metric.mem_closedBall, dist_zero_right, not_le] at hbig
  have hb0 := norm_pos_iff.mp ((le_max_right _ _).trans_lt hbig)
  let H (p : unitInterval × ℂ) := (p.1.val : ℂ) * p.2 - b
  have hcont : Continuous H := by unfold H; fun_prop
  have hn (t : unitInterval) (z) (hz : z ∈ K) : H (t,z) ≠ 0 := by
    apply sub_ne_zero.mpr
    have h := Metric.mem_closedBall.mp (hR hz)
    rw [dist_zero_right] at h
    apply ne_of_apply_ne norm
    rw [norm_mul, norm_real, Real.norm_eq_abs, abs_of_nonneg t.property.1]
    exact (lt_of_le_of_lt (mul_le_of_le_one_left (norm_nonneg z) t.property.2)
      ((h.trans (le_max_left _ _)).trans_lt hbig)).ne
  have h0 : HasLog K (fun z => H (0,z)) :=
    (HasLog.const (neg_ne_zero.mpr hb0)).congr (by intro z _; simp [H])
  have h1 : HasLog K (fun z => z - b) :=
    (HasLog.homotopy hcont.continuousOn hn h0).congr (by intro z _; simp [H])
  refine (h1.div (direction_ratio_log hk hb)).congr ?_
  intro z hz
  exact div_div_cancel₀ (sub_ne_zero.mpr (fun e => connectedComponentIn_subset _ _ hb (e ▸ hz)))

/-- Any branch of log of a power at infinity forces exponent zero. -/
private theorem exponent_at_infinity {n : ℤ} {g : ℂ → ℂ} (hg : Continuous g)
    {R : ℝ} (he : ∀ z, R < dist z a → exp (g z) = (z - a) ^ n) : n = 0 := by
  let w (t : ℝ) : ℂ := R + t * (2 * π * I)
  let p (t : ℝ) := a + exp (w t)
  have hout (t) : R < dist (p t) a := by
    rw [dist_eq_norm, show p t - a = exp (w t) by simp [p], norm_exp]
    simpa [w] using ((lt_add_one R).trans_le (Real.add_one_le_exp R))
  let d (t : ℝ) := g (p t) - n * w t
  have hd : Continuous d := by unfold d p w; fun_prop
  have hexp (t) : exp (d t) = 1 := by
    unfold d
    rw [exp_sub, he _ (hout t), exp_intCast_mul,
      show p t - a = exp (w t) by simp [p], div_self (zpow_ne_zero _ (exp_ne_zero _))]
  have eq := isCoveringMap_exp.const_of_comp hd
    (fun x y => Subtype.ext ((hexp x).trans (hexp y).symm)) 0 1
  have hper : p 1 = p 0 := by simp [p, w, exp_add, exp_two_pi_mul_I]
  simp only [d, hper, sub_right_inj, w, ofReal_zero, ofReal_one, zero_mul, one_mul,
    mul_add] at eq
  have hn : (n : ℂ) * (2 * π * I) = 0 := by linear_combination -eq
  have : (2 * π * I : ℂ) ≠ 0 := by
    exact mul_ne_zero (mul_ne_zero two_ne_zero (ofReal_ne_zero.mpr Real.pi_pos.ne')) I_ne_zero
  exact_mod_cast (mul_eq_zero.mp hn).resolve_right this

/-- A logarithm on K of a weighted direction times a function without
zeros on the closure of that pole's bounded component forces zero weight. -/
theorem pole_exponent_zero {n : ℤ} {f : ℂ → ℂ} (hk : IsCompact K) (ha : a ∉ K)
    (hU : Bornology.IsBounded (connectedComponentIn Kᶜ a))
    (hc : ContinuousOn f (closure (connectedComponentIn Kᶜ a)))
    (hn : ∀ z ∈ closure (connectedComponentIn Kᶜ a), f z ≠ 0)
    (h : HasLog K (fun z => (z - a)^n * f z)) : n = 0 := by
  classical
  let U := connectedComponentIn Kᶜ a
  have hoa : IsOpen U := hk.isClosed.isOpen_compl.connectedComponentIn
  have ma : a ∈ U := mem_connectedComponentIn ha
  have hf : frontier U ⊆ K := complementary_frontier hk.isClosed a
  obtain ⟨l, hl, he⟩ := h
  obtain ⟨L, hL, hle⟩ := extend_complex hk.isClosed hl
  let V (z : ℂ) := if z ∈ U then f z else exp (L z) / (z - a)^n
  have hp (z) (hz : z ∉ U) : (z - a)^n ≠ 0 :=
    zpow_ne_zero _ (sub_ne_zero.mpr (fun e => hz (e.symm ▸ ma)))
  have hv : Continuous V := by
    refine continuous_if ?_ hc ?_
    · intro z hz
      have hkz := hf hz
      have hz' : z ∉ U := (hoa.frontier_eq ▸ hz).2
      rw [hle hkz, he z hkz, mul_div_cancel_left₀ _ (hp z hz')]
    · rw [show {z | z ∉ U} = Uᶜ from rfl, hoa.isClosed_compl.closure_eq]
      exact hL.cexp.continuousOn.div
        ((continuous_id'.sub continuous_const).continuousOn.zpow₀ n
          (fun z hz => Or.inl (sub_ne_zero.mpr (fun e => hz (e.symm ▸ ma))))) hp
  have hv0 (z) : V z ≠ 0 := by
    unfold V
    split
    · exact hn z (subset_closure ‹_›)
    · exact div_ne_zero (exp_ne_zero _) (hp z ‹_›)
  have hs : IsSimplyConnected (univ : Set ℂ) := by
    have : ContractibleSpace (univ : Set ℂ) :=
      (convex_univ : Convex ℝ (univ : Set ℂ)).contractibleSpace univ_nonempty
    unfold IsSimplyConnected
    infer_instance
  obtain ⟨m, hm, hem⟩ := exists_continuousOn_eqOn_exp_comp hs isOpen_univ hv.continuousOn
    (by rintro ⟨z, _, hz⟩; exact hv0 z hz)
  obtain ⟨R, hR⟩ := hU.subset_closedBall a
  refine exponent_at_infinity (a := a) (R := R) (hL.sub (continuousOn_univ.mp hm)) ?_
  intro z hz
  have hzu : z ∉ U := fun h => hz.not_ge (Metric.mem_closedBall.mp (hR h))
  have hez : exp (m z) = V z := hem (mem_univ z)
  simp only [Pi.sub_apply, exp_sub, hez, V, ite_eq_right hzu, div_div_cancel₀ (exp_ne_zero _)]

end L292
