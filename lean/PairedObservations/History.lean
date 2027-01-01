import Mathlib.Topology.Algebra.Ring.Real

/-!
Finite certification from an infinite history (PO1 and PO4).

Only the target must be determined by the complete history. The observations
may leave many labels indistinguishable. Compactness yields a uniform prefix
and a positive error budget, without an algorithm for finding either.
-/

namespace PairedObservations

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]
  {readout : ℕ → X → ℝ} {target : X → ℝ}

/-- For continuous readings and a continuous target on a compact family, exact
determination by the complete history is equivalent to robust determination
to any positive tolerance by a finite prefix. -/
theorem history_iff_finite_prefix (hread : ∀ n, Continuous (readout n))
    (htarget : Continuous target) :
    (∀ x y, (∀ n, readout n x = readout n y) → target x = target y) ↔
    ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∃ η : ℝ, 0 < η ∧
      ∀ x y, (∀ n < N, |readout n x - readout n y| ≤ η) → |target x - target y| < ε := by
  constructor
  · intro hdetermines ε hε
    -- A pair with this much target separation must differ at some reading.
    let bad := {p : X × X | ε ≤ |target p.1 - target p.2|}
    have compact : IsCompact bad :=
      (isClosed_le continuous_const
        ((htarget.comp continuous_fst).sub (htarget.comp continuous_snd)).abs).isCompact
    let I := ℕ × {η : ℝ // 0 < η}
    let : Nonempty I := ⟨(0, ⟨1, one_pos⟩)⟩
    let U (i : I) := ⋃ n < i.1, {p : X × X | i.2.val < |readout n p.1 - readout n p.2|}
    have opened (i : I) : IsOpen (U i) := by
      refine isOpen_iUnion fun n => isOpen_iUnion fun _ => isOpen_lt continuous_const ?_
      exact (((hread n).comp continuous_fst).sub ((hread n).comp continuous_snd)).abs
    have cover : bad ⊆ ⋃ i, U i := by
      rintro ⟨x, y⟩ (hgap : ε ≤ |target x - target y|)
      have hdiff : ¬ ∀ n, readout n x = readout n y :=
        fun h => abs_sub_pos.mp (hε.trans_le hgap) (hdetermines x y h)
      obtain ⟨n, hn⟩ := not_forall.mp hdiff
      obtain ⟨η, hη, hsep⟩ := exists_between (abs_sub_pos.mpr hn)
      exact Set.mem_iUnion.mpr ⟨(n + 1, ⟨η, hη⟩),
        Set.mem_iUnion₂.mpr ⟨n, Nat.lt_succ_self _, hsep⟩⟩
    -- A longer prefix with a smaller margin detects all previously detected pairs.
    have directed : Directed (· ⊆ ·) U := by
      have enlarge (i j : I) (hlen : i.1 ≤ j.1) (hmargin : j.2.val ≤ i.2.val) :
          U i ⊆ U j := by
        intro p hp
        obtain ⟨n, hn, hgap⟩ := Set.mem_iUnion₂.mp hp
        exact Set.mem_iUnion₂.mpr ⟨n, hn.trans_le hlen, hmargin.trans_lt hgap⟩
      intro i j
      exact ⟨(max i.1 j.1, ⟨min i.2.val j.2.val, lt_min i.2.property j.2.property⟩),
        enlarge _ _ (le_max_left _ _) (min_le_left _ _),
        enlarge _ _ (le_max_right _ _) (min_le_right _ _)⟩
    obtain ⟨⟨N, η, hη⟩, detects⟩ := compact.elim_directed_cover U opened cover directed
    refine ⟨N, η, hη, fun x y hclose => lt_of_not_ge fun hgap => ?_⟩
    obtain ⟨n, hn, hsep⟩ := Set.mem_iUnion₂.mp (detects (a := (x, y)) hgap)
    exact (hclose n hn).not_gt hsep
  · intro h x y heq
    apply eq_of_abs_sub_le_all
    intro ε hε
    obtain ⟨N, η, hη, hclose⟩ := h ε hε
    exact (hclose x y fun n _ => by simpa only [heq n, sub_self, abs_zero] using hη.le).le

/-- All labels compatible with the same noisy record give mutually close
target values. The error budget is uniform in the record and the labels. -/
theorem noisy_history (hread : ∀ n, Continuous (readout n)) (htarget : Continuous target)
    (hdetermines : ∀ x y, (∀ n, readout n x = readout n y) → target x = target y)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ N : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∀ (z : Fin N → ℝ) (x y : X),
      (∀ n : Fin N, |readout n x - z n| ≤ δ) →
      (∀ n : Fin N, |readout n y - z n| ≤ δ) → |target x - target y| < ε := by
  obtain ⟨N, η, hη, hclose⟩ :=
    (history_iff_finite_prefix hread htarget).mp hdetermines ε hε
  refine ⟨N, η / 2, half_pos hη, fun z x y hx hy => hclose x y fun n hn => ?_⟩
  let i : Fin N := ⟨n, hn⟩
  calc
    |readout n x - readout n y| ≤ |readout n x - z i| + |z i - readout n y| :=
      abs_sub_le _ _ _
    _ ≤ η / 2 + η / 2 := add_le_add (hx i) (by simpa only [abs_sub_comm (z i)] using hy i)
    _ = η := add_halves η

/-- A real estimate exists for each finite data vector. Choose a compatible
label if one exists. Inconsistent vectors impose no condition. -/
theorem finite_estimator (hread : ∀ n, Continuous (readout n)) (htarget : Continuous target)
    (hdetermines : ∀ x y, (∀ n, readout n x = readout n y) → target x = target y)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ N : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∃ estimate : (Fin N → ℝ) → ℝ,
      ∀ z x, (∀ n : Fin N, |readout n x - z n| ≤ δ) → |estimate z - target x| < ε := by
  classical
  obtain ⟨N, δ, hδ, hc⟩ := noisy_history hread htarget hdetermines hε
  let fits (z : Fin N → ℝ) (x : X) := ∀ n : Fin N, |readout n x - z n| ≤ δ
  refine ⟨N, δ, hδ, fun z => if h : ∃ x, fits z x then target h.choose else 0, ?_⟩
  intro z x hx
  have h : ∃ y, fits z y := ⟨x, hx⟩
  simp only [dite_eq_left h]
  exact hc z h.choose x h.choose_spec hx

end PairedObservations
