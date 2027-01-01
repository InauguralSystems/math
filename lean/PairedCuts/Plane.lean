import PairedCuts.Geometry
import PairedCuts.Mixtures

/-! Exact plane criterion. The largest side is defined as zero in the absence
of a positive square. The dummy is a report, never a geometric witness. -/
set_option autoImplicit false
noncomputable section
open Set Filter Topology
namespace PairedCuts

variable {Γ : Set ℂ} {K R : Set (ℝ × ℝ)} {s a : ℝ}

def SquareMaximum (Γ : Set ℂ) (s : ℝ) : Prop :=
  0 ≤ s ∧ (0 < s → InscribedSquare Γ s) ∧
  ∀ t : ℝ, 0 < t → InscribedSquare Γ t → t ≤ s

theorem square_max_exists (hc : IsCompact Γ) : ∃ s, SquareMaximum Γ s := by
  obtain ⟨s, hs⟩ := largest_exists (sideSet_compact hc) (sideSet_zero Γ)
  exact ⟨s, (sideSet_order hs.1).1, fun h => (diagonal_iff_square Γ h).mp hs.1,
    fun t ht square => hs.2 t ((diagonal_iff_square Γ ht).mpr square)⟩

theorem max_diagonal (hs : SquareMaximum Γ s) (hz : (0,0) ∈ K)
    (diag : ∀ {t : ℝ}, 0 < t → ((t,t) ∈ K ↔ InscribedSquare Γ t)) :
    Largest K s := by
  constructor
  · rcases hs.1.eq_or_lt with h | h
    · exact h ▸ hz
    · exact (diag h).mpr (hs.2.1 h)
  · intro t ht
    rcases le_or_gt t 0 with h | h
    · exact h.trans hs.1
    · exact hs.2.2 t h ((diag h).mp ht)

/-- Equation (1). A single compact set suffices. In the nontrivial case
the limit has four distinct vertices on this very set. -/
theorem paired_square_limit (hc : IsCompact Γ) :
    ∃ s, SquareMaximum Γ s ∧ Tendsto (score (genuineSet Γ)) (𝓝[>] (0 : ℝ)) (𝓝 s) := by
  obtain ⟨s, hs⟩ := square_max_exists hc
  have hd := max_diagonal hs (sideSet_zero Γ) (diagonal_iff_square Γ)
  exact ⟨s, hs, score_limit (sideSet_compact hc) (fun _ => sideSet_order) hd
    (genuineSet_subset Γ) (diagonal_mem_genuineSet hd.1)⟩

def Supports (R : Set (ℝ × ℝ)) (a : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ m : Mix R, m.gap ≤ ε ∧ a ≤ m.short

theorem supported_iff_square (hc : IsCompact K)
    (ho : ∀ p ∈ K, 0 ≤ p.2 ∧ p.2 ≤ p.1) (hz : (0,0) ∈ R) (sub : R ⊆ K)
    (diag : ∀ {t : ℝ}, 0 < t → ((t,t) ∈ K ↔ InscribedSquare Γ t))
    (keep : ∀ t : ℝ, (t,t) ∈ K → (t,t) ∈ R) (ha : 0 < a) :
    Supports R a ↔ ∃ s, a ≤ s ∧ InscribedSquare Γ s := by
  obtain ⟨s, hs⟩ := largest_exists hc (sub hz)
  rw [Supports, ← threshold_iff hc ho hs sub (keep _ hs.1)]
  constructor
  · exact fun h => ⟨s, h, (diag (ha.trans_le h)).mp hs.1⟩
  · rintro ⟨t, ht, sq⟩
    exact ht.trans (hs.2 t ((diag (ha.trans_le ht)).mpr sq))

theorem rectangle_criterion (hc : IsCompact Γ) (ha : 0 < a) :
    Supports (genuineSet Γ) a ↔ ∃ s, a ≤ s ∧ InscribedSquare Γ s :=
  supported_iff_square (sideSet_compact hc) (fun _ => sideSet_order)
    (genuineSet_zero Γ) (genuineSet_subset Γ) (diagonal_iff_square Γ)
    (fun _ => diagonal_mem_genuineSet) ha

theorem curve_criterion {γ : ℝ → ℂ} (hγ : ContinuousOn γ (Icc 0 1)) (ha : 0 < a) :
    Supports (genuineSet (γ '' Icc 0 1)) a ↔
    ∃ s, a ≤ s ∧ InscribedSquare (γ '' Icc 0 1) s :=
  rectangle_criterion (isCompact_Icc.image_of_continuousOn hγ) ha

/-- Dual obstruction. One finite slope separates *every* report from
the target when no square of at least that size exists. -/
theorem no_square_iff_penalty (hc : IsCompact Γ) (ha : 0 < a) :
    (¬ ∃ t, a ≤ t ∧ InscribedSquare Γ t) ↔
    ∃ b C : ℝ, b < a ∧ 0 < C ∧ ∀ p ∈ genuineSet Γ, p.2 ≤ b + C * (p.1 - p.2) := by
  constructor
  · intro none
    obtain ⟨s, hs⟩ := square_max_exists hc
    have lt : s < a :=
      lt_of_not_ge fun ge => none ⟨s, ge, hs.2.1 (ha.trans_le ge)⟩
    obtain ⟨b, hsb, hba⟩ := exists_between lt
    have hd := max_diagonal hs (sideSet_zero Γ) (diagonal_iff_square Γ)
    obtain ⟨C, hC, hb⟩ := gap_penalty (sideSet_compact hc) (fun _ => sideSet_order) hd hsb
    exact ⟨b, C, hba, hC, fun p hp => hb p hp.1⟩
  · rintro ⟨b, C, hba, _, bound⟩ ⟨t, ht, sq⟩
    have h := bound (t,t) ((genuine_diagonal_iff_square Γ (ha.trans_le ht)).mpr sq)
    have ht' : t ≤ b := by simpa using h
    exact hba.not_ge (ht.trans ht')

end PairedCuts
