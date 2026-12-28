import L292.LogClass
import Mathlib.Tactic.LinearCombination

/-! # Correcting a jump in a logarithm

Across a vertical cut the two branches differ by integral multiples of
a full turn. This difference is constant at a uniform small scale. In
each gap where it changes, insert a pole with the required exponent.
-/

open Set Complex
open scoped Real

namespace L292.LogSeam

variable {K : Set ℂ} {c : ℝ} {P : (ℂ → ℂ) → Prop}

/-- Rules for induction on circle classes. -/
structure Rules (K : Set ℂ) (P : (ℂ → ℂ) → Prop) : Prop where
  lift : ∀ f, HasLog K f → P f
  pole : ∀ a ∉ K, P (fun z => z - a)
  mul : ∀ f g, P f → P g → P (fun z => f z * g z)
  inv : ∀ f, P f → P (fun z => (f z)⁻¹)
  congr : ∀ f g, P f → EqOn f g K → P g

theorem Rules.one (h : Rules K P) : P (fun _ => 1) :=
  h.lift _ (HasLog.const one_ne_zero)

theorem Rules.zpow (h : Rules K P) {f : ℂ → ℂ} (hf : P f) (n : ℤ) :
    P (fun z => f z ^ n) := by
  have hpow (m : ℕ) : P (fun z => f z ^ m) := by
    induction m with
    | zero => simpa only [pow_zero] using h.one
    | succ m ih => simpa only [pow_succ] using h.mul _ _ ih hf
  cases n with
  | ofNat m => simpa only [Int.ofNat_eq_natCast, zpow_natCast] using hpow m
  | negSucc m => simpa only [zpow_negSucc] using h.inv _ (hpow (m+1))

def left (K : Set ℂ) (c : ℝ) := {z ∈ K | z.re ≤ c}
def right (K : Set ℂ) (c : ℝ) := {z ∈ K | c ≤ z.re}
def seam (K : Set ℂ) (c : ℝ) := {z ∈ K | z.re = c}

/-- The logarithms of g on the two sides have the prescribed difference. -/
def Jump (K : Set ℂ) (P : (ℂ → ℂ) → Prop) (c : ℝ) (D : ℂ → ℂ) : Prop :=
  ∃ g l r : ℂ → ℂ, P g ∧ ContinuousOn l (left K c) ∧ ContinuousOn r (right K c) ∧
    (∀ z ∈ left K c, exp (l z) = g z) ∧ (∀ z ∈ right K c, exp (r z) = g z) ∧
    ∀ z ∈ seam K c, r z - l z = D z

variable {D E : ℂ → ℂ}

theorem Jump.congr (h : Jump K P c D) (he : EqOn D E (seam K c)) : Jump K P c E := by
  obtain ⟨g, l, r, hg, hl, hr, hL, hR, hd⟩ := h
  exact ⟨g, l, r, hg, hl, hr, hL, hR, fun z hz => (hd z hz).trans (he hz)⟩

theorem Jump.add (h : Jump K P c D) (e : Jump K P c E) (hrules : Rules K P) :
    Jump K P c (fun z => D z + E z) := by
  obtain ⟨g, l, r, hg, hl, hr, hL, hR, hd⟩ := h
  obtain ⟨f, a, b, hf, ha, hb, hA, hB, he⟩ := e
  refine ⟨_, fun z => l z + a z, fun z => r z + b z, hrules.mul _ _ hg hf, hl.add ha,
    hr.add hb, fun z hz => by rw [exp_add, hL z hz, hA z hz],
    fun z hz => by rw [exp_add, hR z hz, hB z hz], ?_⟩
  intro z hz
  dsimp only
  rw [← hd z hz, ← he z hz]
  abel

theorem Jump.zmul (h : Jump K P c D) (hrules : Rules K P) (n : ℤ) :
    Jump K P c (fun z => (n : ℂ) * D z) := by
  obtain ⟨g, l, r, hg, hl, hr, hL, hR, hd⟩ := h
  refine ⟨_, fun z => n * l z, fun z => n * r z, hrules.zpow hg n, continuousOn_const.mul hl,
    continuousOn_const.mul hr, fun z hz => by rw [exp_intCast_mul, hL z hz],
    fun z hz => by rw [exp_intCast_mul, hR z hz], ?_⟩
  intro z hz
  dsimp only
  rw [← hd z hz, mul_sub]

theorem zero_jump (h : Rules K P) : Jump K P c (fun _ => 0) :=
  ⟨_, 0, 0, h.one, continuousOn_const, continuousOn_const,
    fun _ _ => exp_zero, fun _ _ => exp_zero, fun _ _ => sub_self _⟩

private theorem slit_of_re {z : ℂ} (h : 0 ≤ z.re) (hn : z ≠ 0) : z ∈ slitPlane :=
  mem_slitPlane_iff.mpr (h.eq_or_lt.elim
    (fun e => Or.inr (fun h' => hn (Complex.ext e.symm h'))) Or.inl)

/-- Choose logs of z-a on opposite half-planes so that their difference
is a single turn above the pole and zero below it. -/
theorem step_jump (h : Rules K P) (y : ℝ) (hy : ∀ z ∈ seam K c, z.im ≠ y) :
    Jump K P c (fun z => if y < z.im then 2 * π * I else 0) := by
  let a : ℂ := c + y * I
  have are : a.re = c := by simp [a]
  have aim : a.im = y := by simp [a]
  have ha : a ∉ K := fun hk => hy a ⟨hk, are⟩ aim
  have sl (z) (hz : z ∈ left K c) : a - z ∈ slitPlane :=
    slit_of_re (by rw [sub_re, are]; exact sub_nonneg.mpr hz.2)
      (sub_ne_zero.mpr (fun e => ha (e.symm ▸ hz.1)))
  have sr (z) (hz : z ∈ right K c) : z - a ∈ slitPlane :=
    slit_of_re (by rw [sub_re, are]; exact sub_nonneg.mpr hz.2)
      (sub_ne_zero.mpr (fun e => ha (e ▸ hz.1)))
  have lc : ContinuousOn (fun z => log (a-z)) (left K c) :=
    (continuous_const.sub continuous_id').continuousOn.clog sl
  have rc : ContinuousOn (fun z => log (z-a)) (right K c) :=
    (continuous_id'.sub continuous_const).continuousOn.clog sr
  refine ⟨_, fun z => log (a-z) - π * I, fun z => log (z-a), h.pole a ha,
    lc.sub continuousOn_const, rc, ?_, fun z hz => exp_log (slitPlane_ne_zero (sr z hz)), ?_⟩
  · intro z hz
    dsimp only
    rw [exp_sub, exp_log (slitPlane_ne_zero (sl z hz)), exp_pi_mul_I]
    ring
  intro z hz
  dsimp only
  rcases (hy z hz).lt_or_gt with hlt | hgt
  · have e : a - z = ((y - z.im : ℝ) : ℂ) * I := by
      apply Complex.ext <;> simp [are, aim, hz.2]
    rw [ite_eq_right hlt.not_gt, ← neg_sub a z, e, ← mul_neg, log_ofReal_mul
      (sub_pos.mpr hlt) (neg_ne_zero.mpr I_ne_zero), log_ofReal_mul (sub_pos.mpr hlt)
      I_ne_zero, log_I, log_neg_I]
    ring
  · have e : z - a = ((z.im - y : ℝ) : ℂ) * I := by
      apply Complex.ext <;> simp [are, aim, hz.2]
    rw [ite_eq_left hgt, ← neg_sub z a, e, ← mul_neg, log_ofReal_mul
      (sub_pos.mpr hgt) I_ne_zero, log_ofReal_mul (sub_pos.mpr hgt)
      (neg_ne_zero.mpr I_ne_zero), log_I, log_neg_I]
    ring

/-- Remove the lowest nonzero step. The lower bound on its height
increases by at least δ at every iteration. -/
private theorem correct_steps (h : Rules K P) {δ B : ℝ} (hδ : 0 < δ)
    (hub : ∀ z ∈ seam K c, z.im < B) (n : ℕ)
    (hD : ∀ z ∈ seam K c, exp (D z) = 1)
    (he : ∀ x ∈ seam K c, ∀ y ∈ seam K c, |x.im - y.im| < δ → D x = D y)
    (hlow : ∀ z ∈ seam K c, z.im < B - n * δ → D z = 0) :
    Jump K P c D := by
  induction n generalizing D with
  | zero =>
    apply (zero_jump h).congr
    intro z hz
    exact (hlow z hz (by simpa using hub z hz)).symm
  | succ n ih =>
    push_cast at hlow
    by_cases hn : ∀ z ∈ seam K c, D z = 0
    · exact (zero_jump h).congr (fun z hz => (hn z hz).symm)
    push Not at hn
    let T := im '' {z ∈ seam K c | D z ≠ 0}
    have ht : T.Nonempty := by
      obtain ⟨z, hz, he'⟩ := hn
      exact ⟨_, z, ⟨hz, he'⟩, rfl⟩
    have hmin (z) (hz : z ∈ seam K c) (hnz : D z ≠ 0) : B - (n + 1 : ℝ) * δ ≤ z.im :=
      le_of_not_gt fun hlt => hnz (hlow z hz hlt)
    have hb : BddBelow T := by
      refine ⟨B - (n + 1 : ℝ) * δ, ?_⟩
      rintro _ ⟨z, ⟨hz, hnz⟩, rfl⟩
      exact hmin z hz hnz
    obtain ⟨_, ⟨a, ⟨ha, hna⟩, rfl⟩, hnear⟩ := exists_lt_of_csInf_lt ht
      (show sInf T < sInf T + δ/2 by linarith)
    let y := a.im - δ/2
    have zero (z) (hz : z ∈ seam K c) (hlt : z.im ≤ y) : D z = 0 := by
      by_contra hnz
      have hs : sInf T ≤ z.im := csInf_le hb ⟨z, ⟨hz, hnz⟩, rfl⟩
      unfold y at hlt
      linarith
    have below (z) (hz : z ∈ seam K c) (hlt : z.im ≤ y) : z.im ≤ a.im - δ := by
      by_contra! hgt
      have eq := he a ha z hz (by unfold y at hlt; rw [abs_lt]; constructor <;> linarith)
      exact hna (eq.trans (zero z hz hlt))
    have gap (z) (hz : z ∈ seam K c) : z.im ≠ y := by
      intro heq
      have hb' := below z hz heq.le
      unfold y at heq
      linarith
    have above (z) (hz : z ∈ seam K c) (hgt : y < z.im) : a.im ≤ z.im + δ/2 := by
      unfold y at hgt
      linarith
    let E (z : ℂ) := if y < z.im then D a else 0
    obtain ⟨m, hm⟩ := exp_eq_one_iff.mp (hD a ha)
    have ej : Jump K P c E := by
      apply ((step_jump h y gap).zmul h m).congr
      intro z hz
      by_cases hz' : y < z.im <;> simp [E, hz', hm]
    have en (z) : exp (E z) = 1 := by
      unfold E
      split
      · exact hD a ha
      · exact exp_zero
    -- Points on opposite sides of the gap must be at least δ apart.
    -- Otherwise the upper point simultaneously has value zero and D a.
    have same (x) (hx : x ∈ seam K c) (y' : ℂ) (hy' : y' ∈ seam K c)
        (hxy : |x.im - y'.im| < δ) :
        D x - E x = D y' - E y' := by
      have hdxy := he x hx y' hy' hxy
      have eq : (y < x.im) ↔ (y < y'.im) := by
        rw [abs_lt] at hxy
        constructor
        · intro h1
          by_contra! h2
          have hu := below y' hy' h2
          have hl := above x hx h1
          have hd := he x hx a ha (by rw [abs_lt]; constructor <;> linarith)
          exact hna (hd.symm.trans (hdxy.trans (zero y' hy' h2)))
        · intro h2
          by_contra! h1
          have hu := below x hx h1
          have hl := above y' hy' h2
          have hd := he y' hy' a ha (by rw [abs_lt]; constructor <;> linarith)
          exact hna (hd.symm.trans (hdxy.symm.trans (zero x hx h1)))
      simp only [E, eq, hdxy]
    have low (z) (hz : z ∈ seam K c) (hlt : z.im < B - n * δ) : D z - E z = 0 := by
      apply sub_eq_zero.mpr
      unfold E
      split
      · rename_i hgt
        have hi := above z hz hgt
        have hl := hmin a ha hna
        exact he z hz a ha (by rw [abs_lt]; constructor <;> linarith)
      · exact zero z hz (le_of_not_gt ‹_›)
    have r := ih (D := fun z => D z - E z)
      (fun z hz => by rw [exp_sub, hD z hz, en, div_one]) same low
    exact (r.add ej h).congr (fun z _ => sub_add_cancel _ _)

theorem correct (hk : IsCompact K) (h : Rules K P)
    (hc : ContinuousOn D (seam K c)) (he : ∀ z ∈ seam K c, exp (D z) = 1) :
    Jump K P c D := by
  have hs : IsCompact (seam K c) := hk.inter_right (isClosed_eq continuous_re continuous_const)
  obtain ⟨δ, hδ, hclose⟩ := Metric.uniformContinuousOn_iff.mp
    (hs.uniformContinuousOn_of_continuous hc) π Real.pi_pos
  have same (x) (hx : x ∈ seam K c) (y) (hy : y ∈ seam K c)
      (hxy : |x.im - y.im| < δ) : D x = D y := by
    have eq : x - y = ((x.im - y.im : ℝ) : ℂ) * I := by
      apply Complex.ext <;> simp [hx.2, hy.2]
    have hdist : dist x y < δ := by
      simpa only [dist_eq_norm, eq, norm_mul, norm_I, mul_one, norm_real, Real.norm_eq_abs]
    have h := hclose x hx y hy hdist
    rw [dist_eq_norm] at h
    have hi := abs_lt.mp ((abs_im_le_norm _).trans_lt h)
    apply sub_eq_zero.mp
    exact exp_inj_of_neg_pi_lt_of_le_pi hi.1 hi.2.le (by simp [Real.pi_pos])
      (by simp [Real.pi_pos.le]) (by rw [exp_sub, he x hx, he y hy, div_one, exp_zero])
  obtain ⟨R, hR⟩ := hk.isBounded.subset_closedBall 0
  have hbound (z) (hz : z ∈ seam K c) : |z.im| ≤ R :=
    (abs_im_le_norm z).trans (by simpa using Metric.mem_closedBall.mp (hR hz.1))
  obtain ⟨n, hn⟩ := exists_nat_gt ((R+1+R)/δ)
  apply correct_steps h hδ (B := R+1)
    (fun z hz => lt_of_le_of_lt (abs_le.mp (hbound z hz)).2 (lt_add_one _)) n he same
  intro z hz hlt
  linarith [(div_lt_iff₀ hδ).mp hn, (abs_le.mp (hbound z hz)).1]

end L292.LogSeam
