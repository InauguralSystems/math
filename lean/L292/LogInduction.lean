import L292.LogSeam
import L292.LogStrip

/-! # Generation of circle classes by directions from complementary points

Sweep a vertical line across the compact set. At each stage the corrected
map lifts on the left and all corrections lift on the right. Thus the
next strip only needs to be narrow enough to lift the original function.
-/

open Set Complex

namespace L292

namespace LogSeam

variable {K : Set ℂ} {P : (ℂ → ℂ) → Prop} {f : ℂ → ℂ} {c δ : ℝ}

private def Swept (K : Set ℂ) (P : (ℂ → ℂ) → Prop) (f : ℂ → ℂ) (c : ℝ) : Prop :=
  ∃ g, P g ∧ HasLog (left K c) (fun z => f z / g z) ∧ HasLog (right K c) g

private theorem advance (hk : IsCompact K) (h : Rules K P) (hδ : 0 < δ)
    (hs : HasLog {z ∈ K | c ≤ z.re ∧ z.re ≤ c + δ} f)
    (hl : Swept K P f c) : Swept K P f (c + δ) := by
  classical
  obtain ⟨g, hg, ⟨L, cl, el⟩, hr⟩ := hl
  let T := {z ∈ K | c ≤ z.re ∧ z.re ≤ c + δ}
  have hsub : T ⊆ right K c := fun _ hz => ⟨hz.1, hz.2.1⟩
  obtain ⟨R, cr, er⟩ := hs.div (hr.mono hsub)
  have il : seam K c ⊆ left K c := fun z hz => ⟨hz.1, hz.2.le⟩
  have it : seam K c ⊆ T :=
    fun z hz => ⟨hz.1, hz.2.ge, hz.2.le.trans (le_add_of_nonneg_right hδ.le)⟩
  have hd : ContinuousOn (fun z => R z - L z) (seam K c) :=
    (cr.mono it).sub (cl.mono il)
  have he (z) (hz : z ∈ seam K c) : exp (R z - L z) = 1 :=
    exp_eq_exp_iff_exp_sub_eq_one.mp ((er z (it hz)).trans (el z (il hz)).symm)
  obtain ⟨p, l, r, hp, cpl, cpr, epl, epr, ej⟩ := correct hk h hd he
  have hpr : HasLog (right K c) p := ⟨r, cpr, epr⟩
  refine ⟨_, h.mul _ _ hg hp, ?_, (hr.mul hpr).mono
    (fun z hz => ⟨hz.1, (le_add_of_nonneg_right hδ.le).trans hz.2⟩)⟩
  let F (z : ℂ) := if z.re ≤ c then L z - l z else R z - r z
  have eqL (z) (hz : z ∈ left K c) : F z = L z - l z := ite_eq_left hz.2
  have eqR (z) (hz : z ∈ T) : F z = R z - r z := by
    unfold F
    split
    · rename_i hle
      have e := ej z ⟨hz.1, le_antisymm hle hz.2.1⟩
      linear_combination e
    · rfl
  have split : left K (c + δ) = left K c ∪ T := by
    ext z
    constructor
    · intro hz
      exact (le_total z.re c).imp (fun h => ⟨hz.1,h⟩) (fun h => ⟨hz.1,h,hz.2⟩)
    · rintro (hz | hz)
      · exact ⟨hz.1, hz.2.trans (le_add_of_nonneg_right hδ.le)⟩
      · exact ⟨hz.1, hz.2.2⟩
  rw [split]
  have cL : ContinuousOn F (left K c) := (cl.sub cpl).congr (fun z hz => eqL z hz)
  have cR : ContinuousOn F T := (cr.sub (cpr.mono hsub)).congr (fun z hz => eqR z hz)
  have closedL : IsClosed (left K c) := hk.isClosed.inter
    (isClosed_le continuous_re continuous_const)
  have closedR : IsClosed T := hk.isClosed.inter
    ((isClosed_le continuous_const continuous_re).inter
      (isClosed_le continuous_re continuous_const))
  refine ⟨F, cL.union_of_isClosed cR closedL closedR, ?_⟩
  rintro z (hz | hz)
  · rw [eqL z hz, exp_sub, el z hz, epl z hz]
    simp only [div_eq_mul_inv, mul_inv, mul_assoc]
  · rw [eqR z hz, exp_sub, er z hz, epr z (hsub hz)]
    simp only [div_eq_mul_inv, mul_inv, mul_assoc]

theorem sweep (hk : IsCompact K) (h : Rules K P) (hc : ContinuousOn f K)
    (hn : ∀ z ∈ K, f z ≠ 0) : P f := by
  obtain ⟨δ, hδ, hs⟩ := exists_strip_log hk hc hn
  obtain ⟨R, hR⟩ := hk.isBounded.subset_closedBall 0
  have hbound (z) (hz : z ∈ K) : |z.re| ≤ R :=
    (abs_re_le_norm z).trans (by simpa using Metric.mem_closedBall.mp (hR hz))
  let c := -R - 1
  have stage (n : ℕ) : Swept K P f (c + n * δ) := by
    induction n with
    | zero =>
      rw [Nat.cast_zero, zero_mul, add_zero]
      have hem : left K c = ∅ := by
        apply eq_empty_iff_forall_notMem.mpr
        intro z hz
        have hu := hz.2
        unfold c at hu
        linarith [(abs_le.mp (hbound z hz.1)).1]
      refine ⟨_, h.one, ?_, HasLog.const one_ne_zero⟩
      rw [hem]
      exact ⟨0, continuousOn_const, by simp⟩
    | succ n ih =>
      rw [Nat.cast_succ, add_mul, one_mul, ← add_assoc]
      exact advance hk h hδ (hs _) ih
  obtain ⟨n, hn'⟩ := exists_nat_gt ((R - c)/δ)
  obtain ⟨g, hg, hleft, _⟩ := stage n
  have hlog := hleft.mono (show K ⊆ left K (c + n * δ) from
    fun z hz => ⟨hz, (abs_le.mp (hbound z hz)).2.trans (by
      linarith [(div_lt_iff₀ hδ).mp hn'])⟩)
  apply h.congr _ _ (h.mul _ _ (h.lift _ hlog) hg)
  intro z hz
  have hne : g z ≠ 0 := by
    intro he
    exact hlog.ne_zero hz (by simp [he])
  exact div_mul_cancel₀ _ hne

end LogSeam

/-- A property closed under products, inverses and restriction to K is
determined by logarithms and directions from complementary points. -/
theorem direction_induction {K : Set ℂ} (hk : IsCompact K) (P : (ℂ → ℂ) → Prop)
    (hlog : ∀ f, HasLog K f → P f) (hd : ∀ a ∉ K, P (fun z => z-a))
    (hmul : ∀ f g, P f → P g → P (fun z => f z * g z))
    (hinv : ∀ f, P f → P (fun z => (f z)⁻¹))
    (heq : ∀ f g, P f → EqOn f g K → P g)
    {f : ℂ → ℂ} (hc : ContinuousOn f K) (hn : ∀ z ∈ K, f z ≠ 0) : P f :=
  LogSeam.sweep hk ⟨hlog, hd, hmul, hinv, heq⟩ hc hn

end L292

/-- info: 'L292.direction_induction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.direction_induction
