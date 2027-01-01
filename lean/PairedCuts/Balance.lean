import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# Balancing signed angular depths

Paired cuts §4. Split the slots of one fixed assignment by sign. Trim
both groups to the smaller of their total depths. Each trimmed depth
lies between zero and its observed value, so any original terminal
bound is preserved. These witnesses need not still be geometric corners.
-/

set_option autoImplicit false

namespace PairedCuts

/-- All sites with one sign. The two signs can use different index types.
The function g is the primitive, with its physical scale already included. -/
structure SlotFamily (ι : Type) where
  slots : Finset ι
  t : ι → ℝ
  g : ι → ℝ → ℝ
  nonneg : ∀ i ∈ slots, 0 ≤ t i

namespace SlotFamily

variable {ι : Type} (F : SlotFamily ι)

def depth (z : ι → ℝ) : ℝ := ∑ i ∈ F.slots, z i

def area (z : ι → ℝ) : ℝ := ∑ i ∈ F.slots, F.g i (z i)

def Admissible (z : ι → ℝ) : Prop := ∀ i ∈ F.slots, 0 ≤ z i ∧ z i ≤ F.t i

/-- Only the Lipschitz inequality against the observed endpoint is needed. -/
def EndpointBound (L : ℝ) : Prop :=
  ∀ i ∈ F.slots, ∀ z, 0 ≤ z → z ≤ F.t i →
    |F.g i (F.t i) - F.g i z| ≤ L * (F.t i - z)

theorem depth_nonneg : 0 ≤ F.depth F.t := Finset.sum_nonneg F.nonneg

/-- Scale all depths by a common factor. Includes empty families and
families of total depth zero, for which division would be invalid. -/
theorem trim {L d : ℝ} (lip : F.EndpointBound L) (hd : 0 ≤ d)
    (hmax : d ≤ F.depth F.t) :
    ∃ z, F.Admissible z ∧ F.depth z = d ∧
      |F.area F.t - F.area z| ≤ L * (F.depth F.t - d) := by
  have ratio : ∃ a : ℝ, 0 ≤ a ∧ a ≤ 1 ∧ a * F.depth F.t = d := by
    rcases F.depth_nonneg.eq_or_lt with h | h
    · exact ⟨0, le_rfl, zero_le_one, (zero_mul _).trans (le_antisymm hd (hmax.trans_eq h.symm))⟩
    · exact ⟨d / F.depth F.t, div_nonneg hd h.le, (div_le_one h).mpr hmax,
        div_mul_cancel₀ _ h.ne'⟩
  obtain ⟨a, ha, ha', haD⟩ := ratio
  let z := fun i => a * F.t i
  have hz : F.Admissible z := by
    intro i hi
    exact ⟨mul_nonneg ha (F.nonneg i hi),
      mul_le_of_le_one_left (F.nonneg i hi) ha'⟩
  have hsum : F.depth z = d := by
    simpa only [depth, z, Finset.mul_sum] using haD
  refine ⟨z, hz, hsum, ?_⟩
  calc
    |F.area F.t - F.area z|
      = |∑ i ∈ F.slots, (F.g i (F.t i) - F.g i (z i))| := by
        rw [Finset.sum_sub_distrib]; rfl
    _ ≤ ∑ i ∈ F.slots, |F.g i (F.t i) - F.g i (z i)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ F.slots, L * (F.t i - z i) :=
      Finset.sum_le_sum (fun i hi => lip i hi (z i) (hz i hi).1 (hz i hi).2)
    _ = L * (F.depth F.t - d) := by
      rw [← Finset.mul_sum, Finset.sum_sub_distrib, ← hsum]; rfl

end SlotFamily

variable {ι κ : Type} (P : SlotFamily ι) (N : SlotFamily κ)

/-- Exact balance costs at most the common Lipschitz bound times the
absolute turn imbalance. Neither the slot count nor a bound on the sum
of unsigned depths enters this estimate. -/
theorem balance_depths {L : ℝ} (hp : P.EndpointBound L) (hn : N.EndpointBound L) :
    ∃ z w, P.Admissible z ∧ N.Admissible w ∧ P.depth z = N.depth w ∧
      |(P.area P.t - N.area N.t) - (P.area z - N.area w)| ≤
        L * |P.depth P.t - N.depth N.t| := by
  let d := min (P.depth P.t) (N.depth N.t)
  have hd : 0 ≤ d := le_min P.depth_nonneg N.depth_nonneg
  obtain ⟨z, hz, hzp, hza⟩ := P.trim hp hd (min_le_left _ _)
  obtain ⟨w, hw, hwn, hwa⟩ := N.trim hn hd (min_le_right _ _)
  refine ⟨z, w, hz, hw, hzp.trans hwn.symm, ?_⟩
  calc
    |(P.area P.t - N.area N.t) - (P.area z - N.area w)|
      = |(P.area P.t - P.area z) - (N.area N.t - N.area w)| := by
        rw [sub_sub_sub_comm]
    _ ≤ |P.area P.t - P.area z| + |N.area N.t - N.area w| := abs_sub _ _
    _ ≤ L * (P.depth P.t - d) + L * (N.depth N.t - d) := add_le_add hza hwa
    _ = L * |P.depth P.t - N.depth N.t| := by
      dsimp only [d]
      rcases le_total (P.depth P.t) (N.depth N.t) with h | h
      · rw [min_eq_left h, abs_of_nonpos (sub_nonpos.mpr h)]; ring
      · rw [min_eq_right h, abs_of_nonneg (sub_nonneg.mpr h)]; ring

/-- Finite-scale form of the lower bound in §4. Here ε bounds the
unsigned area error, D bounds the absolute turn defect, and the intended
choice of L is (1.01 r m)². The geometric input appears explicitly.
The conclusion exhibits a feasible point, so no maximum theorem is needed. -/
theorem balanced_area_witness {L B ε D : ℝ} (hL : 0 ≤ L)
    (hp : P.EndpointBound L) (hn : N.EndpointBound L)
    (hArea : |2 * B - (P.area P.t - N.area N.t)| ≤ ε)
    (hTurn : |P.depth P.t - N.depth N.t| ≤ D) :
    ∃ z w, P.Admissible z ∧ N.Admissible w ∧ P.depth z = N.depth w ∧
      2 * |B| - ε - L * D ≤ |P.area z - N.area w| := by
  obtain ⟨z, w, hz, hw, heq, ha⟩ := balance_depths P N hp hn
  refine ⟨z, w, hz, hw, heq, ?_⟩
  have triangle (a b : ℝ) : |a| ≤ |a - b| + |b| := by
    simpa only [sub_add_cancel] using abs_add_le (a - b) b
  have h := (triangle (2 * B) (P.area P.t - N.area N.t)).trans
    (add_le_add hArea ((triangle _ (P.area z - N.area w)).trans
      (add_le_add (ha.trans (mul_le_mul_of_nonneg_left hTurn hL)) le_rfl)))
  rw [abs_mul, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 2)] at h
  linarith only [h]

/-- A single finite error budget works for every |B| ≥ η, even when
there is no upper bound on |B|. Taking k = η recovers the threshold in §4
as soon as ε + LC(1 + η) ≤ η and LC ≤ 2. -/
theorem balanced_threshold {L B ε C η k : ℝ} (hL : 0 ≤ L)
    (hp : P.EndpointBound L) (hn : N.EndpointBound L)
    (hArea : |2 * B - (P.area P.t - N.area N.t)| ≤ ε)
    (hTurn : |P.depth P.t - N.depth N.t| ≤ C * (1 + |B|))
    (hη : η ≤ |B|) (hC : L * C ≤ 2)
    (budget : k + ε + L * C * (1 + η) ≤ 2 * η) :
    ∃ z w, P.Admissible z ∧ N.Admissible w ∧ P.depth z = N.depth w ∧
      k ≤ |P.area z - N.area w| := by
  obtain ⟨z, w, hz, hw, heq, ha⟩ := balanced_area_witness P N hL hp hn hArea hTurn
  refine ⟨z, w, hz, hw, heq, le_trans ?_ ha⟩
  have slack := mul_nonneg (sub_nonneg.mpr hC) (sub_nonneg.mpr hη)
  linarith only [budget, slack]

end PairedCuts
