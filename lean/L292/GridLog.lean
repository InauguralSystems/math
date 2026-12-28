import L292.GridClass

/-! # The boundary winding only depends on the logarithm class on K -/

noncomputable section
open Set Filter Topology Metric
namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

variable {U K : Set T} {f : T → ℂ} {h v : ℝ → ℝ → ℝ → ℝ}

/-- Any neighborhood of K contains all exposed edges of fine enough grids. -/
theorem exposed {S : Set T} (hk : IsCompact K) (hs : K ⊆ interior S)
    (hu : frontier U ⊆ K) :
    ∀ᶠ n : ℕ in atTop,
    (∀ x y : ℝ, mark U x y ≠ mark U x (y - w n) →
      ∀ t ∈ Icc x (x + w n), point t y ∈ S) ∧
    (∀ x y : ℝ, mark U (x - w n) y ≠ mark U x y →
      ∀ t ∈ Icc y (y + w n), point x t ∈ S) := by
  obtain ⟨δ,hδ,hsub⟩ := hk.exists_cthickening_subset_open isOpen_interior hs
  filter_upwards [eventually_gt_atTop 0, w_zero.eventually_le_const (half_pos hδ)] with n hn hsmall
  have hw := (w_pos hn).le
  have aux (x y a b : ℝ) (hc : near K (w n) x y) (hd : dist (a,b) (x,y) ≤ w n) :
      point a b ∈ S := by
    obtain ⟨p,hp,he⟩ := hc
    apply interior_subset (hsub (mem_cthickening_of_dist_le _ p δ K hp ?_))
    exact (dist_triangle _ (point x y) _).trans
      ((add_le_add ((point_dist _ _ _ _).trans hd) he).trans (by linarith))
  constructor
  · intro x y hm t ht
    refine aux x y t y (near_of_mark hu hm ?_) ?_
    · simp [Prod.dist_eq, hw, abs_of_nonneg hw]
    · simp only [Prod.dist_eq, Real.dist_eq, sub_self, abs_zero, max_le_iff]
      exact ⟨by rw [abs_of_nonneg (sub_nonneg.mpr ht.1)]; linarith [ht.2], hw⟩
  · intro x y hm t ht
    refine aux x y x t (near_of_mark hu (Ne.symm hm) ?_) ?_
    · simp [Prod.dist_eq, hw, abs_of_nonneg hw]
    · simp only [Prod.dist_eq, Real.dist_eq, sub_self, abs_zero, max_le_iff]
      exact ⟨hw, by rw [abs_of_nonneg (sub_nonneg.mpr ht.1)]; linarith [ht.2]⟩

private theorem telescope {n : ℕ} (hn : 0 < n) (hr : Realizes U n f h v)
    (l : T → ℂ)
    (hh : ∀ x y : ℝ, mark U x y ≠ mark U x (y - w n) →
      h y x (x + w n) = (l (point (x+w n) y)).im - (l (point x y)).im)
    (hv : ∀ x y : ℝ, mark U (x - w n) y ≠ mark U x y →
      v x y (y + w n) = (l (point x (y+w n))).im - (l (point x y)).im) :
    flux n U h v = 0 := by
  let H (y a b : ℝ) := (l (point b y)).im - (l (point a y)).im
  let V (x a b : ℝ) := (l (point x b)).im - (l (point x a)).im
  have he : flux n U h v = flux n U H V := by
    rw [flux_eq hn U hr.1 hr.2.1, flux_eq hn U (h := H) (v := V)
      (fun _ _ _ => by simp [H]) (fun _ _ _ => by simp [V])]
    apply congrArg (total n)
    funext x y
    congr 1
    · by_cases e : mark U x y = mark U x (y - w n)
      · rw [e, sub_self, zero_mul, zero_mul]
      · rw [hh x y e]
    · by_cases e : mark U (x - w n) y = mark U x y
      · rw [e, sub_self, zero_mul, zero_mul]
      · rw [hv x y e]
  rw [he]
  have zero (x y : ℝ) : cellSum H V x y (w n) = 0 := by
    unfold cellSum H V
    ring
  simp [flux, fill, total, zero]

/-- Correct a continuous extension L of a log on K by the principal
logarithm of the small relative error on each exposed edge. -/
private theorem endpoint_delta {L : T → ℂ} (hL : Continuous L)
    {a b d : ℝ} (hab : a ≤ b) {p : ℝ → T} (hp : Continuous p)
    (hs : ∀ t ∈ Icc a b, f (p t) / Complex.exp (L (p t)) ∈ Complex.slitPlane)
    (hi : Increment (fun t => f (p t)) a b d) :
    let l (x : T) := L x + Complex.log (f x / Complex.exp (L x))
    d = (l (p b)).im - (l (p a)).im := by
  intro l
  refine hi.unique hab ⟨l ∘ p, ?_, ?_, rfl⟩
  · obtain ⟨r,hr,he,_⟩ := hi
    have hc : ContinuousOn (fun t => f (p t)) (Icc a b) :=
      hr.cexp.congr (fun t ht => (he t ht).symm)
    exact (hL.comp hp).continuousOn.add ((hc.div (hL.comp hp).cexp.continuousOn
      (fun _ _ => Complex.exp_ne_zero _)).clog hs)
  · intro t ht
    simp only [Function.comp_apply, l, Complex.exp_add,
      Complex.exp_log (Complex.slitPlane_ne_zero (hs t ht))]
    exact mul_div_cancel₀ _ (Complex.exp_ne_zero _)

theorem log_flux_zero (hk : IsCompact K) (hu : frontier U ⊆ K)
    (hc : ∀ p ∈ K, ContinuousAt f p) (hl : HasLog K f) :
    ∀ᶠ n : ℕ in atTop, Realizes U n f h v → flux n U h v = 0 := by
  obtain ⟨l,hl,he⟩ := hl
  obtain ⟨L,hL,heq⟩ := extend_complex hk.isClosed hl
  let S := {p | f p / Complex.exp (L p) ∈ Complex.slitPlane}
  have hs : K ⊆ interior S := by
    intro p hp
    apply mem_interior_iff_mem_nhds.mpr
    apply ((hc p hp).div hL.cexp.continuousAt (Complex.exp_ne_zero _)).preimage_mem_nhds
    apply Complex.isOpen_slitPlane.mem_nhds
    rw [Pi.div_apply, heq hp, ← he p hp, div_self (Complex.exp_ne_zero _)]
    exact Complex.one_mem_slitPlane
  filter_upwards [eventually_gt_atTop 0, exposed hk hs hu] with n hn hS hr
  refine telescope hn hr (fun p => L p + Complex.log (f p / Complex.exp (L p))) ?_ ?_
  · intro x y hxy
    exact endpoint_delta hL (le_add_of_nonneg_right (w_pos hn).le)
      (p := fun t => point t y) (point_continuous.comp (continuous_id.prodMk continuous_const))
      (hS.1 x y hxy) (hr.2.2.1 x y hxy)
  · intro x y hxy
    exact endpoint_delta hL (le_add_of_nonneg_right (w_pos hn).le)
      (p := fun t => point x t) (point_continuous.comp (continuous_const.prodMk continuous_id))
      (hS.2 x y hxy) (hr.2.2.2 x y hxy)

end L292.Grid
