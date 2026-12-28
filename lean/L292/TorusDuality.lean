import L292.LogTransfer
import L292.LogStrip
import L292.TorusPoles

/-! # Angular classes and the nonpolar domain of the image

A half turn in the source reverses the chord. The lifted angle must
therefore change by a nonzero number of turns on the generator. Transport
the chart generators across the record embedding using logarithm classes.
-/

noncomputable section

open Set Complex
open scoped Real

namespace L292

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋
local notation "halfTurn" => ((1/2 : ℝ) : 𝕋)

namespace TorusChart

/-- A lift on the real line cannot close up after one turn. Otherwise the
angle increment over a half turn changes sign and is zero somewhere. -/
private theorem half_increment {f : 𝕋 → ℂ}
    (hn : ∀ x, f x ≠ 0)
    (hs : ∀ a : 𝕋, ∃ t : ℝ, 0 < t ∧ f (a + halfTurn) = -(t : ℂ) * f a)
    {l : ℝ → ℂ} (hl : Continuous l) (he : ∀ x : ℝ, exp (l x) = f (x : 𝕋)) :
    l 1 ≠ l 0 := by
  intro h
  let u (x : ℝ) := (l (x + 1/2) - l x).im
  have hc : Continuous u :=
    continuous_im.comp ((hl.comp (continuous_id'.add continuous_const)).sub hl)
  have nz (x) : u x ≠ 0 := by
    intro e
    obtain ⟨t, ht, hmul⟩ := hs (x : 𝕋)
    have eq : exp (l (x+1/2) - l x) = -(t : ℂ) := by
      rw [exp_sub, he, he, AddCircle.coe_add, hmul, mul_div_cancel_right₀ _ (hn _)]
    have r := congrArg re eq
    rw [exp_re, show (l (x+1/2) - l x).im = 0 from e, Real.cos_zero, mul_one, neg_re,
      ofReal_re] at r
    exact (Real.exp_pos _).not_ge (r.trans_le (neg_nonpos.mpr ht.le))
  have e : u (1/2) = -u 0 := by
    unfold u
    rw [show (1:ℝ)/2+1/2 = 1 by norm_num, h, zero_add, sub_im, sub_im, neg_sub]
  have hz : 0 ∈ u '' Icc 0 (1/2) := by
    rcases le_total (u 0) 0 with hm | hm
    · exact intermediate_value_Icc (by norm_num : (0:ℝ) ≤ 1/2) hc.continuousOn
        ⟨hm, by rw [e]; exact neg_nonneg.mpr hm⟩
    · exact intermediate_value_Icc' (by norm_num : (0:ℝ) ≤ 1/2) hc.continuousOn
        ⟨by rw [e]; exact neg_nonpos.mpr hm, hm⟩
  obtain ⟨x, _, hx⟩ := hz
  exact nz x hx

private theorem half_class {f : 𝕋 → ℂ} (hf : Continuous f) (hn : ∀ x, f x ≠ 0)
    (hs : ∀ a : 𝕋, ∃ t : ℝ, 0 < t ∧ f (a + halfTurn) = -(t : ℂ) * f a) :
    ∃ d : ℤ, d ≠ 0 ∧ HasLog univ (fun a => f a / phase a ^ d) := by
  have hc : Continuous (fun t : ℝ => (t : 𝕋)) := AddCircle.continuous_mk' 1
  obtain ⟨l, hl, he⟩ := log_on_line isOpen_univ (hf.comp hc).continuousOn
    (fun x _ => hn (x : 𝕋))
  have h (x : ℝ) : exp (l x) = f (x : 𝕋) := he x (mem_univ x)
  have hne := half_increment hn hs (continuousOn_univ.mp hl) h
  obtain ⟨d, hd⟩ := exp_eq_exp_iff_exists_int.mp
    (show exp (l 1) = exp (l 0) by rw [h, h, AddCircle.coe_period, AddCircle.coe_zero])
  let g (x : ℝ) := l x - (d : ℂ) * (x * (2 * π * I))
  have cg : Continuous g := by
    exact (continuousOn_univ.mp hl).sub (continuous_const.mul (continuous_ofReal.mul continuous_const))
  have eq : g 0 = g (0+1) := by simp [g,hd]
  refine ⟨d, fun e => hne (by simpa [e] using hd), AddCircle.liftIco 1 0 g,
    (AddCircle.liftIco_continuous eq cg.continuousOn).continuousOn, ?_⟩
  intro a _
  obtain ⟨x,hx,rfl⟩ := AddCircle.eq_coe_Ico a
  rw [AddCircle.liftIco_coe_apply (by rwa [zero_add] : x ∈ Ico 0 (0+1))]
  unfold g
  rw [exp_sub, h, exp_intCast_mul, ← phase_coe]

/-- Move each chord's second parameter continuously from the half-turn
position to its actual position inside the cylinder. -/
theorem angular_power {F : T → ℂ} (hc : ContinuousOn F band)
    (hn : ∀ p ∈ band, F p ≠ 0)
    (hs : ∀ a : 𝕋, ∃ t : ℝ, 0 < t ∧ F (a + halfTurn,a) = -(t : ℂ) * F (a,a + halfTurn)) :
    ∃ d : ℤ, d ≠ 0 ∧ HasLog band (fun p => F p / chart p ^ d) := by
  let f (a : 𝕋) := F (a, a + halfTurn)
  have hm (a : 𝕋) : (a,a+halfTurn) ∈ band := band_at a (by constructor <;> norm_num)
  have cf : Continuous f := hc.comp_continuous
    (continuous_id'.prodMk (continuous_id'.add continuous_const)) hm
  have hhalf : halfTurn + halfTurn = 0 := by
    rw [← AddCircle.coe_add, show (1:ℝ)/2+1/2 = 1 by norm_num, AddCircle.coe_period]
  obtain ⟨d,hd,hf⟩ := half_class cf (fun x => hn _ (hm x)) (by
    intro a
    simpa only [f, add_assoc, hhalf, add_zero] using hs a)
  let t (p : unitInterval × T) := (1 - p.1.val) * (1/2) + p.1.val * gap p.2
  let P (p : unitInterval × T) := (p.2.1, p.2.1 + (t p : 𝕋))
  have mt (p : unitInterval × T) (hp : p.2 ∈ band) : t p ∈ Ioo 0 1 := by
    have h : (1 - p.1.val) + p.1.val = 1 := sub_add_cancel _ _
    exact convex_Ioo (0:ℝ) 1 (by constructor <;> norm_num)
      ⟨gap_pos hp, (gap_mem _).2⟩ (sub_nonneg.mpr p.1.property.2) p.1.property.1 h
  have mP (p : unitInterval × T) (hp : p.2 ∈ band) : P p ∈ band := band_at _ (mt p hp)
  have cG : ContinuousOn (fun p : unitInterval × T => gap p.2) (univ ×ˢ band) :=
    gap_cont.comp continuous_snd.continuousOn (fun _ hp => hp.2)
  have ct : ContinuousOn t (univ ×ˢ band) := by
    unfold t
    exact (((continuous_const.sub (continuous_subtypeVal.comp continuous_fst)).mul
      continuous_const).continuousOn).add
        ((continuous_subtypeVal.comp continuous_fst).continuousOn.mul cG)
  have cm : Continuous (fun x : ℝ => (x : 𝕋)) := AddCircle.continuous_mk' 1
  have cp : ContinuousOn P (univ ×ˢ band) :=
    (continuous_fst.comp continuous_snd).continuousOn.prodMk
      ((continuous_fst.comp continuous_snd).continuousOn.add (cm.comp_continuousOn ct))
  let H (p : unitInterval × T) := F (P p) / chart p.2 ^ d
  have cH : ContinuousOn H (univ ×ˢ band) :=
    (hc.comp cp (fun x hx => mP x hx.2)).div
      ((chart_cont.zpow₀ d (fun x hx => .inl (chart_ne _ hx))).comp continuous_snd.continuousOn
        (fun x hx => hx.2)) (fun x hx => zpow_ne_zero _ (chart_ne _ hx.2))
  have nH (i : unitInterval) (p) (hp : p ∈ band) : H (i,p) ≠ 0 :=
    div_ne_zero (hn _ (mP (i,p) hp)) (zpow_ne_zero _ (chart_ne _ hp))
  have lg : HasLog band (fun p => (gap p : ℂ)) :=
    HasLog.slit gap_cont.ofReal (fun p hp => mem_slitPlane_iff.mpr
      (.inl (by rw [ofReal_re]; exact gap_pos hp)))
  have h0 : HasLog band (fun p => H (0,p)) := by
    apply ((hf.comp continuous_fst.continuousOn (mapsTo_univ _ _)).div (lg.zpow d)).congr
    intro p _
    simp only [Function.comp_apply, f, H, P, t, show (0 : unitInterval).val = 0 from rfl, sub_zero, one_mul,
      zero_mul, add_zero, chart, mul_zpow, div_div, mul_comm (phase p.1 ^ d)]
  refine ⟨d, hd, (HasLog.homotopy cH nH h0).congr ?_⟩
  intro p hp
  simp only [H, P, t, show (1 : unitInterval).val = 1 from rfl, sub_self, zero_mul, one_mul, zero_add,
    gap_coe, add_sub_cancel, Prod.mk.eta]

end TorusChart

open TorusChart in
/-- Circle classes of an injective compact record with a single source
nonpolar domain. All nonpolar target directions are equivalent, up to
logarithms, to the one at y. Together with the angle they generate. -/
theorem torus_duality {K : Set T} {F : T → ℂ} (hk : IsCompact K)
    (hd : Disjoint K (diagonal 𝕋)) (hu : ∃! U, Nonpolar K U)
    (hc : ContinuousOn F (diagonal 𝕋)ᶜ)
    (hn : ∀ z ∈ (diagonal 𝕋)ᶜ, F z ≠ 0) (hi : InjOn F K)
    (hs : ∀ a : 𝕋, ∃ t : ℝ, 0 < t ∧ F (a + halfTurn,a) = -(t : ℂ) * F (a,a + halfTurn)) :
    ∃ y ∉ F '' K, (∀ z ∉ F '' K, HasLog K (fun p => F p - z) ∨
      HasLog K (fun p => (F p - z) / F p) ∨
      HasLog K (fun p => (F p - z) / (F p - y))) ∧
      ∀ f : T → ℂ, ContinuousOn f K → (∀ p ∈ K, f p ≠ 0) →
        ∃ m n : ℤ, HasLog K (fun p => f p / (F p ^ m * (F p - y) ^ n)) := by
  have hsub : K ⊆ band := disjoint_left.mp hd
  obtain ⟨B,hB,gen⟩ := generators hk hsub hu
  obtain ⟨d,hne,hlog⟩ := angular_power hc hn hs
  refine LogSpan.transfer hk (hc.mono hsub) hi (fun p hp => hn p (hsub hp))
    (fun p hp => chart_ne p (hsub hp)) hB hne (hlog.mono hsub) ?_
  intro z hz
  exact gen _ ((hc.mono hsub).sub continuousOn_const)
    (fun x hx => sub_ne_zero.mpr (fun e => hz ⟨x,hx,e⟩))

end L292

/-- info: 'L292.torus_duality' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.torus_duality
