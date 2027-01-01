import PairedCuts.Cuts
import PairedCuts.Exponent

set_option autoImplicit false

/-!
Combine the cut argument and the power estimates. Calm denotes the
existence of a turn-calm sequence. The recurrence implication and the two
analytic defect bounds are hypotheses, as is the template radius data.
-/

namespace PairedCuts

/-- The diagonal scale window at search level n. -/
def TipWindow (n : ℕ) (r : ℝ) : Prop := 0 < r ∧ r < 1 / ((n : ℝ) + 1)

/-- Full coverage at a fixed scale and search bound. Assignments inside
the report may still depend on the target. -/
def FullBand {X : Type} (L : ℝ → X → ℕ → Prop) (k : ℕ) (r : ℝ) : Prop :=
  ∀ x, L r x k

variable {X Y : Type} {L : ℝ → X → ℕ → Prop} {R : ℝ → Y → ℕ → Prop}
variable {Calm : Prop} {A : ℝ → ℝ} {b c d ν a₁ a₂ : ℝ}

private theorem tip_cover (hl : Relaxes L) (hr : Relaxes R) (seq : Recurs TipWindow L R) :
    ∃ k, NearTip (fun r => FullBand L k r ∨ FullBand R k r) := by
  have pos (n : ℕ) : 0 < (n : ℝ) + 1 := add_pos_of_nonneg_of_pos (Nat.cast_nonneg n) zero_lt_one
  have nested : ∀ i j, i ≤ j → ∀ r, TipWindow j r → TipWindow i r := by
    intro i j hij r h
    have le := one_div_le_one_div_of_le (pos i) (add_le_add_left (Nat.cast_le.mpr hij) 1)
    exact ⟨h.1, h.2.trans_le le⟩
  obtain ⟨k, cover⟩ := (recurs_iff_uniform nested hl hr).mp seq
  exact ⟨k, 1 / ((k : ℝ) + 1), one_div_pos.mpr (pos k), fun r h t => cover r ⟨h, t⟩⟩

/-- A fixed shortfall at arbitrarily small scales suffices. This version
does not require the entire allowance function to tend to zero. -/
theorem calm_of_defect_gap {δ₁ δ₂ : ℝ} (hl : Relaxes L) (hr : Relaxes R)
    (geometry : ¬ Calm → Recurs TipWindow L R)
    (left : ∀ k, DefectBound (FullBand L k) δ₁ A)
    (right : ∀ k, DefectBound (FullBand R k) δ₂ A)
    (gap : ∃ γ : ℝ, 0 < γ ∧ ∀ ρ : ℝ, 0 < ρ →
      ∃ r, 0 < r ∧ r < ρ ∧ A r + γ < min |δ₁| |δ₂|) :
    Calm := by
  apply Classical.byContradiction
  intro noCalm
  obtain ⟨k, cover⟩ := tip_cover hl hr (geometry noCalm)
  exact defect_obstruction (left k) (right k) gap cover

/-- For a nonzero drift pair and vanishing allowance, failure of Calm
forces one resonant family to cover every target with a single fixed
bound at every sufficiently small scale. At that bound the other family
misses at least one target at each such scale. -/
theorem spiral_lock (hl : Relaxes L) (hr : Relaxes R)
    (geometry : ¬ Calm → Recurs TipWindow L R)
    (box : RadiusBox b c d) (par : 1 + c^2 = b^2 + d^2) (hn : 0 < ν)
    (drift : a₁ ≠ 0 ∨ a₂ ≠ 0)
    (left : ∀ k, DefectBound (FullBand L k)
      (a₂ * (1 - d^(2 + ν)) - a₁ * (b^(2 + ν) - c^(2 + ν))) A)
    (right : ∀ k, DefectBound (FullBand R k)
      (a₁ * (1 - d^(2 + ν)) - a₂ * (b^(2 + ν) - c^(2 + ν))) A)
    (vanish : ∀ ε : ℝ, 0 < ε → NearTip (fun r => A r ≤ ε)) :
    let U := 1 - d^(2 + ν)
    let V := b^(2 + ν) - c^(2 + ν)
    ¬ Calm → ∃ k, a₂ ≠ 0 ∧
      ((a₁ / a₂ = U / V ∧ NearTip (fun r => FullBand L k r ∧ ¬ FullBand R k r)) ∨
       (a₁ / a₂ = V / U ∧ NearTip (fun r => FullBand R k r ∧ ¬ FullBand L k r))) := by
  intro U V noCalm
  obtain ⟨k, cover⟩ := tip_cover hl hr (geometry noCalm)
  obtain ⟨hv, hu, _⟩ := power_separation box par hn
  exact ⟨k, family_lock drift hv hu cover (left k) (right k) vanish⟩

/-- In particular, equal nonzero drifts (including −1 on both arms in
PR 27) force Calm under the recurrence and error hypotheses. -/
theorem calm_of_equal_drift {a : ℝ} (hl : Relaxes L) (hr : Relaxes R)
    (geometry : ¬ Calm → Recurs TipWindow L R)
    (box : RadiusBox b c d) (par : 1 + c^2 = b^2 + d^2) (hn : 0 < ν) (ha : a ≠ 0)
    (left : ∀ k, DefectBound (FullBand L k)
      (a * (1 - d^(2 + ν)) - a * (b^(2 + ν) - c^(2 + ν))) A)
    (right : ∀ k, DefectBound (FullBand R k)
      (a * (1 - d^(2 + ν)) - a * (b^(2 + ν) - c^(2 + ν))) A)
    (vanish : ∀ ε : ℝ, 0 < ε → NearTip (fun r => A r ≤ ε)) :
    Calm := by
  apply Classical.byContradiction
  intro noCalm
  obtain ⟨_, _, either⟩ :=
    spiral_lock hl hr geometry box par hn (Or.inl ha) left right vanish noCalm
  obtain ⟨hv, hu, _⟩ := power_separation box par hn
  rw [div_self ha] at either
  rcases either with ⟨eq, _⟩ | ⟨eq, _⟩
  · exact hu.ne' (by simpa using (div_eq_iff hv.ne').mp eq.symm)
  · exact hu.ne (by simpa using (div_eq_iff (hv.trans hu).ne').mp eq.symm)

end PairedCuts
