import Mathlib.Analysis.Calculus.Taylor
import Mathlib.Tactic.Linarith

/-! # Resolution near a common smooth crossing

The crossing is at time zero. We assume equality of all derivatives, including
the value. Error bounds apply separately at each observation time.
-/

namespace PairedObservations
open scoped ContDiff Topology
open Set

variable {f g : ℝ → ℝ}

/-- The Taylor polynomials of the two readings agree. Taylor's remainder
estimate is local, so no regularity far from the crossing is required. -/
theorem tidal_flat (hf : ContDiffAt ℝ ∞ f 0) (hg : ContDiffAt ℝ ∞ g 0)
    (hjet : ∀ j, iteratedDeriv j f 0 = iteratedDeriv j g 0) (n : ℕ) :
    (fun t ↦ f t - g t) =o[𝓝 0] fun t ↦ t ^ n := by
  obtain ⟨s, hs, hfs⟩ := hf.contDiffOn (m := n) (by simp) (by simp)
  obtain ⟨u, hu, hgu⟩ := hg.contDiffOn (m := n) (by simp) (by simp)
  obtain ⟨r, hr, hru⟩ := Metric.mem_nhds_iff.mp (Filter.inter_mem hs hu)
  have h0 : (0 : ℝ) ∈ Metric.ball 0 r := Metric.mem_ball_self hr
  have h₁ := taylor_isLittleO (convex_ball (0 : ℝ) r) h0 (hfs.mono (hru.trans inter_subset_left))
  have h₂ := taylor_isLittleO (convex_ball (0 : ℝ) r) h0 (hgu.mono (hru.trans inter_subset_right))
  have h := h₁.sub h₂
  rw [nhdsWithin_eq_nhds.mpr (Metric.ball_mem_nhds _ hr)] at h
  refine h.congr (fun t ↦ ?_) (by simp)
  simp only [taylor_within_apply, iteratedDerivWithin_of_isOpen Metric.isOpen_ball h0,
    hjet, sub_sub_sub_cancel_right]

/-- Every sample in the entire window has gap at most c Tⁿ for all
sufficiently short windows. Both the order and the coefficient are arbitrary. -/
theorem tidal_window (hf : ContDiffAt ℝ ∞ f 0) (hg : ContDiffAt ℝ ∞ g 0)
    (hjet : ∀ j, iteratedDeriv j f 0 = iteratedDeriv j g 0)
    (n : ℕ) {c : ℝ} (hc : 0 < c) :
    ∃ δ > 0, ∀ T ∈ Ioo 0 δ, ∀ t ∈ Icc 0 T, |f t - g t| ≤ c * T ^ n := by
  obtain ⟨δ, hδ, h⟩ := Metric.eventually_nhds_iff.mp ((tidal_flat hf hg hjet n).def hc)
  refine ⟨δ, hδ, fun T hT t ht ↦ ?_⟩
  have hdist : dist t 0 < δ := by
    simpa only [Real.dist_eq, sub_zero, abs_of_nonneg ht.1] using ht.2.trans_lt hT.2
  have hgap := h hdist
  simp only [norm_pow, Real.norm_eq_abs, abs_of_nonneg ht.1] at hgap
  exact hgap.trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ht.1 ht.2 n) hc.le)

/-- A common record is possible exactly when the gap never exceeds
twice the absolute error bound. The pointwise midpoint witnesses overlap. -/
theorem tidal_overlap_iff {T ε : ℝ} :
    (∃ y : ℝ → ℝ, ∀ t ∈ Icc 0 T, |f t - y t| ≤ ε ∧ |g t - y t| ≤ ε) ↔
      ∀ t ∈ Icc 0 T, |f t - g t| ≤ 2 * ε := by
  constructor
  · rintro ⟨y, hy⟩ t ht
    obtain ⟨hf, hg⟩ := hy t ht
    have h := abs_sub_le (f t) (y t) (g t)
    rw [abs_sub_comm (y t)] at h
    linarith
  · exact fun h ↦ ⟨fun t ↦ (f t + g t) / 2, fun t ht ↦ by
      obtain ⟨hl, hu⟩ := abs_le.mp (h t ht)
      constructor <;> apply abs_le.mpr <;> constructor <;> linarith⟩

/-- No bounded-error instrument with tolerance c Tⁿ can guarantee separation
on all short windows, even if it records the whole interval. Use n = 0 for
a fixed positive tolerance. -/
theorem tidal_shared_record (hf : ContDiffAt ℝ ∞ f 0) (hg : ContDiffAt ℝ ∞ g 0)
    (hjet : ∀ j, iteratedDeriv j f 0 = iteratedDeriv j g 0)
    (n : ℕ) {c : ℝ} (hc : 0 < c) :
    ∃ δ > 0, ∀ T ∈ Ioo 0 δ, ∃ y : ℝ → ℝ,
      ∀ t ∈ Icc 0 T, |f t - y t| ≤ c * T ^ n ∧ |g t - y t| ≤ c * T ^ n := by
  obtain ⟨δ, hδ, h⟩ := tidal_window hf hg hjet n (mul_pos zero_lt_two hc)
  refine ⟨δ, hδ, fun T hT ↦ tidal_overlap_iff.mpr fun t ht ↦ ?_⟩
  rw [← mul_assoc]
  exact h T hT t ht

/-- To guarantee separation of this fixed pair on every sufficiently short
window, the error budget must vanish faster than every power of the duration.
This necessary condition alone gives no guarantee of separation. -/
theorem tidal_required_precision (hf : ContDiffAt ℝ ∞ f 0) (hg : ContDiffAt ℝ ∞ g 0)
    (hjet : ∀ j, iteratedDeriv j f 0 = iteratedDeriv j g 0)
    {ε : ℝ → ℝ} (herr : ∀ᶠ T in 𝓝[>] 0, 0 ≤ ε T)
    (hsep : ∀ᶠ T in 𝓝[>] 0, ¬ ∃ y : ℝ → ℝ,
      ∀ t ∈ Icc 0 T, |f t - y t| ≤ ε T ∧ |g t - y t| ≤ ε T) (n : ℕ) :
    ε =o[𝓝[>] 0] fun T ↦ T ^ n := by
  apply Asymptotics.isLittleO_iff.mpr
  intro c hc
  obtain ⟨δ, hδ, h⟩ := tidal_shared_record hf hg hjet n hc
  filter_upwards [herr, hsep, Ioo_mem_nhdsGT hδ] with T he hs hT
  rw [norm_pow, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg he, abs_of_pos hT.1]
  obtain ⟨y, hy⟩ := h T hT
  by_contra! hlt
  exact hs ⟨y, fun t ht ↦ ⟨(hy t ht).1.trans hlt.le, (hy t ht).2.trans hlt.le⟩⟩

end PairedObservations
