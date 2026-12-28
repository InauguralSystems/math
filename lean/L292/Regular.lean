import L292.Return
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! # L292 at regular lengths

Use the actual length for the regular-value condition and the squared length
for the tangent field. The latter is C² even on the diagonal.
-/

namespace L292
open Set Function

noncomputable def rho (γ : ℝ → ℂ) (p : ℝ × ℝ) : ℝ := ‖γ p.2 - γ p.1‖

/-- The length map has nonzero differential at every chord of length s.
The lifted coordinates are the two endpoint parameters, each modulo 1. -/
def RegularLength (γ : ℝ → ℂ) (s : ℝ) : Prop :=
  ∀ p, rho γ p = s → fderiv ℝ (rho γ) p ≠ 0

variable {γ : ℝ → ℂ} {s : ℝ}

theorem exists_chord (hc : Continuous γ) (hs : 0 < s)
    (hD : s < Metric.diam (range γ)) : ∃ p, rho γ p = s := by
  obtain ⟨p, hp⟩ : ∃ p, s < rho γ p := by
    by_contra! h
    apply hD.not_ge
    refine Metric.diam_le_of_forall_dist_le hs.le ?_
    rintro _ ⟨x, rfl⟩ _ ⟨y, rfl⟩
    rw [dist_eq_norm]
    exact h (y, x)
  have hr : Continuous (rho γ) := ((hc.comp continuous_snd).sub (hc.comp continuous_fst)).norm
  exact intermediate_value_univ (0, 0) p hr ⟨by simpa [rho] using hs.le, hp.le⟩

private theorem regular_sq (hc : ContDiff ℝ 2 γ) (hs : 0 < s)
    (hr : RegularLength γ s) (p : ℝ × ℝ) (he : rho γ p = s) :
    fderiv ℝ (fun q => rho γ q ^ 2) p ≠ 0 := by
  have hne : γ p.2 - γ p.1 ≠ 0 := norm_pos_iff.mp (he.symm ▸ hs : 0 < rho γ p)
  have hd : DifferentiableAt ℝ (rho γ) p :=
    have hu : ContDiff ℝ 2 (fun q : ℝ × ℝ => γ q.2 - γ q.1) :=
      (hc.comp contDiff_snd).sub (hc.comp contDiff_fst)
    (hu.contDiffAt.norm ℝ hne).differentiableAt (by norm_num)
  rw [(hd.hasFDerivAt.pow 2).fderiv]
  exact smul_ne_zero (by rw [he]; norm_num; exact hs.ne') (hr p he)

/-- One traversal of a simple loop of ordered chords. Its reversed chords
are disjoint from it, and the endpoint lifts have the same integer increment. -/
theorem regular_motion (hc : ContDiff ℝ 2 γ) (hp : Periodic γ 1) (hi : InjOn γ (Ico 0 1))
    (hs : 0 < s) (hD : s < Metric.diam (range γ)) (hr : RegularLength γ s) :
    ∃ (a b : ℝ → ℝ) (n : ℤ), ContDiff ℝ 1 a ∧ ContDiff ℝ 1 b ∧
      a 1 = a 0 + n ∧ b 1 = b 0 + n ∧ (∀ t, ‖γ (b t) - γ (a t)‖ = s) ∧
      InjOn (fun t => (γ (a t), γ (b t))) (Ico 0 1) ∧
      ∀ t u, (γ (a t), γ (b t)) ≠ (γ (b u), γ (a u)) := by
  obtain ⟨p, hp0⟩ := exists_chord hc.continuous hs hD
  let f (q : ℝ × ℝ) := rho γ q ^ 2
  have hu : ContDiff ℝ 2 (fun q : ℝ × ℝ => γ q.2 - γ q.1) :=
    (hc.comp contDiff_snd).sub (hc.comp contDiff_fst)
  have hf : ContDiff ℝ 2 f := hu.norm_sq ℝ
  have hper (q : ℝ × ℝ) (m n : ℤ) : f (q.1 + m, q.2 + n) = f q := by
    simp [f, rho, shift_period hp]
  have hsym (q : ℝ × ℝ) : f q.swap = f q := by
    simp only [f, rho, Prod.fst_swap, Prod.snd_swap, norm_sub_rev (γ q.1)]
  obtain ⟨hX, hXp, hXs, hne, hconst⟩ := tangent_spec hf hper hsym
  obtain ⟨z, hz0, hz, hz'⟩ := exists_flow _ hX hXp p
  have hlevel (q : ℝ × ℝ) (he : f q = f (z 0)) : rho γ q = s := by
    apply (sq_eq_sq₀ (norm_nonneg _) hs.le).mp
    change f q = _
    rw [he, hz0]
    simp only [f, hp0]
  have hreg (q : ℝ × ℝ) (he : f q = f (z 0)) : fderiv ℝ f q ≠ 0 :=
    regular_sq hc hs hr q (hlevel q he)
  have hn (t : ℝ) := hlevel _ (hconst z hz' t)
  have hnd (t : ℝ) : γ (z t).1 ≠ γ (z t).2 := by
    intro he
    have h := hn t
    simp [rho, he, hs.ne] at h
  have hv : deriv z 0 ≠ 0 := (hz' 0).deriv ▸ hne _ (hreg _ rfl)
  obtain ⟨T, hT, hcT, hmin⟩ := least_return hc.continuous hp hi hz.continuous hv
    (positive_return hp hi hf hper hsym hz' hreg)
  obtain ⟨n, ha, hb⟩ := equal_turns hp hi hz.continuous hnd hcT
  have hzT : ContDiff ℝ 1 (fun t => z (T * t)) := hz.comp (contDiff_const.mul contDiff_id)
  refine ⟨_, _, n, hzT.fst, hzT.snd, by simpa using ha, by simpa using hb,
    fun t => hn (T * t), ?_, fun t u => no_swap hp hi hX hXp hXs hz' hnd _ _⟩
  -- A repetition strictly inside one period would give a shorter return.
  have aux (a b : ℝ) (ha : a ∈ Ico (0 : ℝ) 1) (hb : b ∈ Ico (0 : ℝ) 1)
      (he : ends γ (z (T * a)) = ends γ (z (T * b))) : a ≤ b := by
    by_contra! h
    have e := align hp hi hX hXp hz' hz' he (-(T * b))
    rw [neg_add_cancel] at e
    have hpos := mul_pos hT (sub_pos.mpr h)
    have hl := hmin _ (by linarith) e
    nlinarith [ha.2, hb.1]
  exact fun t ht u hu he => le_antisymm (aux t u ht hu he) (aux u t hu ht he.symm)

end L292
