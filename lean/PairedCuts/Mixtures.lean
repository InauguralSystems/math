import Mathlib.Analysis.Complex.Basic
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Paired observations, §1. K is the compact space of possible side pairs,
including collapsed records. R is the set of allowed reports. It need not
be compact. No regularity or measurable selection for a family is assumed. -/

set_option autoImplicit false
noncomputable section
open Set Filter Topology
namespace PairedCuts

variable {K R : Set (ℝ × ℝ)} {s a : ℝ}

def Largest (K : Set (ℝ × ℝ)) (s : ℝ) : Prop :=
  (s, s) ∈ K ∧ ∀ t : ℝ, (t, t) ∈ K → t ≤ s

theorem largest_exists (hc : IsCompact K) (hz : (0, 0) ∈ K) :
    ∃ s : ℝ, Largest K s := by
  have hd : IsCompact (K ∩ {p | p.1 = p.2}) :=
    hc.inter_right (isClosed_eq continuous_fst continuous_snd)
  obtain ⟨⟨x, y⟩, ⟨hxy, eq⟩, hmax⟩ :=
    hd.exists_isMaxOn ⟨(0, 0), hz, rfl⟩ continuous_snd.continuousOn
  change x = y at eq
  subst x
  exact ⟨y, hxy, fun t ht => hmax (a := (t, t)) ⟨ht, rfl⟩⟩

/-- A single coefficient bounds all short sides above any threshold
strictly exceeding the largest diagonal entry. -/
theorem gap_penalty (hc : IsCompact K) (ho : ∀ p ∈ K, 0 ≤ p.2 ∧ p.2 ≤ p.1)
    (hs : Largest K s) (ha : s < a) :
    ∃ C : ℝ, 0 < C ∧ ∀ p ∈ K, p.2 ≤ a + C * (p.1 - p.2) := by
  have ha0 : 0 < a := lt_of_le_of_lt (ho (s,s) hs.1).1 ha
  let T := K ∩ {p | a ≤ p.2}
  have ht : IsCompact T := hc.inter_right (isClosed_le continuous_const continuous_snd)
  by_cases hne : T.Nonempty
  · obtain ⟨u, hu, hmin⟩ :=
      ht.exists_isMinOn hne (continuous_fst.sub continuous_snd).continuousOn
    obtain ⟨v, hv, hmax⟩ := ht.exists_isMaxOn hne continuous_snd.continuousOn
    have hd : 0 < u.1 - u.2 := by
      apply sub_pos.mpr
      apply lt_of_le_of_ne (ho u hu.1).2
      intro heq
      have hmem : (u.2, u.2) ∈ K := by simpa only [← heq] using (show (u.1, u.2) ∈ K from hu.1)
      exact (not_lt_of_ge (hs.2 u.2 hmem)) (lt_of_lt_of_le ha hu.2)
    let C := v.2 / (u.1 - u.2)
    have hC : 0 < C := div_pos (lt_of_lt_of_le ha0 hv.2) hd
    refine ⟨C, hC, fun p hp => ?_⟩
    by_cases h : a ≤ p.2
    · have hpT : p ∈ T := ⟨hp, h⟩
      have h1 : p.2 ≤ v.2 := hmax hpT
      have h2 : u.1 - u.2 ≤ p.1 - p.2 := hmin hpT
      have h3 : C * (u.1 - u.2) = v.2 := div_mul_cancel₀ _ hd.ne'
      linarith [mul_le_mul_of_nonneg_left h2 hC.le]
    · exact le_trans (le_of_not_ge h)
        (le_add_of_nonneg_right (mul_nonneg hC.le (sub_nonneg.mpr (ho p hp).2)))
  · refine ⟨1, zero_lt_one, fun p hp => ?_⟩
    have h : ¬ a ≤ p.2 := fun he => hne ⟨p, hp, he⟩
    exact le_trans (le_of_not_ge h)
      (le_add_of_nonneg_right (mul_nonneg zero_le_one (sub_nonneg.mpr (ho p hp).2)))

/-- A finite probability distribution. Repeated reports and zero weights are allowed. -/
structure Mix (R : Set (ℝ × ℝ)) where
  n : ℕ
  p : Fin n → ℝ × ℝ
  w : Fin n → ℝ
  mem : ∀ i, p i ∈ R
  nonneg : ∀ i, 0 ≤ w i
  total : ∑ i, w i = 1

def Mix.gap (m : Mix R) := ∑ i, m.w i * ((m.p i).1 - (m.p i).2)
def Mix.short (m : Mix R) := ∑ i, m.w i * (m.p i).2
def scores (R : Set (ℝ × ℝ)) (ε : ℝ) : Set ℝ :=
  {y | ∃ m : Mix R, m.gap ≤ ε ∧ m.short = y}
def score (R : Set (ℝ × ℝ)) (ε : ℝ) : ℝ := sSup (scores R ε)

theorem diagonal_score (hr : (s, s) ∈ R) {ε : ℝ} (he : 0 ≤ ε) :
    s ∈ scores R ε := by
  let m : Mix R := ⟨1, fun _ => (s,s), fun _ => 1, fun _ => hr,
    fun _ => zero_le_one, by simp⟩
  exact ⟨m, by simpa [m, Mix.gap] using he, by simp [m, Mix.short]⟩

theorem mix_penalty {C : ℝ} (h : ∀ p ∈ R, p.2 ≤ a + C * (p.1 - p.2))
    (m : Mix R) : m.short ≤ a + C * m.gap := by
  unfold Mix.short Mix.gap
  calc
    _ ≤ ∑ i, m.w i * (a + C * ((m.p i).1 - (m.p i).2)) :=
      Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (h _ (m.mem i)) (m.nonneg i))
    _ = ∑ i, (m.w i * a + C * (m.w i * ((m.p i).1 - (m.p i).2))) :=
      Finset.sum_congr rfl fun _ _ => by ring
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.sum_mul, m.total,
                      one_mul, ← Finset.mul_sum]

/-- A uniform bound for all records at each level above the proposed
limit. Also useful when the observation set itself is unbounded. -/
def HasPenalty (R : Set (ℝ × ℝ)) (s : ℝ) : Prop :=
  ∀ a : ℝ, s < a → ∃ C : ℝ, 0 < C ∧ ∀ p ∈ R, p.2 ≤ a + C * (p.1 - p.2)

theorem score_bounds (pen : HasPenalty R s) (hr : (s,s) ∈ R) (ha : s < a) :
    ∃ C : ℝ, 0 < C ∧ ∀ ε : ℝ, 0 ≤ ε → s ≤ score R ε ∧ score R ε ≤ a + C * ε := by
  obtain ⟨C, hC, hb⟩ := pen a ha
  refine ⟨C, hC, fun ε he => ?_⟩
  have upper : ∀ y ∈ scores R ε, y ≤ a + C * ε := by
    rintro _ ⟨m, hm, rfl⟩
    exact (mix_penalty hb m).trans
      (add_le_add_right (mul_le_mul_of_nonneg_left hm hC.le) a)
  have mem := diagonal_score hr he
  exact ⟨le_csSup ⟨a + C * ε, fun _ h => upper _ h⟩ mem, csSup_le ⟨s, mem⟩ upper⟩

theorem score_eventually_lt (pen : HasPenalty R s) (hr : (s,s) ∈ R) (ha : s < a) :
    ∃ η : ℝ, 0 < η ∧ ∀ ε : ℝ, 0 ≤ ε → ε < η → s ≤ score R ε ∧ score R ε < a := by
  obtain ⟨b, hsb, hba⟩ := exists_between ha
  obtain ⟨C, hC, hb⟩ := score_bounds pen hr hsb
  refine ⟨(a - b) / C, div_pos (sub_pos.mpr hba) hC, fun ε he he' =>
    ⟨(hb ε he).1, (hb ε he).2.trans_lt ?_⟩⟩
  linarith [(lt_div_iff₀ hC).mp he']

theorem penalty_limit (pen : HasPenalty R s) (hr : (s,s) ∈ R) :
    Tendsto (score R) (𝓝[>] (0 : ℝ)) (𝓝 s) := by
  have pos : ∀ᶠ ε : ℝ in 𝓝[>] (0 : ℝ), 0 < ε := self_mem_nhdsWithin
  apply tendsto_order.mpr
  constructor
  · intro a ha
    obtain ⟨_, _, hb⟩ := score_bounds pen hr (lt_add_one s)
    exact pos.mono fun ε he => ha.trans_le (hb ε he.le).1
  · intro a ha
    obtain ⟨η, hη, hb⟩ := score_eventually_lt pen hr ha
    have small : ∀ᶠ ε : ℝ in 𝓝[>] (0 : ℝ), ε < η :=
      mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds hη)
    exact (pos.and small).mono fun ε h => (hb ε h.1.le h.2).2

theorem score_limit (hc : IsCompact K) (ho : ∀ p ∈ K, 0 ≤ p.2 ∧ p.2 ≤ p.1)
    (hs : Largest K s) (sub : R ⊆ K) (hr : (s,s) ∈ R) :
    Tendsto (score R) (𝓝[>] (0 : ℝ)) (𝓝 s) := by
  refine penalty_limit (fun a ha => ?_) hr
  obtain ⟨C, hC, hb⟩ := gap_penalty hc ho hs ha
  exact ⟨C, hC, fun p hp => hb p (sub hp)⟩

/-- A finite witness for each tolerance, with a fixed lower bound on the mean
short side, is equivalent to a diagonal entry at least that large. -/
theorem threshold_iff (hc : IsCompact K) (ho : ∀ p ∈ K, 0 ≤ p.2 ∧ p.2 ≤ p.1)
    (hs : Largest K s) (sub : R ⊆ K) (hr : (s,s) ∈ R) :
    a ≤ s ↔ ∀ ε : ℝ, 0 < ε → ∃ m : Mix R, m.gap ≤ ε ∧ a ≤ m.short := by
  constructor
  · intro h ε he
    obtain ⟨m, hm, hshort⟩ := diagonal_score hr he.le
    exact ⟨m, hm, hshort.symm ▸ h⟩
  · intro h
    by_contra! ha
    obtain ⟨b, hsb, hba⟩ := exists_between ha
    obtain ⟨C, hC, hb⟩ := gap_penalty hc ho hs hsb
    obtain ⟨m, hm, hshort⟩ := h ((a - b) / (2 * C)) (div_pos (sub_pos.mpr hba) (by linarith))
    have hi := mix_penalty (fun p hp => hb p (sub hp)) m
    linarith [(le_div_iff₀ (by linarith : 0 < 2 * C)).mp hm]

end PairedCuts
