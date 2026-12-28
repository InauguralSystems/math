import L292.ObstructionLift
import Mathlib.Topology.Algebra.MetricSpace.Lipschitz
import Mathlib.Topology.Order.LeftRightNhds
import Mathlib.Analysis.Normed.MulAction

/-! # L292. A circle-valued obstruction on a symmetric level

Cut the parameter torus at the diagonal and use coordinates (d,a) with
endpoints a and a+d. A short vertical segment above the prescribed level
lets us interpolate between zero and a full turn. Subtracting the same
construction with reversed endpoints gives opposite winding on the two
boundary circles.
-/

noncomputable section

namespace L292

open Set Filter
open scoped unitInterval Topology NNReal
local notation "𝕋" => UnitAddCircle

namespace Obstruction

/-- Representative in the half-open interval [0,1). -/
private def rep (x : 𝕋) : ℝ := (AddCircle.equivIco 1 0 x).val

private lemma rep_mem (x : 𝕋) : rep x ∈ Ico 0 1 := by
  simpa only [rep, zero_add] using (AddCircle.equivIco 1 0 x).property

private lemma coe_rep (x : 𝕋) : (rep x : 𝕋) = x := AddCircle.coe_equivIco

private lemma rep_coe {t : ℝ} (ht : t ∈ Ico 0 1) : rep (t : 𝕋) = t :=
  AddCircle.equivIco_coe_of_mem (by rwa [zero_add])

private lemma coe_lip : LipschitzWith 1 ((↑) : ℝ → 𝕋) := by
  apply LipschitzWith.of_dist_le_mul
  intro x y
  rw [dist_eq_norm, ← AddCircle.coe_sub, NNReal.coe_one, one_mul, dist_eq_norm]
  exact QuotientAddGroup.norm_mk_le_norm

/-- The representative is locally an isometry away from the cut. -/
private lemma rep_lip {X : Type*} [MetricSpace X] {f : X → 𝕋} {K : ℝ≥0}
    (hf : LipschitzWith K f) {x : X} (hx : f x ≠ 0) :
    ∃ U ∈ 𝓝 x, LipschitzOnWith K (fun p => rep (f p)) U := by
  have hc : ContinuousAt (fun p => rep (f p)) x :=
    (continuousAt_subtypeVal.comp (AddCircle.continuousAt_equivIco 1 0
      (by rwa [AddCircle.coe_zero] : f x ≠ ((0 : ℝ) : 𝕋)))).comp hf.continuous.continuousAt
  let U := {y | dist (rep (f y)) (rep (f x)) < 1 / 4}
  refine ⟨U, (Metric.continuousAt_iff'.mp hc _ (by norm_num)), ?_⟩
  apply LipschitzOnWith.of_dist_le_mul
  intro p hp q hq
  change dist (rep (f p)) (rep (f x)) < 1 / 4 at hp
  change dist (rep (f q)) (rep (f x)) < 1 / 4 at hq
  have hd : |rep (f p) - rep (f q)| ≤ |(1 : ℝ)| / 2 := by
    rw [← Real.dist_eq, abs_one]
    exact (dist_triangle_right _ _ (rep (f x))).trans
      ((add_lt_add hp hq).le.trans (by norm_num))
  rw [Real.dist_eq, ← (AddCircle.norm_coe_eq_abs_iff 1 one_ne_zero).mpr hd,
    AddCircle.coe_sub, coe_rep, coe_rep, ← dist_eq_norm]
  exact hf.dist_le_mul p q

private def ends (p : I × 𝕋) : 𝕋 × 𝕋 := (p.2, p.2 + (p.1.val : 𝕋))

private lemma ends_continuous : Continuous ends :=
  continuous_snd.prodMk (continuous_snd.add
    (coe_lip.continuous.comp (continuous_subtypeVal.comp continuous_fst)))

private lemma ends_zero (a : 𝕋) : ends (0, a) = (a, a) := by
  change (a, a + ((0 : ℝ) : 𝕋)) = _
  rw [AddCircle.coe_zero, add_zero]

private lemma ends_one (a : 𝕋) : ends (1, a) = (a, a) := by
  change (a, a + ((1 : ℝ) : 𝕋)) = _
  rw [AddCircle.coe_period, add_zero]

private def reverse (p : I × 𝕋) : I × 𝕋 := (σ p.1, (ends p).2)

private lemma reverse_continuous : Continuous reverse :=
  (unitInterval.continuous_symm.comp continuous_fst).prodMk ends_continuous.snd

private lemma ends_reverse (p : I × 𝕋) : ends (reverse p) = (ends p).swap := by
  refine Prod.ext rfl ?_
  change p.2 + (p.1.val : 𝕋) + (((σ p.1).val : ℝ) : 𝕋) = p.2
  rw [unitInterval.coe_symm_eq, AddCircle.coe_sub, AddCircle.coe_period, zero_sub,
    add_neg_cancel_right]

private def coord (p : 𝕋 × 𝕋) : I × 𝕋 :=
  (⟨rep (p.2 - p.1), (rep_mem _).1, (rep_mem _).2.le⟩, p.1)

private lemma ends_coord (p : 𝕋 × 𝕋) : ends (coord p) = p := by
  simp [coord, ends, coe_rep]

private lemma coord_ends {p : I × 𝕋} (h : (ends p).2 ≠ (ends p).1) :
    coord (ends p) = p := by
  have ht : p.1.val < 1 := by
    apply lt_of_le_of_ne p.1.property.2
    intro he
    exact h (by simp [ends, he, AddCircle.coe_period])
  refine Prod.ext (Subtype.ext ?_) rfl
  change rep (p.2 + (p.1.val : 𝕋) - p.2) = p.1.val
  rw [add_sub_cancel_left, rep_coe ⟨p.1.property.1, ht⟩]

/-- On compact sets of distinct pairs the cylinder coordinates are Lipschitz. -/
private lemma coord_lip {X : Set (𝕋 × 𝕋)} (hc : IsCompact X)
    (h : ∀ p ∈ X, p.2 ≠ p.1) : ∃ K, LipschitzOnWith K coord X := by
  apply LocallyLipschitzOn.exists_lipschitzOnWith_of_compact hc
  intro p hp
  obtain ⟨U, hU, hu⟩ := rep_lip (LipschitzWith.prod_snd.sub LipschitzWith.prod_fst)
    (sub_ne_zero.mpr (h p hp))
  have hd : LipschitzOnWith (1 + 1) (fun q => (coord q).1) U := by
    apply LipschitzOnWith.of_dist_le_mul
    intro a ha b hb
    exact hu.dist_le_mul a ha b hb
  exact ⟨_, U, mem_nhdsWithin_of_mem_nhds hU, hd.prodMk LipschitzWith.prod_fst.lipschitzOnWith⟩

private lemma exists_segment {r : 𝕋 × 𝕋 → ℝ} (hr : Continuous r) {s : ℝ}
    (hbig : ∃ p, s < r p) :
    ∃ (z : 𝕋) (l u : ℝ), 0 ≤ l ∧ l < u ∧ u ≤ 1 ∧
      ∀ d : I, d.val ∈ Icc l u → s < r (ends (d, z)) := by
  obtain ⟨p, hp⟩ := hbig
  let l := rep (p.2 - p.1)
  have hl : l ∈ Ico 0 1 := rep_mem _
  let f (t : ℝ) := r (p.1, p.1 + (t : 𝕋))
  have hf : Continuous f :=
    hr.comp (continuous_const.prodMk (continuous_const.add coe_lip.continuous))
  have hfl : s < f l := by
    change s < r (ends (coord p))
    rwa [ends_coord]
  have hnh : {t | s < f t} ∩ Iio 1 ∈ 𝓝 l :=
    inter_mem ((isOpen_lt continuous_const hf).mem_nhds hfl) (Iio_mem_nhds hl.2)
  obtain ⟨u, hu, hsub⟩ := mem_nhdsGE_iff_exists_Icc_subset.mp (nhdsWithin_le_nhds hnh)
  exact ⟨p.1, l, u, hl.1, hu, (hsub (right_mem_Icc.mpr hu.le)).2.le,
    fun d hd => (hsub hd).1⟩

/-- A ramp which reaches one at the upper end of the chosen segment. -/
private def ramp (l u : ℝ) (p : I × 𝕋) : ℝ := max 0 ((p.1.val - l) / (u - l))

private lemma ramp_lip (l u : ℝ) : ∃ K, LipschitzWith K (ramp l u) := by
  have ht : LipschitzWith (1 * 1) (fun p : I × 𝕋 => p.1.val) :=
    (LipschitzWith.subtypeVal I).comp LipschitzWith.prod_fst
  have h := (lipschitzWith_smul (β := ℝ) (u - l)⁻¹).comp (ht.sub (LipschitzWith.const l))
  unfold ramp
  simp only [div_eq_inv_mul]
  exact ⟨_, (LipschitzWith.const (0 : ℝ)).max h⟩

/-- Allow progressively more of the angle as d increases. The jump in the
representative disappears in the quotient as soon as the ramp reaches one. -/
private def turn (z : 𝕋) (l u : ℝ) (p : I × 𝕋) : 𝕋 :=
  (min (ramp l u p) (rep (p.2 - z)) : ℝ)

private lemma turn_low {l u : ℝ} (hlu : l < u) (z : 𝕋) {p : I × 𝕋} (hp : p.1.val ≤ l) :
    turn z l u p = 0 := by
  have h := div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hp) (sub_nonneg.mpr hlu.le)
  rw [turn, ramp, max_eq_left h, min_eq_left (rep_mem _).1, AddCircle.coe_zero]

private lemma turn_high {l u : ℝ} (hlu : l < u) (z : 𝕋) {p : I × 𝕋} (hp : u ≤ p.1.val) :
    turn z l u p = p.2 - z := by
  have h : 1 ≤ (p.1.val - l) / (u - l) :=
    (one_le_div (sub_pos.mpr hlu)).mpr (by linarith)
  rw [turn, ramp, min_eq_right ((rep_mem _).2.le.trans (h.trans (le_max_right _ _))), coe_rep]

/-- Outside the vertical segment the angle is locally Lipschitz. At the
cut itself one can use either the constant map or the full circle map. -/
private lemma turn_lip {r : 𝕋 × 𝕋 → ℝ} (hr : Continuous r) {s : ℝ}
    {l u : ℝ} (hlu : l < u) {z : 𝕋}
    (hseg : ∀ d : I, d.val ∈ Icc l u → s < r (ends (d, z))) :
    ∃ K, LipschitzOnWith K (turn z l u) {p | r (ends p) ≤ s} := by
  have hc : IsClosed {p | r (ends p) ≤ s} := isClosed_le (hr.comp ends_continuous) continuous_const
  apply LocallyLipschitzOn.exists_lipschitzOnWith_of_compact hc.isCompact
  intro p hp
  have ha : LipschitzWith (1 + 0) (fun p : I × 𝕋 => p.2 - z) :=
    LipschitzWith.prod_snd.sub (LipschitzWith.const z)
  by_cases hz : p.2 = z
  · have ho : p.1.val ∉ Icc l u := by
      intro h
      have h' := hseg p.1 h
      rw [← hz, Prod.mk.eta] at h'
      exact h'.not_ge hp
    have hd : Continuous (fun p : I × 𝕋 => p.1.val) := continuous_subtypeVal.comp continuous_fst
    by_cases h : p.1.val < l
    · let U := {q : I × 𝕋 | q.1.val < l}
      have hU : U ∈ 𝓝 p := (isOpen_lt hd continuous_const).mem_nhds h
      refine ⟨0, U, mem_nhdsWithin_of_mem_nhds hU, ?_⟩
      intro a ha b hb
      rw [turn_low hlu z (le_of_lt ha), turn_low hlu z (le_of_lt hb), edist_self]
      exact bot_le
    · have hh : u < p.1.val := lt_of_not_ge fun h' => ho ⟨le_of_not_gt h, h'⟩
      let U := {q : I × 𝕋 | u < q.1.val}
      have hU : U ∈ 𝓝 p := (isOpen_lt continuous_const hd).mem_nhds hh
      refine ⟨1 + 0, U, mem_nhdsWithin_of_mem_nhds hU, ?_⟩
      intro a ha' b hb
      rw [turn_high hlu z (le_of_lt ha'), turn_high hlu z (le_of_lt hb)]
      exact ha a b
  · obtain ⟨U, hU, ht⟩ := rep_lip (x := p) ha (sub_ne_zero.mpr hz)
    obtain ⟨K, hK⟩ := ramp_lip l u
    have hramp := lipschitzWith_min.comp_lipschitzOnWith (hK.lipschitzOnWith.prodMk ht)
    have hturn := coe_lip.comp_lipschitzOnWith hramp
    exact ⟨_, U, mem_nhdsWithin_of_mem_nhds hU, hturn⟩

/-- Descend to endpoint pairs and antisymmetrize. -/
private def difference (P : I × 𝕋 → 𝕋) (p : 𝕋 × 𝕋) : 𝕋 :=
  P (coord p) - P (coord p.swap)

private lemma distinct {r : 𝕋 × 𝕋 → ℝ} (hd : ∀ a, r (a, a) = 0)
    {s : ℝ} (hs : 0 < s) {p : 𝕋 × 𝕋} (hp : r p = s) : p.2 ≠ p.1 := by
  intro he
  have h : p = (p.1, p.1) := Prod.ext rfl he
  exact hs.ne ((hd _).symm.trans ((congrArg r h.symm).trans hp))

private lemma difference_lip {r : 𝕋 × 𝕋 → ℝ} (hr : Continuous r)
    (hswap : ∀ p, r p.swap = r p) (hd : ∀ a, r (a, a) = 0) {s : ℝ} (hs : 0 < s)
    {P : I × 𝕋 → 𝕋} {K : ℝ≥0} (hP : LipschitzOnWith K P {p | r (ends p) ≤ s}) :
    ∃ L, LipschitzOnWith L (difference P) {p | r p = s} := by
  let X := {p | r p = s}
  have hc : IsClosed X := isClosed_eq hr continuous_const
  obtain ⟨M, hM⟩ := coord_lip hc.isCompact (fun _ hp => distinct hd hs hp)
  have hmap : MapsTo coord X {p | r (ends p) ≤ s} := by
    intro p hp
    change r (ends (coord p)) ≤ s
    rw [ends_coord]
    exact le_of_eq hp
  have hflip : MapsTo Prod.swap X X := fun p hp => (hswap p).trans hp
  have hswapLip : LipschitzWith (max 1 1) (Prod.swap : 𝕋 × 𝕋 → 𝕋 × 𝕋) :=
    LipschitzWith.prod_snd.prodMk LipschitzWith.prod_fst
  have hA := hP.comp hM hmap
  exact ⟨_, hA.sub (hA.comp hswapLip.lipschitzOnWith hflip)⟩

/-- At interior points of the cylinder both orders of the endpoints have
unique coordinates. At the boundary we keep the two ends separate. -/
private lemma difference_no_lift {r : 𝕋 × 𝕋 → ℝ} (hr : Continuous r)
    (hswap : ∀ p, r p.swap = r p) (hd : ∀ a, r (a, a) = 0) {s : ℝ} (hs : 0 < s)
    {P : I × 𝕋 → 𝕋} (hP : ContinuousOn P {p | r (ends p) ≤ s})
    (z : 𝕋) (h0 : ∀ a, P (0, a) = 0) (h1 : ∀ a, P (1, a) = a - z) :
    ¬ ∃ g : 𝕋 × 𝕋 → ℝ, ContinuousOn g {p | r p = s} ∧
      ∀ p, r p = s → (g p : 𝕋) = difference P p := by
  let H (p : I × 𝕋) := P p - P (reverse p)
  have hH : ContinuousOn H {p | r (ends p) ≤ s} := by
    refine hP.sub (hP.comp reverse_continuous.continuousOn ?_)
    intro p hp
    change r (ends (reverse p)) ≤ s
    rwa [ends_reverse, hswap]
  have he (a : 𝕋) : H (1, a) - H (0, a) = (a - z) + (a - z) := by
    simp only [H, reverse, ends_one, ends_zero, unitInterval.symm_one, unitInterval.symm_zero,
      h0, h1, sub_zero, zero_sub, sub_neg_eq_add]
  have hleft (a : 𝕋) : r (ends (0, a)) ≤ s := by simpa only [ends_zero, hd] using hs.le
  have hright (a : 𝕋) : r (ends (1, a)) ≤ s := by simpa only [ends_one, hd] using hs.le
  rintro ⟨g, hg, hl⟩
  apply no_lift_on_cylinder_level (hr.comp ends_continuous) hleft hright hH z he
  refine ⟨g ∘ ends, hg.comp ends_continuous.continuousOn (fun _ hp => hp), ?_⟩
  intro p hp
  change r (ends p) = s at hp
  have hrev : r (ends (reverse p)) = s := by rwa [ends_reverse, hswap]
  change (g (ends p) : 𝕋) = P p - P (reverse p)
  rw [hl _ hp, difference, coord_ends (distinct hd hs hp), ← ends_reverse,
    coord_ends (distinct hd hs hrev)]

end Obstruction

open Obstruction in
/-- A symmetric continuous function vanishing on the diagonal has an
antisymmetric Lipschitz circle map on each intermediate positive level
which admits no continuous real lift. -/
theorem circle_obstruction (r : 𝕋 × 𝕋 → ℝ) (hr : Continuous r)
    (hswap : ∀ p, r p.swap = r p) (hdiag : ∀ x, r (x, x) = 0)
    (s : ℝ) (hs : 0 < s) (hbig : ∃ p, s < r p) :
    ∃ (F : 𝕋 × 𝕋 → 𝕋) (L : ℝ),
      (∀ p, r p = s → F p.swap = -F p) ∧
      (∀ p, r p = s → ∀ q, r q = s → dist (F p) (F q) ≤ L * dist p q) ∧
      ¬ ∃ g : 𝕋 × 𝕋 → ℝ, ContinuousOn g {p | r p = s} ∧ ∀ p, r p = s → (g p : 𝕋) = F p := by
  obtain ⟨z, l, u, hl, hlu, hu, hseg⟩ := exists_segment hr hbig
  obtain ⟨K, hK⟩ := turn_lip hr hlu hseg
  obtain ⟨L, hL⟩ := difference_lip hr hswap hdiag hs hK
  refine ⟨difference (turn z l u), L, ?_, hL.dist_le_mul, ?_⟩
  · intro p _
    simp only [difference, Prod.swap_swap, neg_sub]
  · exact difference_no_lift hr hswap hdiag hs hK.continuousOn z
      (fun a => turn_low hlu z hl) (fun a => turn_high hlu z hu)

end L292

/-- info: 'L292.circle_obstruction' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.circle_obstruction
