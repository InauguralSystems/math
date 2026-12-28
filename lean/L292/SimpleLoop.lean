import L292.LiftChain

/-!
# Cutting and reflecting arcs of a detecting loop

A shortest detecting loop cannot revisit a point before closing. Reflecting
an arc whose ends are exchanged by an isometry preserves both the speed
bound and the change of sheet.
-/

noncomputable section
namespace L292.Separator
open Set

variable {E : Type*} [MetricSpace E] {F : E → UnitAddCircle}
variable {w : ℝ → Cover F} {D : ℝ}

private def splice {X : Type*} (a : ℝ) (u v : ℝ → X) (t : ℝ) : X :=
  if t ≤ a then u t else v t

private theorem splice_right {X : Type*} {a t : ℝ} {u v : ℝ → X}
    (he : u a = v a) (ht : a ≤ t) : splice a u v t = v t := by
  rcases ht.eq_or_lt with rfl | h
  · simpa [splice] using he
  · simp [splice, h.not_ge]

/-- A common Lipschitz bound survives a splice at a shared endpoint. -/
private theorem splice_bound {X : Type*} [MetricSpace X] {a : ℝ} {u v : ℝ → X}
    (he : u a = v a) (hu : ∀ x y, dist (u x) (u y) ≤ D * dist x y)
    (hv : ∀ x y, dist (v x) (v y) ≤ D * dist x y) :
    ∀ x y, dist (splice a u v x) (splice a u v y) ≤ D * dist x y := by
  have cross (x y : ℝ) (hx : x ≤ a) (hy : a ≤ y) : dist (u x) (v y) ≤ D * dist x y := by
    have hd : dist x y = dist x a + dist a y := by
      rw [Real.dist_eq, Real.dist_eq, Real.dist_eq, abs_of_nonpos (sub_nonpos.mpr (hx.trans hy)),
        abs_of_nonpos (sub_nonpos.mpr hx), abs_of_nonpos (sub_nonpos.mpr hy)]
      linarith
    rw [hd, mul_add]
    refine (dist_triangle _ (u a) _).trans (add_le_add (hu x a) ?_)
    rw [he]
    exact hv a y
  intro x y
  unfold splice
  split_ifs with hx hy hy
  · exact hu x y
  · exact cross x y hx (le_of_not_ge hy)
  · rw [dist_comm, dist_comm x]
    exact cross y x hy (le_of_not_ge hx)
  · exact hv x y

/-- If the two lifts at a repeated point differ, keep the intervening arc.
Otherwise delete that arc. Either choice shortens the detecting loop. -/
theorem simple_minimal_loop (hD : 0 < D) (he : point (w 0) = point (w 1))
    (ha : angle (w 0) ≠ angle (w 1))
    (hb : ∀ x y : ℝ, dist (w x) (w y) ≤ D * dist x y)
    (hm : ∀ (C : ℝ) (v : ℝ → Cover F), point (v 0) = point (v 1) →
      angle (v 0) ≠ angle (v 1) → (∀ x y, dist (v x) (v y) ≤ C * dist x y) → D ≤ C) :
    InjOn (fun t => point (w t)) (Ico 0 1) := by
  have short (u : ℝ → Cover F) (L : ℝ) (hL : 0 < L) (hL' : L < 1)
      (hc : point (u 0) = point (u L)) (hn : angle (u 0) ≠ angle (u L))
      (hu : ∀ x y, dist (u x) (u y) ≤ D * dist x y) : False := by
    apply (mul_lt_of_lt_one_right hD hL').not_ge
    refine hm _ (fun t => u (L * t)) (by simpa using hc) (by simpa using hn) ?_
    intro x y
    refine (hu _ _).trans ?_
    rw [Real.dist_eq, Real.dist_eq, ← mul_sub, abs_mul, abs_of_pos hL, mul_assoc]
  have no_repeat (a b : ℝ) (h0 : 0 ≤ a) (hab : a < b) (h1 : b < 1)
      (hp : point (w a) = point (w b)) : False := by
    by_cases h : angle (w a) = angle (w b)
    · have hw : w a = w b := Subtype.ext (Prod.ext hp h)
      let u (t : ℝ) := w (t + (b - a))
      have hj : w a = u a := by simpa [u] using hw
      let L := 1 - (b - a)
      have ht : a < L := by dsimp [L]; linarith
      have hu : splice a w u 0 = w 0 := by simp [splice, h0]
      have hv : splice a w u L = w 1 := by rw [splice_right hj ht.le]; simp [u, L]
      refine short (splice a w u) L (h0.trans_lt ht) (by dsimp [L]; linarith)
        (by rw [hu, hv, he]) (by rwa [hu, hv]) (splice_bound hj hb ?_)
      intro x y
      exact (hb _ _).trans_eq (by rw [dist_add_right])
    · refine short (fun t => w (a + t)) (b - a) (sub_pos.mpr hab) (by linarith)
        (by simpa using hp) (by simpa using h) ?_
      intro x y
      exact (hb _ _).trans_eq (by rw [dist_add_left])
  intro a ha b hb hab
  rcases lt_trichotomy a b with h | h | h
  · exact (no_repeat a b ha.1 h hb.2 hab).elim
  · exact h
  · exact (no_repeat b a hb.1 h ha.2 hab.symm).elim

/-- Reverse the arc between exchanged points and apply the exchanging
isometry. The reflected angle `θ(a) + θ(b) - θ(a+b-t)` agrees with the
original lift at both ends. -/
theorem reflect_subarc (he : point (w 0) = point (w 1)) (ha : angle (w 0) ≠ angle (w 1))
    (hb : ∀ x y : ℝ, dist (w x) (w y) ≤ D * dist x y)
    {S : E → E} (hS : Isometry S) (hSS : S ∘ S = id) (hF : ∀ x, F (S x) = -F x)
    {a b : ℝ} (h0 : 0 ≤ a) (hab : a < b) (h1 : b ≤ 1)
    (hp : point (w a) = S (point (w b))) :
    ∃ v : ℝ → Cover F, point (v 0) = point (v 1) ∧ angle (v 0) ≠ angle (v 1) ∧
      (∀ x y, dist (v x) (v y) ≤ D * dist x y) ∧
      (∀ t, t ≤ a ∨ b ≤ t → point (v t) = point (w t)) ∧
      (∀ t ∈ Icc a b, point (v t) = S (point (w (a + b - t)))) := by
  let u (t : ℝ) : Cover F :=
    ⟨(S (point (w (a + b - t))), angle (w a) + angle (w b) - angle (w (a + b - t))), by
      change ((angle (w a) + angle (w b) - angle (w (a + b - t)) : ℝ) : UnitAddCircle) =
        F (S (point (w (a + b - t))))
      rw [AddCircle.coe_sub, AddCircle.coe_add, coe_angle, coe_angle, coe_angle, hp,
        hF, neg_add_cancel, zero_sub, hF]⟩
  have hu (t : ℝ) : point (u t) = S (point (w (a + b - t))) := rfl
  have hθ (t : ℝ) : angle (u t) = angle (w a) + angle (w b) - angle (w (a + b - t)) := rfl
  have hua : u a = w a := by
    refine Subtype.ext (Prod.ext (show point (u a) = point (w a) from ?_)
      (show angle (u a) = angle (w a) from ?_))
    · rw [hu, add_sub_cancel_left, hp]
    · rw [hθ, add_sub_cancel_left, add_sub_cancel_right]
  have hub : u b = w b := by
    refine Subtype.ext (Prod.ext (show point (u b) = point (w b) from ?_)
      (show angle (u b) = angle (w b) from ?_))
    · rw [hu, add_sub_cancel_right, hp]
      exact congrFun hSS _
    · rw [hθ, add_sub_cancel_right, add_sub_cancel_left]
  have hbound (x y : ℝ) : dist (u x) (u y) ≤ D * dist x y := by
    rw [cover_dist, hu, hu, hθ, hθ, hS.dist_eq, dist_sub_left, ← cover_dist]
    exact (hb _ _).trans_eq (by rw [dist_sub_left])
  let v := splice a w (splice b u w)
  have hj : w a = splice b u w a := by simp [splice, hab.le, hua]
  have hout (t : ℝ) (ht : t ≤ a ∨ b ≤ t) : v t = w t := by
    rcases ht with ht | ht
    · simp [v, splice, ht]
    · exact (splice_right hj (hab.le.trans ht)).trans (splice_right hub ht)
  refine ⟨v, ?_, ?_, splice_bound hj hb (splice_bound hub hbound hb),
    fun t ht => congrArg point (hout t ht), ?_⟩
  · rwa [hout _ (.inl h0), hout _ (.inr h1)]
  · rwa [hout _ (.inl h0), hout _ (.inr h1)]
  intro t ht
  have ht' : v t = u t := (splice_right hj ht.1).trans (by simp [splice, ht.2])
  rw [ht', hu]

end L292.Separator

/-- info: 'L292.Separator.simple_minimal_loop' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.Separator.simple_minimal_loop

/-- info: 'L292.Separator.reflect_subarc' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.Separator.reflect_subarc
