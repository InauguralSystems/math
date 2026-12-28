import L292.GridTurnBound

/-! # No concentration of the winding integral at K

Pass the refinement estimate to the limiting winding by Fatou's lemma.
Since the collar area tends to zero, the integrals converge as well.
This proves the needed area formula directly for Lipschitz maps on
a grid domain, including those with arbitrarily large multiplicities.
-/

open Set Filter Topology MeasureTheory
open scoped NNReal

namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

variable {f : ℝ × ℝ → ℂ} {L : ℝ≥0} {n : ℕ} {U K : Set T}

private theorem integral_limit_bound {F : ℕ → ℂ → ℝ} {g : ℂ → ℝ} {B : ℝ}
    (hi : ∀ i, Integrable (F i)) (hb : ∀ i, (∫ z, |F i z|) ≤ B)
    (ht : ∀ᵐ z : ℂ, Tendsto (fun i => F i z) atTop (𝓝 (g z))) :
    Integrable g ∧ (∫ z, |g z|) ≤ B := by
  have hB := (integral_nonneg (fun z => abs_nonneg (F 0 z))).trans (hb 0)
  have hlim : (∫⁻ z, ‖g z‖ₑ) ≤ ENNReal.ofReal B := by
    have hm (i : ℕ) : AEMeasurable (fun z => ‖F i z‖ₑ) volume :=
      (hi i).aestronglyMeasurable.aemeasurable.eNorm
    have he : (∫⁻ z, ‖g z‖ₑ) =
        ∫⁻ z, liminf (fun i => ‖F i z‖ₑ) atTop := by
      exact lintegral_congr_ae (ht.mono fun z hz => hz.eNorm.liminf_eq.symm)
    rw [he]
    refine (lintegral_liminf_le' hm).trans (liminf_le_of_frequently_le'
      (Filter.Frequently.of_forall ?_))
    intro i
    rw [← ofReal_integral_norm_eq_lintegral_eNorm (hi i)]
    exact ENNReal.ofReal_le_ofReal (by simpa only [Real.norm_eq_abs] using hb i)
  have hg : Integrable g := ⟨aestronglyMeasurable_of_tendsto_ae atTop
    (fun i => (hi i).aestronglyMeasurable) ht, hlim.trans_lt ENNReal.ofReal_lt_top⟩
  rw [← ofReal_integral_norm_eq_lintegral_eNorm hg, ENNReal.ofReal_le_ofReal_iff hB] at hlim
  exact ⟨hg, by simpa only [Real.norm_eq_abs] using hlim⟩

private theorem turn_error (hf : LipschitzWith L f) (hn : 0 < n)
    (hsub : frontier U ⊆ K) {g : ℂ → ℝ} (hg : ∀ᵐ z : ℂ, ∀ᶠ m in atTop, turn m U f z = g z) :
    Integrable (fun z => g z - turn n U f z) ∧
      (∫ z, |g z - turn n U f z|) ≤ 24 * Real.pi * (L:ℝ)^2 * collar n K := by
  let F (m : ℕ) (z : ℂ) := turn (n*(m+1)) U f z - turn n U f z
  refine integral_limit_bound (F := F) (fun m =>
    (turn_integral hf (Nat.mul_pos hn (Nat.succ_pos m)) U).1.sub (turn_integral hf hn U).1)
    (fun m => turn_refine_bound hf hn (Nat.succ_pos m) hsub) ?_
  have ht : Tendsto (fun m : ℕ => n * (m+1)) atTop atTop :=
    tendsto_atTop_mono (fun m => (Nat.le_succ m).trans (Nat.le_mul_of_pos_left _ hn)) tendsto_id
  filter_upwards [hg] with z hz
  exact tendsto_const_nhds.congr' ((ht.eventually hz).mono fun _ he =>
    congrArg (fun a => a - turn n U f z) he.symm)

/-- The limiting winding is integrable and has integral zero when the
signed area sums tend to zero. The exceptional targets form a null set. -/
theorem turn_L1 (hf : LipschitzWith L f) (hk : IsClosed K)
    (hsub : frontier U ⊆ K) (hnull : volume {p : ℝ × ℝ | point p.1 p.2 ∈ K} = 0)
    (harea : Tendsto (fun n => fill n U (fun x y => cellArea f x y (w n))) atTop (𝓝 0)) :
    ∃ g : ℂ → ℝ, Integrable g ∧ (∀ᵐ z : ℂ, ∀ᶠ n in atTop, turn n U f z = g z) ∧
      (∫ z, g z) = 0 := by
  obtain ⟨g, hg⟩ := turn_stable hf hk hsub hnull
  have hi : Integrable g :=
    ((turn_error hf zero_lt_one hsub hg).1.add (turn_integral hf zero_lt_one U).1).congr
      (Filter.Eventually.of_forall fun _ => sub_add_cancel _ _)
  refine ⟨g, hi, hg, ?_⟩
  have hlim : Tendsto (fun n => ∫ z, turn n U f z) atTop (𝓝 0) := by
    have h := harea.const_mul Real.pi
    rw [mul_zero] at h
    exact h.congr' ((eventually_gt_atTop 0).mono fun _ hn => (turn_integral hf hn U).2.symm)
  have he : Tendsto (fun n => 24 * Real.pi * (L:ℝ)^2 * collar n K) atTop (𝓝 0) := by
    simpa using (collar_zero hk hnull).const_mul (24 * Real.pi * (L:ℝ)^2)
  have hbound : ∀ᶠ n in atTop, |(∫ z, g z) - ∫ z, turn n U f z| ≤
      24 * Real.pi * (L:ℝ)^2 * collar n K := by
    filter_upwards [eventually_gt_atTop 0] with n hn
    rw [← integral_sub hi (turn_integral hf hn U).1, ← Real.norm_eq_abs]
    refine (norm_integral_le_integral_norm _).trans ?_
    simpa only [Real.norm_eq_abs] using (turn_error hf hn hsub hg).2
  have h := le_of_tendsto_of_tendsto ((tendsto_const_nhds.sub hlim).abs) he hbound
  simpa using h

end L292.Grid

/-- info: 'L292.Grid.turn_L1' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.Grid.turn_L1
