import PairedCuts.Escape
import PairedCuts.Sampling

/-! The observation space can be the entire plane. We charge distance to the
same fixed compact target for *each* vertex. No common bound on the sizes
of successive batches or their spatial extent is needed. -/
set_option autoImplicit false
noncomputable section
open Set Filter Topology
namespace PairedCuts
variable {Γ : Set ℂ} {s a : ℝ}

theorem global_penalty (hc : IsCompact Γ) (hne : Γ.Nonempty) (hs : SquareMaximum Γ s) :
    HasPenalty (nearbySet Γ univ) s := by
  obtain ⟨Ω, hΩ, sub, M, hm, outside⟩ := escape_bound hc hne
  have hd := max_diagonal hs (nearbySet_zero Γ Ω)
    (nearby_diagonal_iff_square hc.isClosed hne sub)
  intro b hb
  obtain ⟨C, hC, inside⟩ :=
    gap_penalty (nearbySet_compact hΩ) (fun _ => nearbySet_order) hd hb
  refine ⟨C + M, add_pos hC hm, fun p hp => ?_⟩
  have gap := sub_nonneg.mpr (nearbySet_order hp).2
  by_cases h : p ∈ nearbySet Γ Ω
  · linarith only [inside p h, mul_nonneg hm.le gap]
  · linarith only [hs.1, hb, outside p hp h, mul_nonneg hC.le gap]

/-- The *same* largest side is recovered in all three protocols. -/
theorem three_limits (hc : IsCompact Γ) (hne : Γ.Nonempty) :
    ∃ s, SquareMaximum Γ s ∧
      Tendsto (score (genuineSet Γ)) (𝓝[>] (0 : ℝ)) (𝓝 s) ∧
      Tendsto (score (approxSet Γ)) (𝓝[>] (0 : ℝ)) (𝓝 s) ∧
      Tendsto (score (nearbySet Γ univ)) (𝓝[>] (0 : ℝ)) (𝓝 s) := by
  obtain ⟨s, hs, exactLim, approxLim⟩ := same_limit hc
  have hd := max_diagonal hs (nearbySet_zero Γ univ)
    (nearby_diagonal_iff_square hc.isClosed hne (subset_univ _))
  exact ⟨s, hs, exactLim, approxLim, penalty_limit (global_penalty hc hne hs) hd.1⟩

theorem nearby_criterion (hc : IsCompact Γ) (hne : Γ.Nonempty) (ha : 0 < a) :
    Approaches (nearbySet Γ univ) a ↔ ∃ t, a ≤ t ∧ InscribedSquare Γ t := by
  obtain ⟨s, hs⟩ := square_max_exists hc
  have hd := max_diagonal hs (nearbySet_zero Γ univ)
    (nearby_diagonal_iff_square hc.isClosed hne (subset_univ _))
  rw [approaches_iff (global_penalty hc hne hs) hd.1]
  constructor
  · exact fun h => ⟨s, h, hs.2.1 (ha.trans_le h)⟩
  · rintro ⟨t, ht, sq⟩
    exact ht.trans (hs.2.2 t (ha.trans_le ht) sq)

/-- The direct input format for a finite experimental batch. -/
structure Batch where
  n : ℕ
  A : Fin n → ℂ
  B : Fin n → ℂ
  C : Fin n → ℂ
  D : Fin n → ℂ
  w : Fin n → ℝ
  nonneg : ∀ i, 0 ≤ w i
  total : ∑ i, w i = 1

def Batch.sizeMean (b : Batch) : ℝ :=
  ∑ i, b.w i * shortLength (b.A i) (b.B i) (b.D i)

def Batch.errorMean (b : Batch) (Γ : Set ℂ) : ℝ :=
  ∑ i, b.w i * nearbyError Γ (b.A i) (b.B i) (b.C i) (b.D i)

def Batch.mix (b : Batch) (Γ : Set ℂ) : Mix (nearbySet Γ univ) :=
  ⟨b.n, fun i => nearbyReport Γ (b.A i) (b.B i) (b.C i) (b.D i), b.w,
    fun _ => nearbyReport_mem (mem_univ _) (mem_univ _) (mem_univ _) (mem_univ _),
    b.nonneg, b.total⟩

theorem Batch.gap_eq (b : Batch) (Γ : Set ℂ) : (b.mix Γ).gap = b.errorMean Γ := by
  simp only [Mix.gap, Batch.mix, nearbyReport_gap, errorMean]
  rfl

/-- Unpacked certificate, with no dummy and no bounded window. -/
theorem batch_criterion (hc : IsCompact Γ) (hne : Γ.Nonempty) (ha : 0 < a) :
    (∀ ε : ℝ, 0 < ε → ∃ b : Batch, b.errorMean Γ ≤ ε ∧ a - ε ≤ b.sizeMean) ↔
    ∃ t, a ≤ t ∧ InscribedSquare Γ t := by
  constructor
  · intro h
    apply (nearby_criterion hc hne ha).mp
    intro ε he
    obtain ⟨b, bound, size⟩ := h ε he
    exact ⟨b.mix Γ, (b.gap_eq Γ).trans_le bound, size⟩
  · rintro ⟨t, ht, A, u, v, hA, hB, hC, hD, _, hu, hv, ho⟩ ε he
    let b : Batch := ⟨1, fun _ => A, fun _ => A + u, fun _ => A + u + v, fun _ => A + v,
      fun _ => 1, fun _ => zero_le_one, by simp⟩
    have zero : nearbyError Γ A (A + u) (A + u + v) (A + v) = 0 := by
      refine (nearbyError_eq_zero_iff hc.isClosed hne _ _ _ _).mpr ⟨?_, hA, hB, hC, hD⟩
      rw [squareError_eq_zero_iff, add_sub_cancel_left, add_sub_cancel_left, hu, hv]
      exact ⟨⟨rfl,rfl⟩,ho⟩
    refine ⟨b, ?_, ?_⟩
    · simpa [b, Batch.errorMean, zero] using he.le
    · simpa [b, Batch.sizeMean, shortLength, hu, hv] using
        (show a - ε ≤ t from (sub_le_self a he.le).trans ht)

/-- High readings and low errors must coincide. The high readings only need
to occur along a subsequence when the errors converge to zero. -/
theorem square_of_history (hc : IsCompact Γ) (hne : Γ.Nonempty) (ha : 0 < a)
    (b : ℕ → Batch) (err : Tendsto (fun i => (b i).errorMean Γ) atTop (𝓝 0))
    (size : ∀ ε : ℝ, 0 < ε → ∀ N : ℕ, ∃ n ≥ N, a - ε ≤ (b n).sizeMean) :
    ∃ t, a ≤ t ∧ InscribedSquare Γ t := by
  apply (batch_criterion hc hne ha).mp
  intro ε he
  obtain ⟨N, hN⟩ := eventually_atTop.1 (err.eventually (gt_mem_nhds he))
  obtain ⟨n, hn, hs⟩ := size ε he N
  exact ⟨b n, (hN n hn).le, hs⟩

/-- Finite, deterministic extraction even with unbounded outliers. The
result is one measured quadruple, with positive weight, passing both tests.
It need not itself be an exact square. -/
theorem batch_extract (hc : IsCompact Γ) (hne : Γ.Nonempty) (b : Batch)
    {τ δ : ℝ} (hδ : 0 < δ) (hτ : τ ≤ a) (size : a ≤ b.sizeMean)
    (budget : (Metric.diam Γ + δ) * b.errorMean Γ < τ * δ) :
    ∃ i, 0 < b.w i ∧ a - τ < shortLength (b.A i) (b.B i) (b.D i) ∧
      nearbyError Γ (b.A i) (b.B i) (b.C i) (b.D i) < δ := by
  have pos := add_pos_of_nonneg_of_pos (Metric.diam_nonneg (s := Γ)) hδ
  rw [← b.gap_eq Γ] at budget
  have slope : ∀ i, δ ≤ ((b.mix Γ).p i).1 - ((b.mix Γ).p i).2 →
      δ * ((b.mix Γ).p i).2 ≤ (Metric.diam Γ + δ) *
      (((b.mix Γ).p i).1 - ((b.mix Γ).p i).2) := by
    intro i
    simp only [Batch.mix, nearbyReport_gap]
    intro hg
    change δ * shortLength (b.A i) (b.B i) (b.D i) ≤ _
    have h := shortLength_le_diam_add_nearbyError hc hne (b.A i) (b.B i) (b.C i) (b.D i)
    linarith only [mul_le_mul_of_nonneg_left h hδ.le,
      mul_le_mul_of_nonneg_left hg (Metric.diam_nonneg (s := Γ))]
  obtain ⟨i, hi, hs, hg⟩ := extract_with_slope (b.mix Γ) pos hδ hτ slope
    (fun i => (nearbySet_order ((b.mix Γ).mem i)).2) size budget
  exact ⟨i, hi, hs, (nearbyReport_gap Γ _ _ _ _).symm.trans_lt hg⟩

end PairedCuts
