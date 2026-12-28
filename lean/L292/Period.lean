import L292.Statement
import Mathlib.Analysis.Calculus.Deriv.Inverse
import Mathlib.Topology.Order.IntermediateValue

/-!
# Return times and endpoint lifts

The ordered endpoints determine each parameter up to an integer. Along a
motion avoiding the diagonal the two parameters have equal increments on return.
-/

open Set Function Filter
open scoped Topology

namespace L292

noncomputable def ends (γ : ℝ → ℂ) (p : ℝ × ℝ) := (γ p.1, γ p.2)

variable {γ : ℝ → ℂ}

lemma shift_period (hp : Periodic γ 1) (x : ℝ) (m : ℤ) : γ (x + m) = γ x := by
  simpa only [zsmul_eq_mul, mul_one] using hp.zsmul m x

private lemma lift_point (hp : Periodic γ 1) (hi : InjOn γ (Ico 0 1)) {x y : ℝ}
    (h : γ x = γ y) : ∃ m : ℤ, x = y + m := by
  have hf (a : ℝ) : γ (Int.fract a) = γ a := by
    simpa only [Int.fract_add_floor] using (shift_period hp (Int.fract a) ⌊a⌋).symm
  have he : Int.fract x = Int.fract y :=
    hi ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩ ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
      ((hf x).trans (h.trans (hf y).symm))
  refine ⟨⌊x⌋ - ⌊y⌋, ?_⟩
  rw [Int.cast_sub]
  linarith [Int.fract_add_floor x, Int.fract_add_floor y]

lemma lift_ends (hp : Periodic γ 1) (hi : InjOn γ (Ico 0 1))
    {p q : ℝ × ℝ} (h : ends γ p = ends γ q) :
    ∃ m n : ℤ, p = q + ((m : ℝ), (n : ℝ)) := by
  obtain ⟨m, hm⟩ := lift_point hp hi (x := p.1) (y := q.1) (congrArg Prod.fst h)
  obtain ⟨n, hn⟩ := lift_point hp hi (x := p.2) (y := q.2) (congrArg Prod.snd h)
  exact ⟨m, n, Prod.ext hm hn⟩

variable {z : ℝ → ℝ × ℝ}

/-- A nonstationary lifted motion has an isolated initial time in its
set of returns. The positive return times therefore have a minimum. -/
theorem least_return (hc : Continuous γ) (hp : Periodic γ 1) (hi : InjOn γ (Ico 0 1))
    (hz : Continuous z) (hv : deriv z 0 ≠ 0)
    (hret : ∃ t : ℝ, 0 < t ∧ ends γ (z t) = ends γ (z 0)) :
    ∃ T : ℝ, 0 < T ∧ ends γ (z T) = ends γ (z 0) ∧
      ∀ t, 0 < t → ends γ (z t) = ends γ (z 0) → T ≤ t := by
  have hdiff := (differentiableAt_of_deriv_ne_zero hv).hasDerivAt
  have hisol : ∀ᶠ t in 𝓝[≠] (0 : ℝ), z t ≠ z 0 := hdiff.eventually_ne hv
  have hgap : ∀ᶠ t in 𝓝 (0 : ℝ), 0 < t → ends γ (z t) ≠ ends γ (z 0) := by
    filter_upwards [eventually_nhdsWithin_iff.mp hisol,
      (hz.continuousAt (x := 0)).preimage_mem_nhds (Metric.ball_mem_nhds _ zero_lt_one)]
      with t hne hball
    intro ht he
    obtain ⟨m, n, hmn⟩ := lift_ends hp hi he
    have hdist : ‖z t - z 0‖ < 1 := by
      rw [← dist_eq_norm]
      exact hball
    rw [hmn, add_sub_cancel_left, Prod.norm_def, max_lt_iff] at hdist
    have small (k : ℤ) (hk : ‖(k : ℝ)‖ < 1) : k = 0 :=
      Int.abs_lt_one_iff.mp (by rw [Real.norm_eq_abs] at hk; exact_mod_cast hk)
    rw [small m hdist.1, small n hdist.2] at hmn
    exact hne ht.ne' (by simpa [show ((0, 0) : ℝ × ℝ) = 0 from rfl] using hmn)
  obtain ⟨ε, hε, hsmall⟩ := Metric.eventually_nhds_iff_ball.mp hgap
  have hbound (t : ℝ) (ht : 0 < t) (he : ends γ (z t) = ends γ (z 0)) : ε ≤ t := by
    by_contra! h
    exact hsmall t (by simpa [Metric.mem_ball, Real.dist_eq, abs_of_pos ht] using h) ht he
  let S := Ici ε ∩ {t : ℝ | ends γ (z t) = ends γ (z 0)}
  have hclosed : IsClosed S := isClosed_Ici.inter (isClosed_eq
    ((hc.comp hz.fst).prodMk (hc.comp hz.snd)) continuous_const)
  have hnon : S.Nonempty := by
    obtain ⟨t, ht, he⟩ := hret
    exact ⟨t, hbound t ht he, he⟩
  have hbelow : BddBelow S := ⟨ε, fun _ h => h.1⟩
  have hmin := hclosed.csInf_mem hnon hbelow
  exact ⟨sInf S, hε.trans_le hmin.1, hmin.2,
    fun t ht he => csInf_le hbelow ⟨hbound t ht he, he⟩⟩

/-- If the endpoints never meet then the parameter difference never crosses
an integer. Its floor is constant, forcing the two integer turns to agree. -/
theorem equal_turns (hp : Periodic γ 1) (hi : InjOn γ (Ico 0 1)) (hz : Continuous z)
    (hne : ∀ t, γ (z t).1 ≠ γ (z t).2) {T : ℝ} (he : ends γ (z T) = ends γ (z 0)) :
    ∃ n : ℤ, (z T).1 = (z 0).1 + n ∧ (z T).2 = (z 0).2 + n := by
  let g (t : ℝ) := (z t).1 - (z t).2
  have hg : Continuous g := hz.fst.sub hz.snd
  have hle (a b : ℝ) : ⌊g a⌋ ≤ ⌊g b⌋ := by
    rw [Int.floor_le_iff]
    by_contra! h
    obtain ⟨u, hu⟩ := intermediate_value_univ b a hg
      (show (⌊g b⌋ : ℝ) + 1 ∈ Icc (g b) (g a) from ⟨(Int.lt_floor_add_one _).le, h⟩)
    have hdiff : (z u).1 = (z u).2 + (↑(⌊g b⌋ + 1 : ℤ) : ℝ) := by
      unfold g at *
      rw [Int.cast_add, Int.cast_one]
      linarith
    exact hne u (by rw [hdiff, shift_period hp])
  obtain ⟨m, n, hmn⟩ := lift_ends hp hi he
  have hgT : g T = g 0 + (↑(m - n) : ℝ) := by
    simp only [g, hmn, Prod.fst_add, Prod.snd_add, Int.cast_sub]
    ring
  have hf := le_antisymm (hle T 0) (hle 0 T)
  rw [hgT, Int.floor_add_intCast] at hf
  have hm : m = n := by omega
  subst m
  exact ⟨n, congrArg Prod.fst hmn, congrArg Prod.snd hmn⟩

end L292
