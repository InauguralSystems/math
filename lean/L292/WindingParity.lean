import L292.LipLoopArea

/-! # L292. Winding after reversing a swapped arc

Reversing an arc and exchanging its chord endpoints negates its angular
increment. The directions at the ends of the arc are opposite, so the
change in winding is odd. The two records cannot both have unit winding.
-/

open Isoperimetric MovingSofa Set

namespace L292

/-- Exchanging the endpoints reverses the direction of the plotted record,
and multiplies its radius by a positive factor. -/
theorem record_swap_ratio {H : ℝ} {V R : ℂ}
    (hVR : 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (hRV : 0 < H + inner ℝ ((R + V) / 2) (V - R)) :
    ∃ r : ℝ, 0 < r ∧
      (!₂[(record H R V).re, (record H R V).im] : Plane) =
        -(r • !₂[(record H V R).re, (record H V R).im]) := by
  let c (x y : ℂ) := Real.sqrt (H + inner ℝ ((x + y) / 2) (y - x))
  have hc : 0 < c V R := Real.sqrt_pos.mpr hVR
  refine ⟨c R V / c V R, div_pos (Real.sqrt_pos.mpr hRV) hc, ?_⟩
  let e := Complex.orthonormalBasisOneI.repr
  change e (c R V • (V - R)) = -((c R V / c V R) • e (c V R • (R - V)))
  rw [← map_smul, smul_smul, div_mul_cancel₀ _ hc.ne', ← map_neg, ← smul_neg, neg_sub]

variable {f g : ℝ → Plane} {α β : ℝ → ℝ}

/-- A nonzero winding already gives an angle lift. Extend its parameter to
the real line for easy restriction to smaller closed intervals. -/
private theorem unit_winding_lift
    (hw : curveWinding zero_le_one (fun t => f t) 0 = 1 ∨
      curveWinding zero_le_one (fun t => f t) 0 = -1) :
    ∃ α : ℝ → ℝ, IsCurveAngleLift (fun t : Icc (0 : ℝ) 1 => f t) 0 (fun t => α t) ∧
      (α 1 - α 0 = 2 * Real.pi ∨ α 1 - α 0 = -(2 * Real.pi)) := by
  have hne : curveWinding zero_le_one (fun t => f t) 0 ≠ 0 := by
    rcases hw with h | h <;> rw [h] <;> norm_num
  obtain ⟨θ, hθ⟩ := exists_curveAngleLift_of_curveWinding_ne_zero zero_le_one hne
  let α : ℝ → ℝ := θ ∘ projIcc 0 1 zero_le_one
  have e : (fun t : Icc (0 : ℝ) 1 => α t) = θ := by
    funext t
    simp only [α, Function.comp_apply, projIcc_of_mem _ t.property]
  have hα : IsCurveAngleLift (fun t : Icc (0 : ℝ) 1 => f t) 0 (fun t => α t) := e.symm ▸ hθ
  refine ⟨α, hα, ?_⟩
  rw [hα.curveWinding_eq zero_le_one] at hw
  have hπ : 2 * Real.pi ≠ 0 := mul_ne_zero two_ne_zero Real.pi_ne_zero
  simpa only [div_eq_iff hπ, one_mul, neg_mul] using hw

private theorem equal_arc_increment
    (hα : IsCurveAngleLift (fun t : Icc (0 : ℝ) 1 => f t) 0 (fun t => α t))
    (hβ : IsCurveAngleLift (fun t : Icc (0 : ℝ) 1 => g t) 0 (fun t => β t))
    {x y : ℝ} (hxy : x ≤ y) (hsub : Icc x y ⊆ Icc (0 : ℝ) 1)
    (he : ∀ t ∈ Icc x y, g t = f t) :
    α y - α x = β y - β x := by
  have h : IsCurveAngleLift (fun t : Icc x y => g t) 0 (fun t => β t) :=
    hβ.comp (continuous_inclusion hsub)
  rw [show (fun t : Icc x y => g t) = (fun t : Icc x y => f t) from
    funext fun t => he t t.property] at h
  exact IsCurveAngleLift.endpoint_increment_eq hxy (hα.comp (continuous_inclusion hsub)) h

/-- The phase on a reversed, radially rescaled and negated arc is the
reversed phase of the original arc plus half a turn. -/
private theorem reversed_arc_lift
    (hα : IsCurveAngleLift (fun t : Icc (0 : ℝ) 1 => f t) 0 (fun t => α t))
    {a b : ℝ} (ha : 0 ≤ a) (hb : b ≤ 1)
    (hs : ∀ t ∈ Icc a b, ∃ r : ℝ, 0 < r ∧ g t = -(r • f (a + b - t))) :
    IsCurveAngleLift (fun t : Icc a b => g t) 0 (fun t => α (a + b - t) + Real.pi) := by
  let φ (t : Icc a b) : Icc (0 : ℝ) 1 :=
    ⟨a + b - t, by constructor <;> linarith [t.property.1, t.property.2]⟩
  have hφ : Continuous φ := (continuous_const.sub continuous_subtypeVal).subtype_mk _
  refine ⟨(hα.1.comp hφ).add continuous_const, fun t => ?_⟩
  obtain ⟨r, hr, e⟩ := hs t t.property
  have h := hα.2 (φ t)
  simp only [φ, sub_zero] at h
  simp only [Real.cos_add_pi, Real.sin_add_pi, h.1, h.2, sub_zero, e, norm_neg, norm_smul,
    Real.norm_eq_abs, abs_of_pos hr, PiLp.neg_apply, PiLp.smul_apply, smul_eq_mul,
    neg_div, mul_div_mul_left _ _ hr.ne', and_self]

/-- Two records agreeing off an arc, with that arc reversed and its
directions negated, cannot both wind once in either orientation. -/
theorem winding_parity {f g : ℝ → Plane}
    (hf : curveWinding zero_le_one (fun t => f t) 0 = 1 ∨
      curveWinding zero_le_one (fun t => f t) 0 = -1)
    (hg : curveWinding zero_le_one (fun t => g t) 0 = 1 ∨
      curveWinding zero_le_one (fun t => g t) 0 = -1)
    {a b : ℝ} (ha : 0 ≤ a) (hab : a < b) (hb : b ≤ 1)
    (he : ∀ t, t ∈ Icc 0 a ∨ t ∈ Icc b 1 → g t = f t)
    (hs : ∀ t ∈ Icc a b, ∃ r : ℝ, 0 < r ∧ g t = -(r • f (a + b - t))) : False := by
  obtain ⟨α, hα, hαw⟩ := unit_winding_lift hf
  obtain ⟨β, hβ, hβw⟩ := unit_winding_lift hg
  have hleft := equal_arc_increment hα hβ ha (Icc_subset_Icc_right (hab.le.trans hb))
    (fun t ht => he t (Or.inl ht))
  have hright := equal_arc_increment hα hβ hb (Icc_subset_Icc_left (ha.trans hab.le))
    (fun t ht => he t (Or.inr ht))
  have hrev := reversed_arc_lift hα ha hb hs
  have hβ' : IsCurveAngleLift (fun t : Icc a b => g t) 0 (fun t => β t) :=
    hβ.comp (continuous_inclusion (Icc_subset_Icc ha hb))
  have hmid : α (a + b - b) + Real.pi - (α (a + b - a) + Real.pi) = β b - β a :=
    IsCurveAngleLift.endpoint_increment_eq hab.le hrev hβ'
  rw [add_sub_cancel_right, add_sub_cancel_left, add_sub_add_right_eq_sub] at hmid
  -- Both whole turns have sign ±1, so the arc changes angle by a full
  -- multiple of 2π. This would make its endpoint directions equal.
  have hw : α b - α a = 0 ∨ α b - α a = 2 * Real.pi ∨ α b - α a = -(2 * Real.pi) := by
    rcases hαw with h | h <;> rcases hβw with h' | h'
    · left; linarith only [h, h', hleft, hright, hmid]
    · right; left; linarith only [h, h', hleft, hright, hmid]
    · right; right; linarith only [h, h', hleft, hright, hmid]
    · left; linarith only [h, h', hleft, hright, hmid]
  have hc : Real.cos (α b - α a) = 1 := by
    rcases hw with h | h | h <;> rw [h] <;> simp [Real.cos_two_pi]
  have h₁ := hα.2 ⟨a, ha, hab.le.trans hb⟩
  have h₂ := hrev.2 ⟨a, le_rfl, hab.le⟩
  simp only [add_sub_cancel_left, Real.cos_add_pi, Real.sin_add_pi,
    he a (Or.inl (right_mem_Icc.mpr ha))] at h₂
  rw [Real.cos_sub, h₁.1.trans h₂.1.symm, h₁.2.trans h₂.2.symm] at hc
  nlinarith only [hc, Real.cos_sq_add_sin_sq (α b)]

end L292

/-- info: 'L292.winding_parity' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.winding_parity

/-- info: 'L292.record_swap_ratio' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.record_swap_ratio
