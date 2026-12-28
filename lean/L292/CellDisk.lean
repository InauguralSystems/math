import L292.EdgeDisk
import L292.CellAngle

/-! # Signed area and absolute winding on a square

The angular integral vanishes off the square's image. Integrating it over
a disk centered at zero gives the signed area identity. Integrating its
absolute value over a small disk about one corner gives the scale bound.
-/

open Set MeasureTheory Metric
open scoped NNReal

namespace L292

variable {f : ℝ × ℝ → ℂ} {x y w R : ℝ} {L : ℝ≥0}

private theorem cellAngle_disk (hf : LipschitzWith L f) (x y : ℝ) (hw : 0 < w)
    (q : ℂ) (hR : 0 < R) :
    IntegrableOn (cellAngle f x y w) (ball q R) ∧
      (∫ p in ball q R, |cellAngle f x y w p|) ≤ 12 * Real.pi * R * L * w := by
  have hx : x ≤ x+w := le_add_of_nonneg_right hw.le
  have hy : y ≤ y+w := le_add_of_nonneg_right hw.le
  have ha := ang_integrable (horizontal_lipschitz hf y) hx q hR
  have hb := ang_integrable (vertical_lipschitz hf (x+w)) hy q hR
  have hc := ang_integrable (horizontal_lipschitz hf (y+w)) hx q hR
  have hd := ang_integrable (vertical_lipschitz hf x) hy q hR
  have hi : IntegrableOn (cellAngle f x y w) (ball q R) := ((ha.add hb).sub hc).sub hd
  refine ⟨hi, (integral_mono hi.abs (((ha.abs.add hb.abs).add hc.abs).add hd.abs) ?_).trans ?_⟩
  · intro z
    exact (abs_sub _ _).trans (add_le_add_left ((abs_sub _ _).trans
      (add_le_add_left (abs_add_le _ _) _)) _)
  rw [integral_add' ((ha.abs.add hb.abs).add hc.abs) hd.abs,
    integral_add' (ha.abs.add hb.abs) hc.abs, integral_add' ha.abs hb.abs]
  apply (add_le_add (add_le_add (add_le_add
    (ang_bound (horizontal_lipschitz hf y) hx q hR)
    (ang_bound (vertical_lipschitz hf (x+w)) hy q hR))
    (ang_bound (horizontal_lipschitz hf (y+w)) hx q hR))
    (ang_bound (vertical_lipschitz hf x) hy q hR)).trans
  exact le_of_eq (by ring)

theorem cell_dist {z : ℝ × ℝ} (hz : z ∈ Icc x (x+w) ×ˢ Icc y (y+w)) :
    dist z (x,y) ≤ w := by
  rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq, abs_of_nonneg (sub_nonneg.mpr hz.1.1),
    abs_of_nonneg (sub_nonneg.mpr hz.2.1)]
  exact max_le (by linarith [hz.1.2]) (by linarith [hz.2.2])

private theorem angle_support (hf : LipschitzWith L f) (hw : 0 < w)
    {q : ℂ} (hin : ∀ z ∈ Icc x (x+w) ×ˢ Icc y (y+w), f z ∈ ball q R) :
    (ball q R).indicator (cellAngle f x y w) = cellAngle f x y w := by
  ext p
  by_cases hp : p ∈ ball q R
  · exact indicator_of_mem hp _
  · rw [indicator_of_notMem hp]
    exact (cellAngle_eq_zero (p := p) hf hw.le (fun z hz e => hp (e ▸ hin z hz))).symm

/-- The winding integral over the target plane equals the signed
determinant integral multiplied by π. Angles are in radians. -/
theorem cellAngle_integral (hf : LipschitzWith L f) (x y : ℝ) (hw : 0 < w) :
    Integrable (cellAngle f x y w) ∧
    (∫ p, cellAngle f x y w p) = Real.pi * cellArea f x y w := by
  let R := ‖f (x,y)‖ + L * w + 1
  have hR : 0 < R := by unfold R; positivity
  have hm : ∀ z ∈ Icc x (x+w) ×ˢ Icc y (y+w), ‖f z‖ < R := by
    intro z hz
    have hnorm := norm_sub_norm_le (f z) (f (x,y))
    rw [← dist_eq_norm] at hnorm
    have he := (hf.dist_le_mul z (x,y)).trans (mul_le_mul_of_nonneg_left
      (cell_dist hz) L.coe_nonneg)
    unfold R
    linarith
  have he := angle_support hf hw (q := 0) (R := R)
    (fun z hz => by simpa only [mem_ball, dist_zero_right] using hm z hz)
  have hi := (cellAngle_disk hf x y hw 0 hR).1.integrable_indicator measurableSet_ball
  rw [he] at hi
  refine ⟨hi, ?_⟩
  have hx : x ≤ x+w := le_add_of_nonneg_right hw.le
  have hy : y ≤ y+w := le_add_of_nonneg_right hw.le
  have ha := ang_integrable (horizontal_lipschitz hf y) hx 0 hR
  have hb := ang_integrable (vertical_lipschitz hf (x+w)) hy 0 hR
  have hc := ang_integrable (horizontal_lipschitz hf (y+w)) hx 0 hR
  have hd := ang_integrable (vertical_lipschitz hf x) hy 0 hR
  rw [← he, integral_indicator measurableSet_ball]
  simp only [cellAngle, cellArea, cellSum]
  refine (integral_sub ((ha.add hb).sub hc) hd).trans ?_
  rw [integral_sub' (ha.add hb) hc, integral_add' ha hb,
    ang_integral (horizontal_lipschitz hf y) hx hR
      (fun t ht => hm (t,y) ⟨ht, left_mem_Icc.mpr hy⟩),
    ang_integral (vertical_lipschitz hf (x+w)) hy hR
      (fun t ht => hm (x+w,t) ⟨right_mem_Icc.mpr hx, ht⟩),
    ang_integral (horizontal_lipschitz hf (y+w)) hx hR
      (fun t ht => hm (t,y+w) ⟨ht, right_mem_Icc.mpr hy⟩),
    ang_integral (vertical_lipschitz hf x) hy hR
      (fun t ht => hm (x,t) ⟨left_mem_Icc.mpr hx, ht⟩)]
  ring

/-- Summable absolute control by the area of the source square. -/
theorem cellAngle_bound (hf : LipschitzWith L f) (x y : ℝ) (hw : 0 < w) :
    (∫ p, |cellAngle f x y w p|) ≤ 24 * Real.pi * (L:ℝ)^2 * w^2 := by
  obtain ⟨R, hR, hlt, heq⟩ : ∃ R : ℝ, 0 < R ∧ (L:ℝ)*w < R ∧ R * L = 2 * w * L ^ 2 := by
    by_cases hl : (L:ℝ) = 0
    · exact ⟨1, by norm_num, by simp [hl], by simp [hl]⟩
    · have hp := lt_of_le_of_ne L.coe_nonneg (Ne.symm hl)
      exact ⟨2 * L * w, by positivity, by nlinarith [mul_pos hp hw], by ring⟩
  have he := angle_support hf hw (q := f (x,y)) (R := R)
    (fun z hz => mem_ball.mpr (((hf.dist_le_mul z (x,y)).trans
      (mul_le_mul_of_nonneg_left (cell_dist hz) L.coe_nonneg)).trans_lt hlt))
  have he' : (ball (f (x,y)) R).indicator (fun p => |cellAngle f x y w p|) =
      fun p => |cellAngle f x y w p| := by
    ext p
    simpa [indicator, apply_ite abs] using congrArg abs (congrFun he p)
  rw [← he', integral_indicator measurableSet_ball]
  apply (cellAngle_disk hf x y hw (f (x,y)) hR).2.trans
  rw [mul_assoc (12 * Real.pi) R, heq]
  exact le_of_eq (by ring)

end L292
