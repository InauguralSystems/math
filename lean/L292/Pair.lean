import L292.LoopArea
import L292.Nesting
import L292.Collision

/-! # L292. Comparing a closed chord motion with its reversal -/

open Isoperimetric Set

namespace L292

/-- A simple closed motion of ordered chords disjoint from its endpoint swap
forces a rectangle. Otherwise the two record loops would be disjoint Jordan
curves of equal area enclosing the origin. -/
theorem rectangle_of_motion {γ : ℝ → ℂ} (hγ : ContDiff ℝ 1 γ) (hp : Function.Periodic γ 1)
    {s : ℝ} (hs : 0 < s) {a b : ℝ → ℝ} (ha : ContDiff ℝ 1 a) (hb : ContDiff ℝ 1 b)
    {n : ℤ} (ha1 : a 1 = a 0 + n) (hb1 : b 1 = b 0 + n)
    (hn : ∀ t, ‖γ (b t) - γ (a t)‖ = s)
    (hi : InjOn (fun t => (γ (a t), γ (b t))) (Ico 0 1))
    (hd : ∀ t u, (γ (a t), γ (b t)) ≠ (γ (b u), γ (a u))) :
    Rectangle γ s := by
  by_contra h
  obtain ⟨H, hH⟩ := exists_height hγ.continuous hp
  have hp' : Function.Periodic γ (n : ℝ) := by simpa using hp.int_mul n
  have hn' (t : ℝ) : ‖γ (a t) - γ (b t)‖ = s := by rw [norm_sub_rev, hn]
  -- Recover ordered endpoints from a point of either trace.
  have recover {a b c d : ℝ → ℝ} {t u : ℝ} (ht : ‖γ (b t) - γ (a t)‖ = s)
      (hu : ‖γ (d u) - γ (c u)‖ = s)
      (he : plot H (γ ∘ a) (γ ∘ b) t = plot H (γ ∘ c) (γ ∘ d) u) :
      (γ (a t), γ (b t)) = (γ (c u), γ (d u)) :=
    records_injective hs hH h (mem_range_self _) (mem_range_self _) (mem_range_self _)
      (mem_range_self _) ht hu (Complex.ext
        (congrArg (fun x : Plane => x 0) he) (congrArg (fun x : Plane => x 1) he))
  have hpos (x y : ℝ) : 0 < H + inner ℝ ((γ x + γ y) / 2) (γ y - γ x) :=
    hH _ (mem_range_self _) _ (mem_range_self _)
  obtain ⟨hj, h0, he⟩ := loop_area (hγ.comp ha) (hγ.comp hb) hs
    (fun t => hpos (a t) (b t)) hn (chord_action hγ hp ha hb ha1 hb1)
    (by simp only [plot, Function.comp_apply, ha1, hb1, hp' _])
    (fun t ht u hu e => hi ht hu (recover (hn t) (hn u) e))
  obtain ⟨hj', h0', he'⟩ := loop_area (hγ.comp hb) (hγ.comp ha) hs
    (fun t => hpos (b t) (a t)) hn' (chord_action hγ hp hb ha hb1 ha1)
    (by simp only [plot, Function.comp_apply, ha1, hb1, hp' _])
    (fun t ht u hu e => hi ht hu (congrArg Prod.swap (recover (hn' t) (hn' u) e)))
  refine area_ne_of_disjoint hj hj' (disjoint_left.mpr ?_) h0 h0' (he.trans he'.symm)
  rintro _ ⟨t, _, rfl⟩ ⟨u, _, e⟩
  exact hd t u (recover (hn t) (hn' u) e.symm)

end L292
