import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

set_option autoImplicit false

/-!
Paired cuts, §§5 and 7. Enclosures, normalization and the geometric error
estimate are inputs. All numerical inequalities below are over the reals
with exact rational constants. No finite starting scale is inferred.
-/

namespace PairedCuts

/-- Closed outer bounds for the three non-unit radii of A316. -/
structure RadiusBox (b c d : ℝ) : Prop where
  b_lo : 658 / 1000 ≤ b
  b_hi : b ≤ 659 / 1000
  c_lo : 300 / 1000 ≤ c
  c_hi : c ≤ 301 / 1000
  d_lo : 810 / 1000 ≤ d
  d_hi : d ≤ 811 / 1000

variable {b c d L : ℝ}

/-- Keep the dependence between numerator and denominator. The square
identity forces (b+d)² = L² - (d-b)² and the difference d-b is at least
0.151. This improves the bounds obtained from independent extrema. -/
theorem projected_bounds (box : RadiusBox b c d)
    (par : 1 + c^2 = b^2 + d^2)
    (norm : L^2 = 1 + b^2 + c^2 + d^2) (pos : 0 < L) :
    (1 + b + d + 1/100) / L < 16789/10000 ∧ (1 + d) / L < 12266/10000 := by
  have low : 147648/100000 < L := by
    apply lt_of_not_ge
    intro h
    linarith only [par, norm, pow_le_pow_left₀ (by norm_num) box.c_lo 2,
      pow_le_pow_left₀ pos.le h 2]
  have gap : 151/1000 ≤ d - b := by linarith only [box.d_lo, box.b_hi]
  have line : b + d < 146875/100000 + 11/10 * (L - 147648/100000) := by
    apply lt_of_not_ge
    intro h
    have base : 0 ≤ 146875/100000 + 11/10 * (L - 147648/100000) := by
      linarith only [low]
    linarith only [norm, par, pow_le_pow_left₀ (by norm_num) gap 2,
      pow_le_pow_left₀ base h 2, sq_nonneg (L - 147648/100000), low]
  constructor
  · apply (div_lt_iff₀ pos).mpr
    linarith only [line, low]
  · apply (div_lt_iff₀ pos).mpr
    linarith only [box.d_hi, low]

/-- Once the additive error in the estimate on |H|/m is at most 0.0001,
the three-role and two-role thresholds may be taken as 1.679 and 1.227.
The second implication requires the estimate with both roles deep. -/
theorem projected_thresholds {H m ε : ℝ} (box : RadiusBox b c d)
    (par : 1 + c^2 = b^2 + d^2)
    (norm : L^2 = 1 + b^2 + c^2 + d^2) (pos : 0 < L)
    (hm : 0 < m) (he : ε ≤ 1/10000) :
    (|H| / m ≤ (1 + b + d + 1/100) / L + ε → |H| < 1679/1000 * m) ∧
    (|H| / m ≤ (1 + d) / L + ε → |H| < 1227/1000 * m) := by
  obtain ⟨three, two⟩ := projected_bounds box par norm pos
  constructor
  · intro h
    apply (div_lt_iff₀ hm).mp
    linarith only [three, he, h]
  · intro h
    apply (div_lt_iff₀ hm).mp
    linarith only [two, he, h]

/-- At exponent ν = 1 the two constants are U = 1-d³ and V = b³-c³.
Here the outer box alone suffices, without a square identity. -/
theorem cubic_resonance (box : RadiusBox b c d) :
    let U := 1 - d^3
    let V := b^3 - c^3
    0 < V ∧ V < U ∧ 549/1000 < V/U ∧ V/U < 556/1000 := by
  dsimp
  have bl := pow_le_pow_left₀ (by norm_num) box.b_lo 3
  have bh := pow_le_pow_left₀ (by linarith only [box.b_lo]) box.b_hi 3
  have cl := pow_le_pow_left₀ (by norm_num) box.c_lo 3
  have ch := pow_le_pow_left₀ (by linarith only [box.c_lo]) box.c_hi 3
  have dl := pow_le_pow_left₀ (by norm_num) box.d_lo 3
  have dh := pow_le_pow_left₀ (by linarith only [box.d_lo]) box.d_hi 3
  have hu : 0 < 1 - d^3 := by linarith only [dh]
  refine ⟨?_, ?_, (lt_div_iff₀ hu).mpr ?_, (div_lt_iff₀ hu).mpr ?_⟩
  · linarith only [bl, ch]
  · linarith only [bh, cl, dh]
  · linarith only [bl, ch, dl]
  · linarith only [bh, cl, dh]

/-- Factor relating differences of cubes to differences of squares. -/
private noncomputable def cubicSlope (x y : ℝ) := (x^2 + x*y + y^2) / (x+y)

private theorem cubicSlope_mono {x y u v : ℝ} (hx : 0 < x) (hy : 0 < y)
    (hxu : x ≤ u) (hyv : y ≤ v) : cubicSlope x y ≤ cubicSlope u v := by
  have step : ∀ {p q t : ℝ}, 0 < p → 0 < t → p ≤ q → cubicSlope p t ≤ cubicSlope q t := by
    intro p q t hp ht hpq
    have hq := hp.trans_le hpq
    apply (div_le_div_iff₀ (add_pos hp ht) (add_pos hq ht)).mpr
    have pos := add_pos (add_pos (mul_pos hq hp) (mul_pos hq ht)) (mul_pos hp ht)
    linarith only [mul_nonneg (sub_nonneg.mpr hpq) pos.le]
  have comm (p q : ℝ) : cubicSlope p q = cubicSlope q p := by
    unfold cubicSlope
    ring
  refine (step hx hy hxu).trans ?_
  rw [comm u y, comm u v]
  exact step hy (hx.trans_le hxu) hyv

private theorem cubicSlope_factor {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    x^3 - y^3 = cubicSlope x y * (x^2 - y^2) := by
  unfold cubicSlope
  rw [show x^2 - y^2 = (x + y) * (x - y) by ring,
      ← mul_assoc, div_mul_cancel₀ _ (add_pos hx hy).ne']
  ring

/-- At ν = 1, cancel the common quadratic difference before bounding
the numerator and denominator. This uses the square identity as well as
the enclosures and sharpens cubic_resonance. -/
theorem cubic_resonance_tight (box : RadiusBox b c d) (par : 1 + c^2 = b^2 + d^2) :
    55161/100000 < (b^3 - c^3) / (1 - d^3) ∧
      (b^3 - c^3) / (1 - d^3) < 55295/100000 := by
  have hb : 0 < b := by linarith only [box.b_lo]
  have hc : 0 < c := by linarith only [box.c_lo]
  have hd : 0 < d := by linarith only [box.d_lo]
  have same : b^2 - c^2 = 1 - d^2 := by linarith only [par]
  have hp : 0 < 1 - d^2 := by
    linarith only [pow_le_pow_left₀ hd.le box.d_hi 2]
  have factor := cubicSlope_factor zero_lt_one hd
  rw [one_pow, one_pow] at factor
  rw [cubicSlope_factor hb hc, factor, same, mul_div_mul_right _ _ hp.ne']
  have lower := cubicSlope_mono (by norm_num) (by norm_num) box.b_lo box.c_lo
  have upper := cubicSlope_mono hb hc box.b_hi box.c_hi
  have dlo := cubicSlope_mono zero_lt_one (by norm_num) (le_refl 1) box.d_lo
  have dhi := cubicSlope_mono zero_lt_one hd (le_refl 1) box.d_hi
  have den : 0 < cubicSlope 1 d :=
    lt_of_lt_of_le (by norm_num [cubicSlope]) dlo
  constructor
  · apply (lt_div_iff₀ den).mpr
    have endpoint : 55161/100000 * cubicSlope 1 (811/1000) <
        cubicSlope (658/1000) (300/1000) := by norm_num [cubicSlope]
    linarith only [lower, dhi, endpoint]
  · apply (div_lt_iff₀ den).mpr
    have endpoint : cubicSlope (659/1000) (301/1000) <
        55295/100000 * cubicSlope 1 (810/1000) := by norm_num [cubicSlope]
    linarith only [upper, dlo, endpoint]

variable {U V a₁ a₂ : ℝ}

/-- Treat the potential zero denominator explicitly. -/
private theorem ratio_iff (h : a₁ ≠ 0 ∨ a₂ ≠ 0) (hv : V ≠ 0) :
    a₁ * V = a₂ * U ↔ a₂ ≠ 0 ∧ a₁ / a₂ = U / V := by
  constructor
  · intro eq
    have h₂ : a₂ ≠ 0 := by
      intro z
      rw [z, zero_mul] at eq
      exact mul_ne_zero (h.resolve_right (not_not.mpr z)) hv eq
    exact ⟨h₂, (div_eq_div_iff h₂ hv).mpr (eq.trans (mul_comm _ _))⟩
  · rintro ⟨h₂, eq⟩
    exact ((div_eq_div_iff h₂ hv).mp eq).trans (mul_comm _ _)

/-- A nonzero coefficient pair can cancel only one family. The two
cancellations correspond to distinct reciprocal ratios, even for signed
drifts. The inequalities on U and V are inputs at general exponent. -/
theorem reciprocal_resonance (h : a₁ ≠ 0 ∨ a₂ ≠ 0) (hv : 0 < V) (hu : V < U) :
    (a₂ * U - a₁ * V = 0 ↔ a₂ ≠ 0 ∧ a₁ / a₂ = U / V) ∧
    (a₁ * U - a₂ * V = 0 ↔ a₂ ≠ 0 ∧ a₁ / a₂ = V / U) ∧
    ¬ (a₂ * U - a₁ * V = 0 ∧ a₁ * U - a₂ * V = 0) := by
  have hp := hv.trans hu
  have first : a₂ * U - a₁ * V = 0 ↔ a₂ ≠ 0 ∧ a₁ / a₂ = U / V :=
    sub_eq_zero.trans (eq_comm.trans (ratio_iff h hv.ne'))
  have second : a₁ * U - a₂ * V = 0 ↔ a₂ ≠ 0 ∧ a₁ / a₂ = V / U :=
    sub_eq_zero.trans (ratio_iff h hp.ne')
  refine ⟨first, second, ?_⟩
  rintro ⟨h₁, h₂⟩
  have eq := (first.mp h₁).2.symm.trans (second.mp h₂).2
  have lt : V / U < 1 := (div_lt_iff₀ hp).mpr (by simpa using hu)
  have gt : 1 < U / V := (lt_div_iff₀ hv).mpr (by simpa using hu)
  exact (lt.trans gt).ne eq.symm

/-- P holds at all sufficiently small positive real scales. -/
def NearTip (P : ℝ → Prop) : Prop := ∃ ρ : ℝ, 0 < ρ ∧ ∀ r, 0 < r → r < ρ → P r

variable {P Q : ℝ → Prop} {A : ℝ → ℝ} {δ δ₁ δ₂ : ℝ}

private theorem NearTip.and (p : NearTip P) (q : NearTip Q) :
    NearTip (fun r => P r ∧ Q r) := by
  obtain ⟨a, ha, pa⟩ := p
  obtain ⟨b', hb, qb⟩ := q
  refine ⟨min a b', lt_min ha hb, ?_⟩
  intro r hr h
  exact ⟨pa r hr (lt_min_iff.mp h).1, qb r hr (lt_min_iff.mp h).2⟩

private theorem NearTip.mono (p : NearTip P) (f : ∀ r, P r → Q r) : NearTip Q := by
  obtain ⟨a, ha, pa⟩ := p
  exact ⟨a, ha, fun r hr h => f r (pa r hr h)⟩

/-- P r means a family covers the full band at scale r. At x = 2 the
analytic input in §7 is |δ| ≤ A(r) + o(1) on scales where P holds.
Here A absorbs the positive prefactor multiplying m(r)/r^ν. -/
def DefectBound (P : ℝ → Prop) (δ : ℝ) (A : ℝ → ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → NearTip (fun r => P r → |δ| ≤ A r + ε)

/-- Quantified form of the obstruction in (4). A fixed positive shortfall
below both defects at arbitrarily small scales excludes full coverage. -/
theorem defect_obstruction (left : DefectBound P δ₁ A) (right : DefectBound Q δ₂ A)
    (gap : ∃ γ : ℝ, 0 < γ ∧ ∀ ρ : ℝ, 0 < ρ →
      ∃ r, 0 < r ∧ r < ρ ∧ A r + γ < min |δ₁| |δ₂|) :
    ¬ NearTip (fun r => P r ∨ Q r) := by
  intro cover
  obtain ⟨γ, hγ, small⟩ := gap
  obtain ⟨ρ, hρ, all⟩ := cover.and ((left γ hγ).and (right γ hγ))
  obtain ⟨r, hr, h, bad⟩ := small ρ hρ
  obtain ⟨either, p, q⟩ := all r hr h
  exact either.elim (fun x => (lt_min_iff.mp bad).1.not_ge (p x))
    (fun x => (lt_min_iff.mp bad).2.not_ge (q x))

private theorem exact_defect (bound : DefectBound P δ A)
    (vanish : ∀ ε : ℝ, 0 < ε → NearTip (fun r => A r ≤ ε)) :
    NearTip (fun r => P r → δ = 0) := by
  by_cases z : δ = 0
  · exact ⟨1, zero_lt_one, fun _ _ _ _ => z⟩
  have hp := abs_pos.mpr z
  have h : 0 < |δ| / 3 := by linarith only [hp]
  apply ((bound _ h).and (vanish _ h)).mono
  intro r both hit
  exact False.elim (by linarith only [hp, both.1 hit, both.2])

/-- With a vanishing allowance, coverage locks to exactly one family at
all sufficiently small scales. The other family fails to cover its band,
though it could still provide reports at some individual targets. -/
theorem family_lock (h : a₁ ≠ 0 ∨ a₂ ≠ 0) (hv : 0 < V) (hu : V < U)
    (cover : NearTip (fun r => P r ∨ Q r))
    (left : DefectBound P (a₂ * U - a₁ * V) A)
    (right : DefectBound Q (a₁ * U - a₂ * V) A)
    (vanish : ∀ ε : ℝ, 0 < ε → NearTip (fun r => A r ≤ ε)) :
    a₂ ≠ 0 ∧ ((a₁ / a₂ = U / V ∧ NearTip (fun r => P r ∧ ¬ Q r)) ∨
      (a₁ / a₂ = V / U ∧ NearTip (fun r => Q r ∧ ¬ P r))) := by
  obtain ⟨one, two, excl⟩ := reciprocal_resonance h hv hu
  have hits := cover.and ((exact_defect left vanish).and (exact_defect right vanish))
  obtain ⟨ρ, hρ, all⟩ := hits
  have tip := all (ρ / 2) (by linarith only [hρ]) (by linarith only [hρ])
  rcases tip.1 with hit | hit
  · have z := tip.2.1 hit
    have miss : a₁ * U - a₂ * V ≠ 0 := fun w => excl ⟨z, w⟩
    refine ⟨(one.mp z).1, Or.inl ⟨(one.mp z).2, ρ, hρ, ?_⟩⟩
    intro r hr hlt
    obtain ⟨either, _, q⟩ := all r hr hlt
    have no : ¬ Q r := fun x => miss (q x)
    exact ⟨either.resolve_right no, no⟩
  · have z := tip.2.2 hit
    have miss : a₂ * U - a₁ * V ≠ 0 := fun w => excl ⟨w, z⟩
    refine ⟨(two.mp z).1, Or.inr ⟨(two.mp z).2, ρ, hρ, ?_⟩⟩
    intro r hr hlt
    obtain ⟨either, p, _⟩ := all r hr hlt
    have no : ¬ P r := fun x => miss (p x)
    exact ⟨either.resolve_left no, no⟩

end PairedCuts
