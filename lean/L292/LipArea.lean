import L292.Action
import L292.Area
import Mathlib.MeasureTheory.Integral.IntervalIntegral.AbsolutelyContinuousFun

/-!
# Area along a locally Lipschitz record loop

On a compact interval each coordinate is absolutely continuous. Its derivative
agrees almost everywhere with the corresponding coordinate of the velocity.
This suffices for the Stieltjes density formula, even at critical lengths.
-/

open Set MeasureTheory Isoperimetric

namespace L292

theorem ac_of_locallyLipschitz {E : Type*} [PseudoMetricSpace E] {f : ℝ → E}
    (hf : LocallyLipschitz f) (a b : ℝ) : AbsolutelyContinuousOnInterval f a b := by
  obtain ⟨_, h⟩ := hf.locallyLipschitzOn.exists_lipschitzOnWith_of_compact
    (isCompact_uIcc (a := a) (b := b))
  exact h.absolutelyContinuousOnInterval

/-- On the compact image of an absolutely continuous path, a locally Lipschitz
map has a uniform Lipschitz constant. -/
theorem ac_comp_of_locallyLipschitz {E F : Type*} [SeminormedAddCommGroup E] [PseudoMetricSpace F]
    {f : E → F} {z : ℝ → E} {a b : ℝ} (hf : LocallyLipschitz f)
    (hz : AbsolutelyContinuousOnInterval z a b) :
    AbsolutelyContinuousOnInterval (f ∘ z) a b := by
  have hs : IsCompact (z '' uIcc a b) := isCompact_uIcc.image_of_continuousOn hz.continuousOn
  obtain ⟨_, h⟩ := LocallyLipschitzOn.exists_lipschitzOnWith_of_compact hs hf.locallyLipschitzOn
  exact h.comp_absolutelyContinuousOnInterval (mapsTo_image z (uIcc a b)) hz

private theorem intervalIntegrable_coord_deriv {z : ℝ → ℂ} {a b : ℝ}
    (hz : AbsolutelyContinuousOnInterval z a b) (L : ℂ →L[ℝ] ℝ) :
    IntervalIntegrable (fun t => L (deriv z t)) volume a b := by
  apply (L.lipschitzWith.comp_absolutelyContinuousOnInterval hz).intervalIntegrable_deriv.congr_ae
  rw [Filter.EventuallyEq, ae_restrict_iff' measurableSet_uIoc]
  filter_upwards [hz.boundedVariationOn.ae_differentiableAt_of_mem_uIcc] with t ht hmem
  exact (L.hasFDerivAt.comp_hasDerivAt t (ht (uIoc_subset_uIcc hmem)).hasDerivAt).deriv

/-- A continuous vector paired by the determinant with a velocity gives
an integrable function on every interval of absolute continuity. -/
theorem intervalIntegrable_det_deriv {f z : ℝ → ℂ} {a b : ℝ} (hf : Continuous f)
    (hz : AbsolutelyContinuousOnInterval z a b) :
    IntervalIntegrable (fun t => det (f t) (deriv z t)) volume a b :=
  ((intervalIntegrable_coord_deriv hz Complex.imCLM).continuousOn_mul hf.re.continuousOn).sub
    ((intervalIntegrable_coord_deriv hz Complex.reCLM).continuousOn_mul hf.im.continuousOn)

private theorem stieltjes_coordinate_lip {z : ℝ → ℂ} (hz : LocallyLipschitz z)
    (L K : ℂ →L[ℝ] ℝ) (F : MovingSofa.RightContinuousIntervalBV 0 1)
    (hF : ∀ t, F.toFun t = L (z t)) :
    MovingSofa.intervalStieltjesIntegral F (fun t => K (z t)) univ =
      ∫ t in (0 : ℝ)..1, K (z t) * L (deriv z t) := by
  have hac := ac_of_locallyLipschitz hz 0 1
  have hρ := hasIntervalStieltjesDensity_of_absolutelyContinuous zero_le_one F
    (L ∘ z) hF (L.lipschitzWith.comp_absolutelyContinuousOnInterval hac)
  have hc : Continuous (fun t : Icc (0 : ℝ) 1 => K (z t)) :=
    K.continuous.comp (hz.continuous.comp continuous_subtypeVal)
  rw [MovingSofa.intervalStieltjesIntegral_eq_integral_mul_of_density F hρ hc univ
    MeasurableSet.univ, Measure.restrict_univ]
  refine (integral_subtype_comap measurableSet_Icc
    (fun t => K (z t) * deriv (L ∘ z) t)).trans ?_
  rw [integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le zero_le_one]
  apply intervalIntegral.integral_congr_ae
  filter_upwards [hac.boundedVariationOn.ae_differentiableAt_of_mem_uIcc] with t ht hmem
  rw [(L.hasFDerivAt.comp_hasDerivAt t (ht (uIoc_subset_uIcc hmem)).hasDerivAt).deriv]

/-- Signed area of a locally Lipschitz Jordan loop in its original parameter. -/
theorem signed_area_lip {z : ℝ → ℂ} (hz : LocallyLipschitz z)
    (hf : RectifiableJordan (fun t => !₂[(z t).re, (z t).im])) :
    MovingSofa.curveAreaFunctional hf.bvPath =
      (∫ t in (0 : ℝ)..1,
        (z t).re * (deriv z t).im - (z t).im * (deriv z t).re) / 2 := by
  have hac := ac_of_locallyLipschitz hz 0 1
  unfold MovingSofa.curveAreaFunctional
  apply congrArg (fun a : ℝ => a / 2)
  have hxy : IntervalIntegrable (fun t => (z t).re * (deriv z t).im) volume 0 1 :=
    (intervalIntegrable_coord_deriv hac Complex.imCLM).continuousOn_mul hz.continuous.re.continuousOn
  have hyx : IntervalIntegrable (fun t => (z t).im * (deriv z t).re) volume 0 1 :=
    (intervalIntegrable_coord_deriv hac Complex.reCLM).continuousOn_mul hz.continuous.im.continuousOn
  rw [intervalIntegral.integral_sub hxy hyx]
  exact congrArg₂ (· - ·)
    (stieltjes_coordinate_lip hz Complex.imCLM Complex.reCLM
      (MovingSofa.continuousBVCoordinate hf.bvPath 1) (fun _ => rfl))
    (stieltjes_coordinate_lip hz Complex.reCLM Complex.imCLM
      (MovingSofa.continuousBVCoordinate hf.bvPath 0) (fun _ => rfl))

end L292
