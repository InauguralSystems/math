import L292.Flow
import L292.Period
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.FDeriv.Equiv

/-!
# Aligning two motions of a chord

A shared ordered chord identifies two motions up to a time shift and integer
translations of the parameter lifts. Exchanging the endpoints reverses time,
so a motion cannot meet its exchanged image without hitting the diagonal.
-/

open Function Set

namespace L292

variable {γ : ℝ → ℂ} {X : ℝ × ℝ → ℝ × ℝ} {z w : ℝ → ℝ × ℝ}

/-- Shift time to a shared chord. Uniqueness then gives equality at all times. -/
theorem align (hp : Periodic γ 1) (hi : InjOn γ (Ico 0 1)) (hX : ContDiff ℝ 1 X)
    (hper : ∀ p : ℝ × ℝ, ∀ m n : ℤ, X (p.1 + m, p.2 + n) = X p)
    (hz : ∀ t, HasDerivAt z (X (z t)) t) (hw : ∀ t, HasDerivAt w (X (w t)) t)
    {a b : ℝ} (he : ends γ (z a) = ends γ (w b)) (t : ℝ) :
    ends γ (z (t + a)) = ends γ (w (t + b)) := by
  obtain ⟨m, n, hmn⟩ := lift_ends hp hi he
  let u (r : ℝ) := z (r + a)
  let v (r : ℝ) := w (r + b) + ((m : ℝ), (n : ℝ))
  have hu (r : ℝ) : HasDerivAt u (X (u r)) r := (hz (r + a)).comp_add_const r a
  have hv (r : ℝ) : HasDerivAt v (X (v r)) r := by
    have hshift : X (v r) = X (w (r + b)) := hper (w (r + b)) m n
    rw [hshift]
    exact ((hw (r + b)).comp_add_const r b).add_const _
  have heq := flow_unique X hX hper hu hv (t₀ := 0) (by simpa [u, v] using hmn)
  change ends γ (u t) = _
  rw [heq]
  simp only [v, ends, Prod.fst_add, Prod.snd_add, shift_period hp]

/-- If an endpoint exchange could occur, the midpoint in time would give
a chord fixed by exchange, contradicting distinctness of its endpoints. -/
theorem no_swap (hp : Periodic γ 1) (hi : InjOn γ (Ico 0 1)) (hX : ContDiff ℝ 1 X)
    (hper : ∀ p : ℝ × ℝ, ∀ m n : ℤ, X (p.1 + m, p.2 + n) = X p)
    (hswap : ∀ p, X p.swap = -(X p).swap) (hz : ∀ t, HasDerivAt z (X (z t)) t)
    (hne : ∀ t, γ (z t).1 ≠ γ (z t).2) (a b : ℝ) :
    ends γ (z a) ≠ (ends γ (z b)).swap := by
  intro he
  let w (t : ℝ) := (z (b - t)).swap
  have hw (t : ℝ) : HasDerivAt w (X (w t)) t := by
    let S := ContinuousLinearEquiv.prodComm ℝ ℝ ℝ
    have hd := S.hasFDerivAt.comp_hasDerivAt t ((hz (b - t)).comp_const_sub b t)
    rw [map_neg] at hd
    rw [show X (w t) = -(X (z (b - t))).swap from hswap _]
    exact hd
  have hzero : ends γ (z a) = ends γ (w 0) := by simpa [w, ends] using he
  have hmid := align hp hi hX hper hz hw hzero ((b - a) / 2)
  simp only [w, add_zero, show b - (b - a) / 2 = (b - a) / 2 + a by ring] at hmid
  exact hne ((b - a) / 2 + a) (congrArg Prod.fst hmid)

end L292
