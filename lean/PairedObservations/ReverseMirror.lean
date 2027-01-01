import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.MeasureTheory.Measure.MeasureSpaceDef
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Reverse mirror

Paper VI, Theorem B supplies two coupled expansions. This module starts with
those expansions as hypotheses. It makes no assumption about the law of the
driving paths. In particular, matching the distributions of two paths does
not give the pathwise matching needed for cancellation.
-/

open Filter Asymptotics MeasureTheory
open scoped Topology

namespace PairedObservations

/-- The second clock's transformed interval in the units of the source.
The physical interpretation assumes an eventually positive interval. -/
noncomputable def logClock (Δ : ℝ → ℝ) (x : ℝ) : ℝ :=
  Real.log (1 / Δ (Real.exp x))

/-- Deviations of the curvature and clock data after matching their scales.
The variable d is a logarithmic pulse parameter, not a spatial distance. -/
noncomputable def mirrorResidual (P L : ℝ → ℝ) (r d : ℝ) : ℝ :=
  P d + r * L (r * d) - 2 * r * d

variable {P L W V : ℝ → ℝ} {r σ : ℝ}

/-- A single scale with independently supplied total error bounds. Here z is
the unknown signed fluctuation in curvature units. Compatibility at one scale
places no restrictions on how witnesses at different scales fit together. -/
theorem mirror_compatible_iff (P L : ℝ → ℝ) (d : ℝ) {a b : ℝ}
    (hr : 0 < r) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (∃ z : ℝ, |P d - (r * d + z)| ≤ a ∧ |L (r * d) - (d - z / r)| ≤ b) ↔
      |mirrorResidual P L r d| ≤ a + r * b := by
  have clock (z : ℝ) : |L (r * d) - (d - z / r)| ≤ b ↔
      |z - r * (d - L (r * d))| ≤ r * b := by
    have eq : z - r * (d - L (r * d)) = r * (L (r * d) - (d - z / r)) := by
      field_simp
      ring
    rw [eq, abs_mul, abs_of_pos hr, mul_le_mul_iff_right₀ hr]
  simp only [clock, abs_le, mirrorResidual]
  constructor
  · rintro ⟨z, ⟨h₁, h₂⟩, h₃, h₄⟩
    constructor <;> linarith
  · rintro ⟨h₁, h₂⟩
    have hb' := mul_nonneg hr.le hb
    -- Pick the larger of the two lower endpoints.
    rcases le_total (P d - r * d - a) (r * (d - L (r * d)) - r * b) with h | h
    · refine ⟨r * (d - L (r * d)) - r * b, ?_⟩
      constructor <;> constructor <;> linarith
    · refine ⟨P d - r * d - a, ?_⟩
      constructor <;> constructor <;> linarith

/-- With possibly different inputs W and V, the unmatched part is precisely
σ times the difference of the two drivers, up to a smaller remainder. -/
theorem residual_error (hr : 0 < r)
    (hp : (fun d => P d - (r * d + σ * W d)) =o[atTop] Real.sqrt)
    (hl : (fun x => L x - (x / r - σ / r * V (x / r))) =o[atTop] Real.sqrt) :
    (fun d => mirrorResidual P L r d - σ * (W d - V d)) =o[atTop] Real.sqrt := by
  have ht : Tendsto (fun d : ℝ => r * d) atTop atTop :=
    tendsto_id.const_mul_atTop hr
  have hscaled := (hl.comp_tendsto ht).congr_right (fun d => Real.sqrt_mul hr.le d)
  refine (hp.add (hscaled.of_const_mul_right.const_mul_left r)).congr_left ?_
  intro d
  simp only [Function.comp_apply, mul_div_cancel_left₀ _ hr.ne', mirrorResidual]
  field_simp
  ring

/-- A sharp pairing criterion. Having different drivers is harmless precisely
when their difference is smaller than the square-root scale. -/
theorem residual_iff (hr : 0 < r) (hσ : σ ≠ 0)
    (hp : (fun d => P d - (r * d + σ * W d)) =o[atTop] Real.sqrt)
    (hl : (fun x => L x - (x / r - σ / r * V (x / r))) =o[atTop] Real.sqrt) :
    mirrorResidual P L r =o[atTop] Real.sqrt ↔
      (fun d => W d - V d) =o[atTop] Real.sqrt := by
  exact (residual_error hr hp hl).congr_of_sub.trans (isLittleO_const_mul_left_iff hσ)

/-- The same driver in both expansions gives cancellation at x = r d. -/
theorem reverse_mirror (hr : 0 < r)
    (hp : (fun d => P d - (r * d + σ * W d)) =o[atTop] Real.sqrt)
    (hl : (fun x => L x - (x / r - σ / r * W (x / r))) =o[atTop] Real.sqrt) :
    mirrorResidual P L r =o[atTop] Real.sqrt := by
  simpa only [sub_self, mul_zero, sub_zero] using residual_error hr hp hl

/-- On a common probability space the two almost-sure hypotheses can be
intersected. No coupling or Brownian approximation is constructed here. -/
theorem ae_reverse_mirror {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    {p Δ w : Ω → ℝ → ℝ} (hr : 0 < r)
    (hp : ∀ᵐ a ∂μ, (fun d => p a d - (r * d + σ * w a d)) =o[atTop] Real.sqrt)
    (hl : ∀ᵐ a ∂μ, (fun x => logClock (Δ a) x -
      (x / r - σ / r * w a (x / r))) =o[atTop] Real.sqrt) :
    ∀ᵐ a ∂μ, Tendsto (fun d => mirrorResidual (p a) (logClock (Δ a)) r d / Real.sqrt d)
      atTop (𝓝 0) := by
  filter_upwards [hp, hl] with a ha hb
  exact (reverse_mirror hr ha hb).tendsto_div_nhds_zero

end PairedObservations
