import L292.GridLog
import L292.CellAngle

/-! # Winding about a point outside the image of K -/

noncomputable section
open Set Filter Topology Metric
open scoped NNReal
namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

def plane (F : T → ℂ) (p : ℝ × ℝ) := F (point p.1 p.2)

def angleH (F : T → ℂ) (z : ℂ) (y a b : ℝ) := ang (horizontal (plane F) y) a b z
def angleV (F : T → ℂ) (z : ℂ) (x a b : ℝ) := ang (vertical (plane F) x) a b z

variable {U K : Set T} {F : T → ℂ} {L : ℝ≥0} {z y : ℂ}

theorem flux_turn (n : ℕ) (U : Set T) (F : T → ℂ) (z : ℂ) :
    flux n U (angleH F z) (angleV F z) = turn n U (plane F) z := rfl

private theorem ang_increment {f : ℝ → ℂ} {a b : ℝ} (hl : LipschitzWith L f)
    (hab : a ≤ b) (hn : ∀ t ∈ Icc a b, f t ≠ z) :
    Increment (fun t => f t - z) a b (ang f a b z) := by
  obtain ⟨g,hg,he⟩ := hasLog_of_convex (convex_Icc a b) (left_mem_Icc.mpr hab)
    (hl.continuous.sub (continuous_const (y := z))) (fun t ht => sub_ne_zero.mpr (hn t ht))
  exact ⟨g,hg,he,(ang_eq_log hl hab hg he).symm⟩

theorem direction (hk : IsCompact K) (hu : frontier U ⊆ K) (hc : Continuous F)
    (hl : LipschitzWith L (plane F)) (hz : z ∉ F '' K) :
    ∀ᶠ n : ℕ in atTop, Realizes U n (fun p => F p - z) (angleH F z) (angleV F z) := by
  have hs : K ⊆ interior {p | F p ≠ z} := by
    rw [(isOpen_ne_fun hc continuous_const).interior_eq]
    exact fun p hp e => hz ⟨p,hp,e⟩
  filter_upwards [eventually_gt_atTop 0, exposed hk hs hu] with n hn he
  refine ⟨?_, ?_, fun x y h => ang_increment (horizontal_lipschitz hl y)
    (le_add_of_nonneg_right (w_pos hn).le) (he.1 x y h),
    fun x y h => ang_increment (vertical_lipschitz hl x)
    (le_add_of_nonneg_right (w_pos hn).le) (he.2 x y h)⟩
  · intro y a b
    have : horizontal (plane F) (y+1) = horizontal (plane F) y := by
      funext t
      simp [horizontal, plane]
    rw [angleH, angleH, this]
  · intro x a b
    have : vertical (plane F) (x+1) = vertical (plane F) x := by
      funext t
      simp [vertical, plane]
    rw [angleV, angleV, this]

theorem direction_eq (hk : IsCompact K) (hu : frontier U ⊆ K) (hc : Continuous F)
    (hl : LipschitzWith L (plane F)) (hz : z ∉ F '' K) (hy : y ∉ F '' K)
    (h : HasLog K (fun p => (F p - z) / (F p - y))) :
    ∀ᶠ n : ℕ in atTop, turn n U (plane F) z = turn n U (plane F) y := by
  have hd : ∀ p ∈ K, ContinuousAt (fun p => (F p - z) / (F p - y)) p :=
    fun p hp => (hc.continuousAt.sub continuousAt_const).div
      (hc.continuousAt.sub continuousAt_const) (sub_ne_zero.mpr (fun e => hy ⟨p,hp,e⟩))
  filter_upwards [direction hk hu hc hl hz, direction hk hu hc hl hy,
    log_flux_zero (h := angleH F z - angleH F y) (v := angleV F z - angleV F y) hk hu hd h] with n h₁ h₂ h₃
  have := h₃ (h₁.div h₂)
  rwa [flux_sub, flux_turn, flux_turn, sub_eq_zero] at this

/-- The polar target 0 has zero winding. Fine selected squares are
contained in the open cylinder, where the record never vanishes. -/
theorem turn_zero (hl : LipschitzWith L (plane F))
    (hf : ∀ p ∈ (diagonal 𝕋)ᶜ, F p ≠ 0) (hd : Disjoint (closure U) (diagonal 𝕋)) :
    ∀ᶠ n : ℕ in atTop, turn n U (plane F) 0 = 0 := by
  obtain ⟨δ,hδ,hsub⟩ := isClosed_closure.isCompact.exists_cthickening_subset_open
    isClosed_diagonal.isOpen_compl (show closure U ⊆ (diagonal 𝕋)ᶜ from disjoint_left.mp hd)
  filter_upwards [eventually_gt_atTop 0, w_zero.eventually_le_const hδ] with n hn hw
  have zero (x y : ℝ) : mark U x y * cellAngle (plane F) x y (w n) 0 = 0 := by
    by_cases hp : point x y ∈ U
    · apply mul_eq_zero_of_right
      apply cellAngle_eq_zero hl (w_pos hn).le
      rintro ⟨a,b⟩ ⟨ha,hb⟩
      apply hf
      apply hsub
      apply mem_cthickening_of_dist_le _ (point x y) _ _ (subset_closure hp)
      apply (point_dist _ _ _ _).trans
      rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq, abs_of_nonneg (sub_nonneg.mpr ha.1),
        abs_of_nonneg (sub_nonneg.mpr hb.1)]
      exact max_le (by linarith [ha.2]) (by linarith [hb.2])
    · simp [mark, hp]
  simp only [turn, fill, total, zero, Finset.sum_const_zero]

end L292.Grid
