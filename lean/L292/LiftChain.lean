import Mathlib.Analysis.Normed.Group.AddCircle
import Mathlib.Tactic.Linarith

/-! # A finite chain detecting an obstruction to lifting

Keep the angle as a real coordinate above the metric space. If no chain
returns to its starting point on a different sheet, propagation along
chains gives a continuous real lift on every chain component.
-/

noncomputable section

open Set Relation

namespace L292

/-- A linear bound for the packing numbers at small scales. -/
def LinearPacking (E : Type*) [MetricSpace E] : Prop :=
  ∃ B : ℝ, 0 ≤ B ∧ ∀ δ : ℝ, 0 < δ → δ ≤ 1 → ∀ (n : ℕ) (x : ℕ → E),
    (∀ i j : ℕ, i < j → j < n → δ < dist (x i) (x j)) → n * δ ≤ B

/-- One uniform packing constant, at arbitrarily small positive scales.
The good scales can depend on the level. -/
def FinePacking (E : Type*) [MetricSpace E] : Prop :=
  ∃ B : ℝ, 0 ≤ B ∧ ∀ ε : ℝ, 0 < ε →
    ∃ δ : ℝ, 0 < δ ∧ δ ≤ ε ∧ ∀ (n : ℕ) (x : ℕ → E),
      (∀ i j : ℕ, i < j → j < n → δ < dist (x i) (x j)) → n * δ ≤ B

theorem LinearPacking.fine {E : Type*} [MetricSpace E] (h : LinearPacking E) :
    FinePacking E := by
  obtain ⟨B, hB, h⟩ := h
  refine ⟨B, hB, fun ε hε => ?_⟩
  have hδ := lt_min hε zero_lt_one
  exact ⟨min ε 1, hδ, min_le_left _ _, h _ hδ (min_le_right _ _)⟩

namespace Separator

variable {E : Type*} [MetricSpace E]

/-- The pullback of the real cover along a circle-valued test function. -/
abbrev Cover (F : E → UnitAddCircle) := {p : E × ℝ // (p.2 : UnitAddCircle) = F p.1}

variable {F : E → UnitAddCircle}

def point (p : Cover F) := p.val.1
def angle (p : Cover F) := p.val.2

omit [MetricSpace E] in
lemma coe_angle (p : Cover F) : (angle p : UnitAddCircle) = F (point p) := p.property

lemma cover_dist (p q : Cover F) :
    dist p q = max (dist (point p) (point q)) (dist (angle p) (angle q)) := Prod.dist_eq

lemma sheet_gap {x y : ℝ} (he : (x : UnitAddCircle) = y) (hne : x ≠ y) :
    1 ≤ dist x y := by
  rw [← sub_eq_zero, ← AddCircle.coe_sub, AddCircle.coe_eq_zero_iff] at he
  obtain ⟨n, hn⟩ := he
  rw [zsmul_eq_mul, mul_one] at hn
  have hn0 : n ≠ 0 := by
    intro e
    rw [e, Int.cast_zero] at hn
    exact hne (sub_eq_zero.mp hn.symm)
  rw [Real.dist_eq, ← hn]
  exact_mod_cast Int.one_le_abs hn0

omit [MetricSpace E] in
lemma nearest (p : Cover F) (y : E) :
    ∃ q : Cover F, point q = y ∧ dist (angle p) (angle q) = dist (F (point p)) (F y) := by
  obtain ⟨t, _, ht⟩ := AddCircle.eq_coe_Ico (F (point p) - F y)
  have hn : ((↑(round t) : ℝ) : UnitAddCircle) = 0 :=
    (AddCircle.coe_eq_zero_iff _).mpr ⟨round t, by simp⟩
  refine ⟨⟨(y, angle p - (t - ↑(round t))), ?_⟩, rfl, ?_⟩
  · change ((angle p - (t - ↑(round t)) : ℝ) : UnitAddCircle) = F y
    rw [AddCircle.coe_sub, AddCircle.coe_sub, hn, sub_zero, coe_angle, ht, sub_sub_cancel]
  · change dist (angle p) (angle p - (t - ↑(round t))) = _
    rw [dist_eq_norm (F _), ← ht, UnitAddCircle.norm_eq, Real.dist_eq]
    rw [sub_sub_cancel]

private def cluster {X : Type*} [MetricSpace X] (ε : ℝ) : Setoid X where
  r := ReflTransGen (fun x y : X => dist x y ≤ ε)
  iseqv := by
    let _ : Std.Symm (fun x y : X => dist x y ≤ ε) :=
      ⟨fun x y h => (dist_comm x y) ▸ h⟩
    exact ⟨fun _ => .refl, fun h => ReflTransGen.stdSymm.symm _ _ h, fun h g => h.trans g⟩

private theorem propagate {δ ε : ℝ} (hδ : δ ≤ ε)
    (hF : ∀ x y, dist x y ≤ δ → dist (F x) (F y) ≤ ε)
    (p : Cover F) {y : E} (h : (cluster δ).r (point p) y) :
    ∃ q : Cover F, point q = y ∧ (cluster ε).r p q := by
  change ReflTransGen _ _ _ at h
  induction h with
  | refl => exact ⟨p, rfl, ReflTransGen.refl⟩
  | @tail a b _ hab ih =>
    obtain ⟨q, rfl, hq⟩ := ih
    obtain ⟨u, hu, he⟩ := nearest q b
    refine ⟨u, hu, ReflTransGen.tail hq ?_⟩
    change dist q u ≤ ε
    rw [cover_dist, he, hu]
    exact max_le (hab.trans hδ) (hF _ _ hab)

/-- A walk with different start and end lifts above the same point. -/
def Circuit (F : E → UnitAddCircle) (ε : ℝ) (n : ℕ) (w : ℕ → Cover F) : Prop :=
  (∀ i < n, dist (w i) (w (i+1)) ≤ ε) ∧ point (w 0) = point (w n) ∧
    angle (w 0) ≠ angle (w n)

private lemma steps {ε : ℝ} {p q : Cover F} (h : (cluster ε).r p q) :
    ∃ (n : ℕ) (w : ℕ → Cover F), w 0 = p ∧ w n = q ∧
      ∀ i < n, dist (w i) (w (i+1)) ≤ ε := by
  change ReflTransGen _ _ _ at h
  induction h with
  | refl => exact ⟨0, fun _ => p, rfl, rfl, by simp⟩
  | @tail a b _ hab ih =>
    obtain ⟨n, w, h0, hn, hw⟩ := ih
    refine ⟨n + 1, fun i => if i ≤ n then w i else b, by simpa, by simp, ?_⟩
    intro i hi
    dsimp only
    split_ifs with h1 h2
    · exact hw i (by omega)
    · have : i = n := by omega
      rw [this, hn]
      exact hab
    all_goals omega

/-- Without a continuous lift, chains detect a change of sheet at every scale. -/
theorem exists_circuit (hF : UniformContinuous F)
    (hn : ¬ ∃ f : E → ℝ, Continuous f ∧ ∀ x, (f x : UnitAddCircle) = F x)
    {ε : ℝ} (hε : 0 < ε) : ∃ n w, Circuit F ε n w := by
  by_contra hf
  have unique {p q : Cover F} (h : (cluster ε).r p q) (he : point p = point q) :
      angle p = angle q := by
    obtain ⟨n, w, rfl, rfl, hw⟩ := steps h
    exact Classical.byContradiction fun hne => hf ⟨n, w, hw, he, hne⟩
  obtain ⟨r, hr, h⟩ := Metric.uniformContinuous_iff.mp hF ε hε
  let δ := min ε (r / 2)
  have hδ : 0 < δ := lt_min hε (by linarith)
  have hs (x y : E) (hxy : dist x y ≤ δ) : dist (F x) (F y) ≤ ε :=
    (h (hxy.trans_lt ((min_le_right _ _).trans_lt (by linarith : r / 2 < r)))).le
  let R := (cluster δ : Setoid E)
  let base (x : E) : Cover F :=
    ⟨(x, (AddCircle.equivIco 1 0 (F x)).val), AddCircle.coe_equivIco⟩
  let root (x : E) := base (Quotient.mk R x).out
  have reach (x : E) : ∃ q : Cover F, point q = x ∧ (cluster ε).r (root x) q :=
    propagate (min_le_left _ _) hs (root x) (Quotient.mk_out (s := R) x)
  choose u hu hr' using reach
  apply hn
  refine ⟨fun x => angle (u x), Metric.continuous_iff.mpr ?_, fun x => by rw [coe_angle, hu]⟩
  intro x η hη
  obtain ⟨d, hd, hd'⟩ := Metric.uniformContinuous_iff.mp hF η hη
  refine ⟨min d δ, lt_min hd hδ, fun y hy => ?_⟩
  obtain ⟨hyd, hyδ⟩ := lt_min_iff.mp hy
  have he : root y = root x :=
    congrArg (fun a : Quotient R => base a.out) (Quotient.sound (ReflTransGen.single hyδ.le : R.r y x))
  obtain ⟨q, hq, hdq⟩ := nearest (u y) x
  rw [hu] at hdq
  have hedge : dist (u y) q ≤ ε := by
    rw [cover_dist, hdq, hu, hq]
    exact max_le (hyδ.le.trans (min_le_left _ _)) (hs y x hyδ.le)
  have hpath := hr' y
  rw [he] at hpath
  have hqx : (cluster ε).r q (u x) :=
    (cluster ε).trans ((cluster ε).symm (ReflTransGen.tail hpath hedge)) (hr' x)
  rw [← unique hqx (hq.trans (hu x).symm), hdq]
  exact hd' hyd

end Separator
end L292
