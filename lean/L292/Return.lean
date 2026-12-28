import L292.Align
import L292.Tangent

/-! # A regular orbit closes up

Sample a trajectory at integer times and reduce modulo the period lattice.
Near an accumulation point, all nearby points of the level are on one
short integral arc. Two samples on that arc force an exact positive return
by uniqueness of the flow. No classification of one-manifolds is needed.
-/

namespace L292
open Set Filter Topology Function

variable {γ : ℝ → ℂ} {f : ℝ × ℝ → ℝ} {z : ℝ → ℝ × ℝ}

private theorem samples (hp : Periodic γ 1) (hf : Continuous f)
    (hper : ∀ p : ℝ × ℝ, ∀ m n : ℤ, f (p.1 + m, p.2 + n) = f p)
    (hz : ∀ t, f (z t) = f (z 0)) :
    ∃ p, f p = f (z 0) ∧ ∀ U ∈ 𝓝 p, ∃ i j : ℕ, i < j ∧
      (∃ q ∈ U, f q = f p ∧ ends γ q = ends γ (z i)) ∧
      (∃ q ∈ U, f q = f p ∧ ends γ q = ends γ (z j)) := by
  let r (i : ℕ) := (Int.fract (z i).1, Int.fract (z i).2)
  have hr (i : ℕ) : f (r i) = f (z 0) := by
    rw [← hper (r i) ⌊(z i).1⌋ ⌊(z i).2⌋]
    simpa only [r, Int.fract_add_floor, Prod.mk.eta] using hz i
  have he (i : ℕ) : ends γ (r i) = ends γ (z i) := by
    have h (x : ℝ) : γ (Int.fract x) = γ x := by
      simpa only [Int.fract_add_floor] using (shift_period hp (Int.fract x) ⌊x⌋).symm
    simp [ends, r, h]
  have hk : IsCompact (Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1) := isCompact_Icc.prod isCompact_Icc
  obtain ⟨p, _, φ, hφ, ht⟩ := hk.tendsto_subseq (x := r) (fun _ =>
    ⟨⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩,
     ⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩⟩)
  have hpf : f p = f (z 0) := (isClosed_eq hf continuous_const).mem_of_tendsto ht
    (Eventually.of_forall fun i => hr (φ i))
  refine ⟨p, hpf, ?_⟩
  intro U hU
  obtain ⟨n, hn⟩ := eventually_atTop.1 (ht.eventually hU)
  exact ⟨φ n, φ (n + 1), hφ (Nat.lt_succ_self n),
    ⟨_, hn n le_rfl, (hr _).trans hpf.symm, he _⟩,
    ⟨_, hn (n + 1) (Nat.le_succ n), (hr _).trans hpf.symm, he _⟩⟩

/-- Every orbit on a regular periodic level returns to its ordered chord. -/
theorem positive_return (hp : Periodic γ 1) (hi : InjOn γ (Ico 0 1))
    (hf : ContDiff ℝ 2 f)
    (hper : ∀ p : ℝ × ℝ, ∀ m n : ℤ, f (p.1 + m, p.2 + n) = f p)
    (hsym : ∀ p, f p.swap = f p)
    (hz : ∀ t, HasDerivAt z (tangent f (z t)) t)
    (hreg : ∀ p, f p = f (z 0) → fderiv ℝ f p ≠ 0) :
    ∃ t : ℝ, 0 < t ∧ ends γ (z t) = ends γ (z 0) := by
  obtain ⟨hX, hXp, _, hne, hconst⟩ := tangent_spec hf hper hsym
  obtain ⟨p, hpf, hs⟩ := samples hp hf.continuous hper (hconst z hz)
  obtain ⟨w, hw0, hw, hw'⟩ := exists_flow _ hX hXp p
  have hd := hreg (w 0) (hw0 ▸ hpf)
  have hdw : deriv w 0 ≠ 0 := (hw' 0).deriv ▸ hne _ hd
  have hlocal := local_arc (hf.of_le (by norm_num)) hw hd hdw (hconst w hw')
  rw [hw0] at hlocal
  obtain ⟨i, j, hij, ⟨q, hq, hqf, hqe⟩, ⟨r, hr, hrf, hre⟩⟩ := hs _ hlocal
  obtain ⟨a, ha, ea⟩ := hq hqf
  obtain ⟨b, hb, eb⟩ := hr hrf
  subst q r
  have hab := align hp hi hX hXp hz hw' hre.symm (a - b - i)
  have hai := align hp hi hX hXp hw' hz hqe (-(i : ℝ))
  rw [show a - b - (i : ℝ) + b = - (i : ℝ) + a by ring] at hab
  rw [neg_add_cancel] at hai
  refine ⟨_, ?_, hab.trans hai⟩
  have hgap : (i : ℝ) + 1 ≤ j := by exact_mod_cast hij
  linarith [ha.1, hb.2]

end L292
