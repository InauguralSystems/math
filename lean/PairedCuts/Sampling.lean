import PairedCuts.Plane
import PairedCuts.Approx

/-! Finite samples may change with tolerance. The short-side lower bound
can approach the target from below. Extraction picks a positive-weight
record from the *same* finite sample. -/

set_option autoImplicit false
noncomputable section
open Set Filter Topology
namespace PairedCuts
variable {Γ : Set ℂ} {R : Set (ℝ × ℝ)} {a : ℝ}

/-- All tolerances use one underlying set. No coherence of successive
samples or independence of observations is required. -/
def Approaches (R : Set (ℝ × ℝ)) (a : ℝ) : Prop :=
  ∀ δ : ℝ, 0 < δ → ∃ m : Mix R, m.gap ≤ δ ∧ a - δ ≤ m.short

theorem approaches_iff {s : ℝ} (pen : HasPenalty R s) (mem : (s,s) ∈ R) :
    Approaches R a ↔ a ≤ s := by
  constructor
  · intro h
    by_contra! lt
    obtain ⟨b, hsb, hba⟩ := exists_between lt
    obtain ⟨C, hC, bound⟩ := pen b hsb
    have hp : 0 < 2 * (C + 1) := by linarith
    obtain ⟨m, hgap, hshort⟩ := h _ (div_pos (sub_pos.mpr hba) hp)
    have upper := mix_penalty bound m
    have h3 := mul_le_mul_of_nonneg_left hgap hC.le
    have h4 := div_mul_cancel₀ (a-b) hp.ne'
    linarith only [upper, hshort, h3, h4, hba]
  · intro h δ hδ
    obtain ⟨m, hm, hy⟩ := diagonal_score mem hδ.le
    exact ⟨m, hm, by linarith⟩

theorem approaches_iff_square (hc : IsCompact R)
    (ho : ∀ p ∈ R, 0 ≤ p.2 ∧ p.2 ≤ p.1) (hz : (0,0) ∈ R)
    (diag : ∀ {t : ℝ}, 0 < t → ((t,t) ∈ R ↔ InscribedSquare Γ t))
    (ha : 0 < a) :
    Approaches R a ↔ ∃ s, a ≤ s ∧ InscribedSquare Γ s := by
  obtain ⟨s, hs⟩ := largest_exists hc hz
  have pen : HasPenalty R s := fun _ ha => gap_penalty hc ho hs ha
  rw [approaches_iff pen hs.1]
  constructor
  · exact fun h => ⟨s, h, (diag (ha.trans_le h)).mp hs.1⟩
  · rintro ⟨t, ht, sq⟩
    exact ht.trans (hs.2 t ((diag (ha.trans_le ht)).mpr sq))

/-- Even with arbitrary repetitions, a simultaneous success must occur at a
positive-weight index. For high errors a slope bound on size suffices. -/
theorem extract_with_slope (m : Mix R) {D τ δ : ℝ} (hD : 0 < D)
    (hδ : 0 < δ) (hτ : τ ≤ a)
    (bound : ∀ i, δ ≤ (m.p i).1 - (m.p i).2 →
      δ * (m.p i).2 ≤ D * ((m.p i).1 - (m.p i).2))
    (order : ∀ i, (m.p i).2 ≤ (m.p i).1)
    (size : a ≤ m.short) (budget : D * m.gap < τ * δ) :
    ∃ i, 0 < m.w i ∧ a - τ < (m.p i).2 ∧ (m.p i).1 - (m.p i).2 < δ := by
  by_contra bad
  have per (i : Fin m.n) :
      δ * (m.w i * (m.p i).2) ≤ (δ * (a - τ)) * m.w i +
        D * (m.w i * ((m.p i).1 - (m.p i).2)) := by
    rcases (m.nonneg i).eq_or_lt with hz | hw
    · rw [← hz]; simp
    have aux : δ * (m.p i).2 ≤ δ * (a - τ) + D * ((m.p i).1 - (m.p i).2) := by
      by_cases hs : a - τ < (m.p i).2
      · have hg : δ ≤ (m.p i).1 - (m.p i).2 :=
          le_of_not_gt fun h => bad ⟨i, hw, hs, h⟩
        exact (bound i hg).trans (le_add_of_nonneg_left (mul_nonneg hδ.le (sub_nonneg.mpr hτ)))
      · exact (mul_le_mul_of_nonneg_left (le_of_not_gt hs) hδ.le).trans
          (le_add_of_nonneg_right (mul_nonneg hD.le (sub_nonneg.mpr (order i))))
    linarith only [mul_le_mul_of_nonneg_left aux hw.le]
  have sum := Finset.sum_le_sum (s := Finset.univ) (fun i _ => per i)
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, m.total,
    ← Finset.mul_sum] at sum
  unfold Mix.short at size
  unfold Mix.gap at budget
  linarith only [sum, mul_le_mul_of_nonneg_left size hδ.le, budget]

/-- The product condition permits different budgets for loss of size (τ)
and defect (δ). D can be any common bound on the observed short sides. -/
theorem extract_record (m : Mix R) {D τ δ : ℝ} (hD : 0 < D)
    (hδ : 0 < δ) (hτ : τ ≤ a) (bound : ∀ i, (m.p i).2 ≤ D)
    (order : ∀ i, (m.p i).2 ≤ (m.p i).1)
    (size : a ≤ m.short) (budget : D * m.gap < τ * δ) :
    ∃ i, 0 < m.w i ∧ a - τ < (m.p i).2 ∧ (m.p i).1 - (m.p i).2 < δ := by
  refine extract_with_slope m hD hδ hτ ?_ order size budget
  intro i hg
  linarith only [mul_le_mul_of_nonneg_left (bound i) hδ.le,
    mul_le_mul_of_nonneg_left hg hD.le]

theorem approximate_criterion (hc : IsCompact Γ) (ha : 0 < a) :
    Approaches (approxSet Γ) a ↔ ∃ s, a ≤ s ∧ InscribedSquare Γ s :=
  approaches_iff_square (approxSet_compact hc) (fun _ => approxSet_order)
    (approxSet_zero Γ) (approx_diagonal_iff_square Γ) ha

theorem same_limit (hc : IsCompact Γ) :
    ∃ s, SquareMaximum Γ s ∧
      Tendsto (score (genuineSet Γ)) (𝓝[>] (0 : ℝ)) (𝓝 s) ∧
      Tendsto (score (approxSet Γ)) (𝓝[>] (0 : ℝ)) (𝓝 s) := by
  obtain ⟨s, hs, lim⟩ := paired_square_limit hc
  have hd := max_diagonal hs (approxSet_zero Γ) (approx_diagonal_iff_square Γ)
  exact ⟨s, hs, lim, score_limit (approxSet_compact hc) (fun _ => approxSet_order) hd
    (Set.Subset.refl _) hd.1⟩

end PairedCuts
