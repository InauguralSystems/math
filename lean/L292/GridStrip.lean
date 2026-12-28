import L292.GridClass
import Mathlib.Topology.Covering.AddCircle

/-! # A full turn across a narrow strip

Choose two holes away from K on one vertical line, one in U and one
on the diagonal. Across a narrow strip between them the test function
makes one turn as the first parameter increases. The difference of
the two representatives of the second parameter is integer valued
and jumps only at the heights of the two holes.
-/

noncomputable section

open Set Filter Topology Metric
open scoped Real

namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

structure Strip (U K : Set T) where
  a : ℝ
  b : ℝ
  d : ℝ
  ha : a ∈ Ioo 0 1
  hb : b ∈ Ioo 0 1
  hd : 0 < d
  left : 0 < a - d
  right : a + d < 1
  low : ball (point a a) (3*d) ⊆ (closure U ∪ K)ᶜ
  high : ball (point a b) (3*d) ⊆ U \ K

namespace Strip

variable {U K : Set T}

private theorem interior_parameters (hu : IsOpen U) (hne : U.Nonempty) :
    ∃ a ∈ Ioo (0:ℝ) 1, ∃ b ∈ Ioo (0:ℝ) 1, point a b ∈ U := by
  obtain ⟨⟨p,q⟩, hm⟩ := hne
  obtain ⟨x,hx,rfl⟩ := AddCircle.eq_coe_Ico p
  obtain ⟨y,hy,rfl⟩ := AddCircle.eq_coe_Ico q
  obtain ⟨ε,hε,hball⟩ := isOpen_iff.mp hu (point x y) hm
  obtain ⟨t,ht,ht'⟩ := exists_between
    (by exact lt_min hε (lt_min (sub_pos.mpr hx.2)
      (sub_pos.mpr hy.2)) : 0 < min ε (min (1-x) (1-y)))
  obtain ⟨htε, ht₁, ht₂⟩ := (show t < ε ∧ t < 1-x ∧ t < 1-y by
    simpa only [lt_min_iff] using ht')
  refine ⟨x+t, ⟨by linarith [hx.1],by linarith⟩, y+t, ⟨by linarith [hy.1],by linarith⟩,
    hball (mem_ball.mpr ((point_dist _ _ _ _).trans_lt ?_))⟩
  simpa only [Prod.dist_eq, Real.dist_eq, add_sub_cancel_left, abs_of_pos ht, max_self] using htε

theorem exists_strip (hu : IsOpen U) (hne : U.Nonempty) (hk : IsClosed K)
    (hdis : Disjoint U K) (hd : Disjoint (closure U ∪ K) (diagonal 𝕋)) :
    Nonempty (Strip U K) := by
  obtain ⟨a,ha,b,hb,hab⟩ := interior_parameters hu hne
  obtain ⟨r,hr,hlow⟩ := isOpen_iff.mp (isClosed_closure.union hk).isOpen_compl (point a a)
    (fun h => disjoint_left.mp hd h rfl)
  obtain ⟨t,ht,hhigh⟩ := isOpen_iff.mp (hu.sdiff hk) (point a b)
    ⟨hab, disjoint_left.mp hdis hab⟩
  obtain ⟨d,hd,h⟩ := exists_between (show 0 < min (min a (1-a)) (min (r/3) (t/3)) from
    lt_min (lt_min ha.1 (sub_pos.mpr ha.2)) (lt_min (by positivity) (by positivity)))
  obtain ⟨⟨h₁,h₂⟩,h₃,h₄⟩ :=
    (show (d < a ∧ d < 1-a) ∧ d < r/3 ∧ d < t/3 by simpa only [lt_min_iff] using h)
  exact ⟨⟨a,b,d,ha,hb,hd,by linarith,by linarith,
    (ball_subset_ball (by linarith : 3*d ≤ r)).trans hlow,
    (ball_subset_ball (by linarith : 3*d ≤ t)).trans hhigh⟩⟩

variable (c : Strip U K)

def flag (p : 𝕋) : ℝ :=
  (AddCircle.equivIco 1 c.b p).val - (AddCircle.equivIco 1 c.a p).val

theorem flag_coe (p : 𝕋) : (c.flag p : 𝕋) = 0 := by
  simp only [flag, AddCircle.coe_sub, AddCircle.coe_equivIco, sub_self]

theorem flag_cont {p : 𝕋} (ha : p ≠ (c.a : 𝕋)) (hb : p ≠ (c.b : 𝕋)) :
    ContinuousAt c.flag p :=
  (continuous_subtypeVal.continuousAt.comp (AddCircle.continuousAt_equivIco 1 c.b hb)).sub
    (continuous_subtypeVal.continuousAt.comp (AddCircle.continuousAt_equivIco 1 c.a ha))

def step (z y : ℝ) : ℝ := if y < z then 1 else 0

theorem flag_on {y : ℝ} (hy : y ∈ Icc 0 1) :
    c.flag y = step c.b y - step c.a y := by
  have rep (z : ℝ) (hz : z ∈ Ioo 0 1) :
      (AddCircle.equivIco 1 z (y : 𝕋)).val = y + step z y := by
    have hmem : y + step z y ∈ Ico z (z + 1) := by
      unfold step
      split <;> constructor <;> linarith [hz.1,hz.2,hy.1,hy.2]
    have he : ((y + step z y : ℝ) : 𝕋) = y := by
      unfold step
      split <;> simp
    simpa only [he] using AddCircle.equivIco_coe_of_mem hmem
  rw [flag, rep c.b c.hb, rep c.a c.ha]
  ring

def ramp (x : ℝ) := max 0 (min 1 ((x - (c.a - c.d)) / (2*c.d)))

theorem ramp_left {x : ℝ} (hx : x ≤ c.a - c.d) : c.ramp x = 0 := by
  rw [ramp, max_eq_left]
  exact (min_le_right _ _).trans (div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hx)
    (mul_nonneg (by norm_num) c.hd.le))

theorem ramp_right {x : ℝ} (hx : c.a + c.d ≤ x) : c.ramp x = 1 := by
  have h : 1 ≤ (x - (c.a - c.d)) / (2*c.d) := by
    rw [le_div_iff₀ (mul_pos (by norm_num) c.hd)]
    linarith
  rw [ramp, min_eq_left h, max_eq_right zero_le_one]

/-- Extend the ramp to a continuous real function increasing by one each turn. -/
def lift (x : ℝ) : ℝ :=
  AddCircle.liftIco 1 0 (fun t => c.ramp t - t) (x : 𝕋) + x

theorem lift_cont : Continuous c.lift := by
  have h : Continuous (fun t => c.ramp t - t) := by unfold ramp; fun_prop
  have he : c.ramp 0 - 0 = c.ramp (0+1) - (0+1) := by
    rw [zero_add, c.ramp_left c.left.le, c.ramp_right c.right.le]
    ring
  have hc : Continuous (fun x : ℝ => (x : 𝕋)) := AddCircle.continuous_mk' 1
  exact ((AddCircle.liftIco_continuous (f := fun t => c.ramp t - t) he
    h.continuousOn).comp hc).add continuous_id

theorem lift_on {x : ℝ} (hx : x ∈ Icc 0 1) : c.lift x = c.ramp x := by
  have h (z : ℝ) (hz : z ∈ Ico 0 1) : c.lift z = c.ramp z := by
    rw [lift, AddCircle.liftIco_coe_apply (by simpa only [zero_add] using hz), sub_add_cancel]
  rcases hx.2.eq_or_lt with rfl | hlt
  · have : c.lift 1 = c.lift 0 + 1 := by
      simp only [lift, AddCircle.coe_period, AddCircle.coe_zero, add_zero]
    rw [this, h 0 ⟨le_rfl,zero_lt_one⟩, c.ramp_left c.left.le, c.ramp_right c.right.le, zero_add]
  · exact h _ ⟨hx.1,hlt⟩

end Strip
end L292.Grid
