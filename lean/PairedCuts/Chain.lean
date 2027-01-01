import PairedCuts.Plane
import Mathlib.Analysis.Asymptotics.SpecificAsymptotics

/-!
# A chain of paired rectangle reports

A family with every positive long side up to a width w would generate
an infinite trajectory with matching consecutive sides. The quantifier
over such families is conditional. No square-free loop is constructed.
-/

set_option autoImplicit false
noncomputable section
open Set Filter Topology
namespace PairedCuts

variable {Γ : Set ℂ} {x : ℕ → ℝ}

/-- Stay in the *given* family of reports. Positivity of all entries
excludes the dummy. No measurable or continuous selection is required. -/
theorem chain_of_width {R : Set (ℝ × ℝ)} {w a : ℝ} (sub : R ⊆ genuineSet Γ)
    (width : ∀ t ∈ Ioc 0 w, ∃ y, (t, y) ∈ R) (ha : a ∈ Ioc 0 w) :
    ∃ x : ℕ → ℝ, x 0 = a ∧ (∀ n, x n ∈ Ioc 0 w) ∧ ∀ n, (x n, x (n+1)) ∈ R := by
  have next : ∀ t : Ioc (0 : ℝ) w, ∃ y : Ioc (0 : ℝ) w, (t.val, y.val) ∈ R := by
    intro t
    obtain ⟨y, hy⟩ := width t.val t.property
    rcases mem_genuineSet_iff.mp (sub hy) with dummy | ⟨pos, le, _⟩
    · exact (t.property.1.ne' (congrArg Prod.fst dummy)).elim
    · exact ⟨⟨y, pos, le.trans t.property.2⟩, hy⟩
  let f := fun t => Classical.choose (next t)
  let u : ℕ → Ioc (0 : ℝ) w := Nat.rec ⟨a, ha⟩ (fun _ t => f t)
  exact ⟨fun n => (u n).val, rfl, fun n => (u n).property,
    fun n => Classical.choose_spec (next (u n))⟩

/-- Exact empirical endpoint identity for any observable, including
indicator functions. Taking f = id gives the mean gap formula. -/
theorem empirical_endpoints (u : ℕ → ℝ) (f : ℝ → ℝ) (n : ℕ) :
    (∑ i ∈ Finset.range n, f (u i)) / (n : ℝ) -
    (∑ i ∈ Finset.range n, f (u (i+1))) / (n : ℝ) =
    (f (u 0) - f (u n)) / (n : ℝ) := by
  rw [← sub_div, ← Finset.sum_sub_distrib, Finset.sum_range_sub' (fun i => f (u i))]

/-- Any positive limiting length gives a square on the same compact set.
The proof closes the chain in sideSet, since genuineSet need not be closed. -/
theorem chain_limit (hc : IsCompact Γ) (step : ∀ n, (x n, x (n+1)) ∈ genuineSet Γ) :
    ∃ s : ℝ, 0 ≤ s ∧ Tendsto x atTop (𝓝 s) ∧ (0 < s → InscribedSquare Γ s) := by
  have ord (n : ℕ) : 0 ≤ x (n+1) ∧ x (n+1) ≤ x n := sideSet_order (step n).1
  have nonneg (n : ℕ) : 0 ≤ x n := (ord n).1.trans (ord n).2
  have lower : BddBelow (range x) := ⟨0, by rintro _ ⟨n, rfl⟩; exact nonneg n⟩
  have lim := tendsto_atTop_ciInf (antitone_nat_of_succ_le (fun n => (ord n).2)) lower
  refine ⟨⨅ n, x n, le_ciInf nonneg, lim, fun pos => (diagonal_iff_square Γ pos).mp ?_⟩
  exact (sideSet_compact hc).isClosed.mem_of_tendsto
    (lim.prodMk_nhds (lim.comp (tendsto_add_atTop_nat 1)))
    (Eventually.of_forall fun n => (step n).1)

/-- The mean gap always vanishes along a chain, even when squares exist. -/
theorem chain_mean_gap (hc : IsCompact Γ) (step : ∀ n, (x n, x (n+1)) ∈ genuineSet Γ) :
    Tendsto (fun n : ℕ => (∑ i ∈ Finset.range n, (x i - x (i+1))) / (n : ℝ))
      atTop (𝓝 0) := by
  obtain ⟨s, _, lim, _⟩ := chain_limit hc step
  simp only [Finset.sum_range_sub']
  exact (tendsto_const_nhds.sub lim).div_atTop tendsto_natCast_atTop_atTop

/-- Without a positive square every chain converges to zero. -/
theorem chain_collapse (hc : IsCompact Γ) (none : ¬ ∃ s : ℝ, 0 < s ∧ InscribedSquare Γ s)
    (step : ∀ n, (x n, x (n+1)) ∈ genuineSet Γ) :
    Tendsto x atTop (𝓝 0) := by
  obtain ⟨s, hs, lim, sq⟩ := chain_limit hc step
  rcases hs.eq_or_lt with h | pos
  · exact h.symm ▸ lim
  · exact (none ⟨s, pos, sq pos⟩).elim

/-- With the dummy excluded, descent is strict under square exclusion. -/
theorem chain_strict (none : ¬ ∃ s : ℝ, 0 < s ∧ InscribedSquare Γ s)
    (pos : ∀ n, 0 < x n) (step : ∀ n, (x n, x (n+1)) ∈ genuineSet Γ) :
    StrictAnti x := by
  apply strictAnti_nat_of_succ_lt
  intro n
  apply lt_of_le_of_ne (sideSet_order (step n).1).2
  intro he
  have same : (x n, x n) ∈ genuineSet Γ := by
    simpa only [show x (n+1) = x n from he] using step n
  exact none ⟨x n, pos n, (genuine_diagonal_iff_square Γ (pos n)).mp same⟩

/-- The matching empirical distributions cannot keep positive mean short
side under square exclusion. The shift by one selects the short side. -/
theorem chain_mean_short (hc : IsCompact Γ) (none : ¬ ∃ s : ℝ, 0 < s ∧ InscribedSquare Γ s)
    (step : ∀ n, (x n, x (n+1)) ∈ genuineSet Γ) :
    Tendsto (fun n : ℕ => (∑ i ∈ Finset.range n, x (i+1)) / (n : ℝ)) atTop (𝓝 0) := by
  have shifted : Tendsto (fun i => x (i+1)) atTop (𝓝 0) :=
    (chain_collapse hc none step).comp (tendsto_add_atTop_nat 1)
  simpa only [div_eq_mul_inv, mul_comm] using shifted.cesaro

end PairedCuts
