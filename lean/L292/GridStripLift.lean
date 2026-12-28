import L292.GridStrip

/-! # Boundary increments for the test map

The test map can jump only inside the two holes at the ends of the
strip. Along every horizontal line it has a real angle lift. On a fine
vertical boundary edge it is constant, either outside the strip or
because the edge avoids both holes.
-/

noncomputable section

open Set Filter Topology Metric
open scoped Real

namespace L292.Grid.Strip

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

variable {U K : Set T} (c : Strip U K)

def active : Set 𝕋 :=
  (fun t : ℝ => (t : 𝕋)) '' Icc (c.a - c.d) (c.a + c.d)

theorem active_closed : IsClosed c.active :=
  (isCompact_Icc.image (show Continuous (fun t : ℝ => (t : 𝕋)) from
    AddCircle.continuous_mk' 1)).isClosed

def rep (x : 𝕋) : ℝ := (AddCircle.equivIco 1 0 x).val

theorem active_info {x : 𝕋} (hx : x ∈ c.active) :
    x ≠ ((0:ℝ) : 𝕋) ∧ dist x (c.a : 𝕋) ≤ c.d := by
  obtain ⟨r,hr,rfl⟩ := hx
  have hr' : r ∈ Ico 0 (0+1) := ⟨c.left.le.trans hr.1, by simpa using hr.2.trans_lt c.right⟩
  constructor
  · intro h
    have he := AddCircle.equivIco_coe_of_mem hr'
    change (r : 𝕋) = ((0 : ℝ) : 𝕋) at h
    rw [h, AddCircle.equivIco_coe_of_mem (show (0:ℝ) ∈ Ico 0 (0+1) by simp)] at he
    exact (c.left.trans_le hr.1).ne he
  · refine (show dist (r : 𝕋) c.a ≤ dist r c.a by
      rw [dist_eq_norm, ← AddCircle.coe_sub, dist_eq_norm]
      exact QuotientAddGroup.norm_mk_le_norm).trans ?_
    rw [Real.dist_eq, abs_le]
    constructor <;> linarith [hr.1,hr.2]

def phase (x : ℝ) : ℂ := ↑(2 * π * x) * Complex.I

theorem phase_cont : Continuous phase := by unfold phase; fun_prop

theorem phase_im (x : ℝ) : (phase x).im = 2 * π * x := by simp [phase]

private theorem phase_eq {x y : ℝ} (h : ((x-y : ℝ) : 𝕋) = 0) :
    Complex.exp (phase x) = Complex.exp (phase y) := by
  obtain ⟨m,hm⟩ := (AddCircle.coe_eq_zero_iff 1).mp h
  rw [zsmul_eq_mul, mul_one] at hm
  refine Complex.exp_eq_exp_iff_exists_int.mpr ⟨m, ?_⟩
  rw [show x = y + m by linarith]
  simp only [phase, Complex.ofReal_mul, Complex.ofReal_add,
    Complex.ofReal_ofNat, Complex.ofReal_intCast]
  ring

def test (p : T) : ℂ :=
  Complex.exp (phase (c.flag p.2 * c.ramp (rep p.1)))

theorem test_off {x : 𝕋} (hx : x ∉ c.active) (y : 𝕋) : c.test (x,y) = 1 := by
  have h : rep x ∉ Icc (c.a - c.d) (c.a + c.d) :=
    fun h => hx ⟨rep x,h,AddCircle.coe_equivIco⟩
  have hr : c.ramp (rep x) = 0 ∨ c.ramp (rep x) = 1 := by
    rcases lt_or_ge (rep x) (c.a - c.d) with h₁ | h₁
    · exact Or.inl (c.ramp_left h₁.le)
    · exact Or.inr (c.ramp_right (le_of_not_ge (fun h₂ => h ⟨h₁,h₂⟩)))
  change Complex.exp (phase (c.flag y * c.ramp (rep x))) = 1
  refine (phase_eq (y := 0) ?_).trans (by simp [phase])
  rcases hr with he | he <;> simp [he, c.flag_coe]

theorem test_cont (p : T) (hp : p ∈ K) : ContinuousAt c.test p := by
  by_cases h : p.1 ∈ c.active
  · obtain ⟨hx,hd⟩ := c.active_info h
    have ha : p.2 ≠ (c.a : 𝕋) := by
      intro he
      exact c.low (show p ∈ ball (point c.a c.a) (3*c.d) by
        rw [mem_ball, Prod.dist_eq, point]
        simp only [he, dist_self, max_lt_iff]
        constructor <;> linarith [c.hd]) (Or.inr hp)
    have hb : p.2 ≠ (c.b : 𝕋) := by
      intro he
      exact (c.high (show p ∈ ball (point c.a c.b) (3*c.d) by
        rw [mem_ball, Prod.dist_eq, point]
        simp only [he, dist_self, max_lt_iff]
        constructor <;> linarith [c.hd])).2 hp
    have hr : ContinuousAt rep p.1 :=
      continuous_subtypeVal.continuousAt.comp (AddCircle.continuousAt_equivIco 1 0 hx)
    have hc : Continuous c.ramp := by unfold ramp; fun_prop
    unfold test
    exact (phase_cont.continuousAt.comp (((c.flag_cont ha hb).comp continuousAt_snd).mul
      (hc.continuousAt.comp (hr.comp continuousAt_fst)))).cexp
  · refine (continuousAt_const (y := (1 : ℂ))).congr ?_
    filter_upwards [continuousAt_fst.preimage_mem_nhds
      (c.active_closed.isOpen_compl.mem_nhds h)] with q hq
    exact (c.test_off hq q.2).symm

def horiz (y a b : ℝ) : ℝ := 2 * π * c.flag y * (c.lift b - c.lift a)

theorem horiz_inc (x y d : ℝ) :
    Increment (fun t => c.test (point t y)) x (x+d) (c.horiz y x (x+d)) := by
  refine ⟨fun t => phase (c.flag y * c.lift t),
    (phase_cont.comp (continuous_const.mul c.lift_cont)).continuousOn, ?_, ?_⟩
  · intro t _
    change Complex.exp _ = Complex.exp (phase (c.flag y * c.ramp (rep t)))
    apply phase_eq
    rw [← mul_sub]
    have ht : ((c.lift t - c.ramp (rep t) : ℝ) : 𝕋) = 0 := by
      change ((c.ramp (rep t) - rep t + t - c.ramp (rep t) : ℝ) : 𝕋) = 0
      rw [show c.ramp (rep t) - rep t + t - c.ramp (rep t) = t - rep t by ring,
        AddCircle.coe_sub, rep, AddCircle.coe_equivIco, sub_self]
    obtain ⟨m,hm⟩ := (AddCircle.coe_eq_zero_iff 1).mp (c.flag_coe y)
    rw [zsmul_eq_mul, mul_one] at hm
    rw [← hm, ← zsmul_eq_mul, AddCircle.coe_zsmul, ht, smul_zero]
  · rw [phase_im, phase_im, horiz]
    ring

private theorem coe_dist (s t : ℝ) : dist (s : 𝕋) (t : 𝕋) ≤ |s - t| := by
  rw [dist_eq_norm, ← AddCircle.coe_sub, ← Real.norm_eq_abs]
  exact QuotientAddGroup.norm_mk_le_norm

private theorem vert_misses {x y d : ℝ} (hd : 0 ≤ d) (hsmall : d < c.d)
    (hx : (x : 𝕋) ∈ c.active) (hm : mark U (x - d) y ≠ mark U x y)
    (t : ℝ) (ht : t ∈ Icc y (y+d)) : (t : 𝕋) ≠ c.a ∧ (t : 𝕋) ≠ c.b := by
  have hxy := (c.active_info hx).2
  have hxd : dist ((x-d : ℝ) : 𝕋) (c.a : 𝕋) < 3*c.d := by
    have h := coe_dist (x-d) x
    rw [sub_right_comm, sub_self, zero_sub, abs_neg, abs_of_nonneg hd] at h
    exact lt_of_le_of_lt (dist_triangle _ (x : 𝕋) _) (by linarith)
  have hyd : dist (y : 𝕋) (t : 𝕋) < 3*c.d := by
    refine (coe_dist y t).trans_lt ?_
    rw [abs_lt]
    constructor <;> linarith [ht.1,ht.2]
  have h₁ : point (x-d) y ∈ ball (point c.a t) (3*c.d) :=
    mem_ball.mpr (max_lt hxd hyd)
  have h₂ : point x y ∈ ball (point c.a t) (3*c.d) :=
    mem_ball.mpr (max_lt (hxy.trans_lt (by linarith [c.hd])) hyd)
  constructor
  · intro he
    have he' : point c.a t = point c.a c.a := Prod.ext rfl he
    rw [he'] at h₁ h₂
    have a : point (x-d) y ∉ U := fun h => c.low h₁ (Or.inl (subset_closure h))
    have b : point x y ∉ U := fun h => c.low h₂ (Or.inl (subset_closure h))
    exact hm (by simp [mark, a, b])
  · intro he
    have he' : point c.a t = point c.a c.b := Prod.ext rfl he
    rw [he'] at h₁ h₂
    exact hm (by simp [mark, (c.high h₁).1, (c.high h₂).1])

theorem vert_inc {x y d : ℝ} (hd : 0 ≤ d) (hsmall : d < c.d)
    (hm : mark U (x - d) y ≠ mark U x y) :
    Increment (fun t => c.test (point x t)) y (y+d) 0 := by
  by_cases hx : (x : 𝕋) ∈ c.active
  · have hc : ContinuousOn (fun t : ℝ => c.flag t) (Icc y (y+d)) := by
      intro t ht
      have h := c.vert_misses hd hsmall hx hm t ht
      have he : Continuous (fun t : ℝ => (t : 𝕋)) := AddCircle.continuous_mk' 1
      exact ((c.flag_cont h.1 h.2).comp (f := fun t : ℝ => (t : 𝕋))
        he.continuousAt).continuousWithinAt
    have hle := le_add_of_nonneg_right (a := y) hd
    have hconst : EqOn (fun t : ℝ => c.flag t) (fun _ => c.flag y) (Icc y (y+d)) :=
      (AddCircle.isCoveringMap_coe (1:ℝ)).eqOn_of_comp_eqOn isPreconnected_Icc
        hc continuousOn_const (fun t _ => (c.flag_coe t).trans (c.flag_coe y).symm)
        (left_mem_Icc.mpr hle) rfl
    refine ⟨fun _ => phase (c.flag y * c.ramp (rep x)), continuousOn_const, ?_, sub_self _⟩
    intro t ht
    change _ = Complex.exp (phase (c.flag t * c.ramp (rep x)))
    rw [show c.flag t = c.flag y from hconst ht]
  · exact ⟨fun _ => 0, continuousOn_const,
      fun t _ => Complex.exp_zero.trans (c.test_off hx t).symm, sub_self _⟩

theorem realizes {n : ℕ} (hn : 0 < n) (hd : w n < c.d) :
    Realizes U n c.test c.horiz (fun _ _ _ => 0) :=
  ⟨by intro y x z; simp only [horiz, AddCircle.coe_add, AddCircle.coe_period, add_zero],
    fun _ _ _ => rfl, fun x y _ => c.horiz_inc x y (w n),
    fun _ _ h => c.vert_inc (w_pos hn).le hd h⟩

end L292.Grid.Strip
