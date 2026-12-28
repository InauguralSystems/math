import Isoperimetric.Topology.Orientation

/-!
# Area of a smooth record loop

Use the Stieltjes density theorem and the Jordan area and winding results of
Kim Morrison's `Isoperimetric` and Dean Cureton's `MovingSofa`. We keep the
given parametrization, which need not have constant or even nonzero speed.
-/

open Set MeasureTheory Isoperimetric

namespace L292

/-- For a C¹ complex path, integrate a linear coordinate against another
coordinate in the original time parameter. -/
private theorem stieltjes_coordinate {z : ℝ → ℂ} (hz : ContDiff ℝ 1 z)
    (L K : ℂ →L[ℝ] ℝ) (F : MovingSofa.RightContinuousIntervalBV 0 1)
    (hF : ∀ t, F.toFun t = L (z t)) :
    MovingSofa.intervalStieltjesIntegral F (fun t => K (z t)) univ =
      ∫ t in (0 : ℝ)..1, K (z t) * L (deriv z t) := by
  have hd : deriv (fun t => L (z t)) = fun t => L (deriv z t) := by
    funext t
    exact (L.hasFDerivAt.comp_hasDerivAt t ((hz.differentiable one_ne_zero) t).hasDerivAt).deriv
  have hρ := hasIntervalStieltjesDensity_of_absolutelyContinuous zero_le_one F
    (fun t => L (z t)) hF (L.contDiff.comp hz).contDiffOn.absolutelyContinuousOnInterval
  rw [hd] at hρ
  have hc : Continuous (fun t : Icc (0 : ℝ) 1 => K (z t)) :=
    K.continuous.comp (hz.continuous.comp continuous_subtypeVal)
  rw [MovingSofa.intervalStieltjesIntegral_eq_integral_mul_of_density F hρ hc univ
    MeasurableSet.univ, Measure.restrict_univ, intervalIntegral.integral_of_le zero_le_one,
    ← integral_Icc_eq_integral_Ioc]
  exact integral_subtype_comap measurableSet_Icc (fun t => K (z t) * L (deriv z t))

/-- The signed area used in the Jordan theorem is half the determinant integral. -/
theorem signed_area {z : ℝ → ℂ} (hz : ContDiff ℝ 1 z)
    (hf : RectifiableJordan (fun t => !₂[(z t).re, (z t).im])) :
    MovingSofa.curveAreaFunctional hf.bvPath =
      (∫ t in (0 : ℝ)..1,
        (z t).re * (deriv z t).im - (z t).im * (deriv z t).re) / 2 := by
  have hd := hz.continuous_deriv le_rfl
  unfold MovingSofa.curveAreaFunctional
  apply congrArg (fun a : ℝ => a / 2)
  have hxy : IntervalIntegrable (fun t => (z t).re * (deriv z t).im) volume 0 1 :=
    (hz.continuous.re.mul hd.im).intervalIntegrable 0 1
  have hyx : IntervalIntegrable (fun t => (z t).im * (deriv z t).re) volume 0 1 :=
    (hz.continuous.im.mul hd.re).intervalIntegrable 0 1
  rw [intervalIntegral.integral_sub hxy hyx]
  exact congrArg₂ (· - ·)
    (stieltjes_coordinate hz Complex.imCLM Complex.reCLM
      (MovingSofa.continuousBVCoordinate hf.bvPath 1) (fun _ => rfl))
    (stieltjes_coordinate hz Complex.reCLM Complex.imCLM
      (MovingSofa.continuousBVCoordinate hf.bvPath 0) (fun _ => rfl))

/-- If the signed area is a constant times the winding about zero, a Jordan
loop avoiding zero encloses zero and has that constant as its unsigned area. -/
theorem encloses_of_signedArea {f : ℝ → Plane} (hf : RectifiableJordan f)
    (h0 : 0 ∉ trace f) {A : ℝ}
    (heq : MovingSofa.curveAreaFunctional hf.bvPath =
      A * MovingSofa.curveWinding zero_le_one hf.bvPath.val 0) :
    0 ∈ enclosed f ∧ area f = A := by
  obtain ⟨o, hor⟩ := hf.exists_orientation
  have hs : MovingSofa.curveAreaFunctional hf.bvPath = if o then area f else -area f := by
    cases o
    · exact hf.signedArea_eq_neg_area_of_clockwise hor
    · exact hf.signedArea_eq_area_of_counterclockwise hor
  have hi : (0 : Plane) ∈ enclosed f := by
    refine ⟨h0, ?_⟩
    by_contra hu
    have hw := MovingSofa.curveWinding_eq_zero_of_unbounded_component zero_le_one
      hf.bvPath.property.1 hf.closed (p := 0) (by rwa [hf.range_bvPath])
      (by rwa [hf.range_bvPath])
    have ha : 0 < area f := ENNReal.toReal_pos
      (hf.isOpen_enclosed.measure_ne_zero volume hf.isConnected_enclosed.nonempty)
      hf.volume_enclosed_ne_top
    rw [hw, mul_zero, hs] at heq
    split at heq <;> linarith
  refine ⟨hi, ?_⟩
  rw [hs, hor.2.2.2.2.2.2 0 hi] at heq
  cases o <;> simpa using heq

end L292
