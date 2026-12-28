import L292.TorusChart
import L292.LogSpan
import L292.LogPoles

/-! # One nonpolar domain leaves at most one additional generator

Pull a pole back into the punctured disk chart. Unless its class is
trivial or angular, its component stays in a closed band away from the
two ends. Joining the ends along the diagonal leaves this component
unchanged, so it must be the unique nonpolar domain.
-/

noncomputable section

open Set Complex

namespace L292.TorusChart

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

variable {K : Set T} {a b : T} {z : ℂ}

private lemma outside (hd : K ⊆ band) (h : ∀ p ∈ K, gap p < ‖z‖) :
    HasLog K (fun p => chart p - z) := by
  by_cases hz : z = 0
  · have hem : K = ∅ := eq_empty_iff_forall_notMem.mpr fun p hp =>
      (gap_mem p).1.not_gt (by simpa [hz] using h p hp)
    rw [hem]
    exact ⟨0, continuousOn_const, by simp⟩
  let H (p : unitInterval × T) := (p.1.val : ℂ) * chart p.2 - z
  have cc : ContinuousOn (fun p : unitInterval × T => chart p.2) (univ ×ˢ K) :=
    chart_cont.comp continuous_snd.continuousOn (fun _ hp => hd hp.2)
  have hc : ContinuousOn H (univ ×ˢ K) :=
    (((continuous_subtypeVal.comp continuous_fst).ofReal.continuousOn).mul cc).sub
      continuousOn_const
  have hn (t : unitInterval) (p) (hp : p ∈ K) : H (t,p) ≠ 0 := by
    apply sub_ne_zero.mpr
    apply ne_of_apply_ne norm
    rw [norm_mul, norm_real, Real.norm_eq_abs, abs_of_nonneg t.property.1, norm_chart]
    exact (lt_of_le_of_lt (mul_le_of_le_one_left (gap_mem p).1 t.property.2) (h p hp)).ne
  have h0 : HasLog K (fun p => H (0,p)) :=
    (HasLog.const (neg_ne_zero.mpr hz)).congr (by intro p _; simp [H])
  exact (HasLog.homotopy hc hn h0).congr (by intro p _; simp [H])

private lemma inside (hd : K ⊆ band) (h : ∀ p ∈ K, ‖z‖ < gap p) :
    HasLog K (fun p => (chart p - z) / chart p) := by
  let H (p : unitInterval × T) := (chart p.2 - p.1.val * z) / chart p.2
  have cc : ContinuousOn (fun p : unitInterval × T => chart p.2) (univ ×ˢ K) :=
    chart_cont.comp continuous_snd.continuousOn (fun _ hp => hd hp.2)
  have hc : ContinuousOn H (univ ×ˢ K) :=
    (cc.sub ((continuous_subtypeVal.comp continuous_fst).ofReal.mul
      continuous_const).continuousOn).div cc (fun _ hp => chart_ne _ (hd hp.2))
  have hn (t : unitInterval) (p) (hp : p ∈ K) : H (t,p) ≠ 0 := by
    apply div_ne_zero _ (chart_ne _ (hd hp))
    apply sub_ne_zero.mpr
    apply ne_of_apply_ne norm
    rw [norm_mul, norm_real, Real.norm_eq_abs, abs_of_nonneg t.property.1, norm_chart]
    exact (lt_of_le_of_lt (mul_le_of_le_one_left (norm_nonneg z) t.property.2) (h p hp)).ne'
  have h0 : HasLog K (fun p => H (0,p)) :=
    (HasLog.const one_ne_zero).congr (by intro p hp; simp [H, div_self (chart_ne p (hd hp))])
  exact (HasLog.homotopy hc hn h0).congr (by intro p _; simp [H])

private lemma limits (hk : IsCompact K) (hd : K ⊆ band) :
    ∃ l u : ℝ, 0 < l ∧ u < 1 ∧ ∀ p ∈ K, gap p ∈ Icc l u := by
  rcases K.eq_empty_or_nonempty with rfl | hn
  · exact ⟨1, 0, zero_lt_one, zero_lt_one, by simp⟩
  obtain ⟨p, hp, hl⟩ := hk.exists_isMinOn hn (gap_cont.mono hd)
  obtain ⟨q, _, hu⟩ := hk.exists_isMaxOn hn (gap_cont.mono hd)
  exact ⟨_, _, gap_pos (hd hp), (gap_mem q).2, fun _ h => ⟨hl h, hu h⟩⟩

private lemma chart_misses (hd : K ⊆ band) (ha : a ∈ (K ∪ diagonal 𝕋)ᶜ) :
    chart a ∉ chart '' K := by
  rintro ⟨p, hp, he⟩
  have e := chart_inj (hd hp) (show a ∈ band from fun h => ha (Or.inr h)) he
  exact ha (Or.inl (e ▸ hp))

private lemma same_pole (hk : IsCompact K) (hd : K ⊆ band)
    (ha : a ∈ (K ∪ diagonal 𝕋)ᶜ) (hb : b ∈ connectedComponentIn (K ∪ diagonal 𝕋)ᶜ a) :
    HasLog K (fun p => (chart p - chart b) / (chart p - chart a)) := by
  have hsub := connectedComponentIn_subset (K ∪ diagonal 𝕋)ᶜ a
  have hpre := isPreconnected_connectedComponentIn.image chart
    (chart_cont.mono (show connectedComponentIn (K ∪ diagonal 𝕋)ᶜ a ⊆ band from
      fun p hp h => hsub hp (Or.inr h)))
  have hmem : chart b ∈ connectedComponentIn (chart '' K)ᶜ (chart a) := by
    refine hpre.subset_connectedComponentIn
      (mem_image_of_mem _ (mem_connectedComponentIn ha)) ?_ (mem_image_of_mem _ hb)
    rintro _ ⟨p,hp,rfl⟩
    exact chart_misses hd (hsub hp)
  exact (direction_ratio_log (hk.image_of_continuousOn (chart_cont.mono hd)) hmem).comp
    (chart_cont.mono hd) (mapsTo_image _ _)

/-- If all poles in the component of a avoid the two end collars,
this component is also a component of the torus complement. -/
private lemma stays_nonpolar (hk : IsCompact K) (ha : a ∈ (K ∪ diagonal 𝕋)ᶜ)
    {l u : ℝ} (hl : 0 < l) (hu : u < 1)
    (hbound : ∀ b ∈ connectedComponentIn (K ∪ diagonal 𝕋)ᶜ a, gap b ∈ Icc l u) :
    Nonpolar K (connectedComponentIn (K ∪ diagonal 𝕋)ᶜ a) := by
  have : LocallyPathConnectedSpace 𝕋 :=
    (QuotientAddGroup.isQuotientMap_mk _).locallyPathConnectedSpace
  let C := connectedComponentIn (K ∪ diagonal 𝕋)ᶜ a
  have hcl : closure C ⊆ {p | gap p ∈ Icc l u} :=
    closure_minimal (fun x hx => hbound x hx) (closed_band hl hu)
  have hmiss (p) (hp : p ∈ closure C) : p ∉ diagonal 𝕋 := by
    intro h
    have hpos := hl.trans_le (hcl hp).1
    have e : p.2 - p.1 = 0 := sub_eq_zero.mpr (mem_diagonal_iff.mp h).symm
    have hzero : gap p = 0 := by
      unfold gap
      rw [e, ← AddCircle.coe_zero (1 : ℝ)]
      exact AddCircle.equivIco_coe_of_mem (by simp)
    exact hpos.ne hzero.symm
  have ha' : a ∈ Kᶜ := fun h => ha (Or.inl h)
  have hh := hk.isClosed.union (isClosed_diagonal (X := 𝕋))
  have ho : IsOpen C := hh.isOpen_compl.connectedComponentIn
  have hf : frontier C ⊆ K := fun p hp =>
    (complementary_frontier hh a hp).resolve_right (hmiss p (frontier_subset_closure hp))
  have hc : C ⊆ Kᶜ :=
    fun _ hp h => connectedComponentIn_subset _ _ hp (Or.inl h)
  refine ⟨⟨a, ha', Subset.antisymm
    (isPreconnected_connectedComponentIn.subset_connectedComponentIn
      (mem_connectedComponentIn ha) hc) ?_⟩,
    disjoint_left.mpr (fun {p} hp => hmiss p (subset_closure hp))⟩
  refine isPreconnected_connectedComponentIn.subset_of_closure_inter_subset ho
    ⟨a, mem_connectedComponentIn ha', mem_connectedComponentIn ha⟩ ?_
  rintro p ⟨hp,hk⟩
  by_contra hn
  exact connectedComponentIn_subset _ _ hk (hf (by rw [ho.frontier_eq]; exact ⟨hp,hn⟩))

open LogSpan

/-- The angular map and the direction from one extra pole generate
all classes on K. -/
theorem generators (hk : IsCompact K) (hd : K ⊆ band)
    (hu : ∃! U, Nonpolar K U) :
    ∃ B : T → ℂ, (∀ x ∈ K, B x ≠ 0) ∧ ∀ f : T → ℂ, ContinuousOn f K →
      (∀ x ∈ K, f x ≠ 0) → Span K chart B f := by
  obtain ⟨U, ⟨⟨a, ha, hU⟩, hu⟩, hun⟩ := hu
  have ma : a ∈ U := hU.symm ▸ mem_connectedComponentIn ha
  have ha' : a ∈ (K ∪ diagonal 𝕋)ᶜ := fun h => disjoint_left.mp hu ma (h.resolve_left ha)
  let B (p : T) := chart p - chart a
  have hb (x) (hx : x ∈ K) : B x ≠ 0 :=
    sub_ne_zero.mpr (fun e => chart_misses hd ha' ⟨x,hx,e⟩)
  refine ⟨B, hb, fun f hf hn => span_all hk (chart_cont.mono hd) (chart_inj.mono hd)
    (fun x hx => chart_ne x (hd hx)) hb ?_ hf hn⟩
  intro z h
  obtain ⟨l,u,hl,hu,hbound⟩ := limits hk hd
  by_cases hsmall : ‖z‖ < l
  · exact Span.of_left (inside hd (fun x hx => hsmall.trans_le (hbound x hx).1))
  by_cases hbig : u < ‖z‖
  · exact Span.of_log (outside hd (fun x hx => (hbound x hx).2.trans_lt hbig))
  obtain ⟨b,hb',rfl⟩ := chart_surj (hl.trans_le (le_of_not_gt hsmall))
    ((le_of_not_gt hbig).trans_lt hu)
  have mb : b ∈ (K ∪ diagonal 𝕋)ᶜ :=
    fun hm => h (mem_image_of_mem chart (hm.resolve_right hb'))
  let C := connectedComponentIn (K ∪ diagonal 𝕋)ᶜ b
  by_cases hband : ∀ x ∈ C, gap x ∈ Icc l u
  · have eq : C = U := hun C (stays_nonpolar hk mb hl hu hband)
    have hmem : a ∈ C := eq.symm ▸ ma
    have hh := same_pole hk hd mb hmem
    apply Span.of_right
    refine hh.inv.congr ?_
    intro p hp
    exact inv_div _ _
  push Not at hband
  obtain ⟨x,hx,hbad⟩ := hband
  have he := same_pole hk hd mb hx
  have hne (p) (hp : p ∈ K) : chart p - chart x ≠ 0 :=
    sub_ne_zero.mpr (fun e => chart_misses hd (connectedComponentIn_subset _ _ hx) ⟨p,hp,e⟩)
  by_cases hlow : gap x < l
  · have hh := inside (z := chart x) hd
      (fun p hp => (norm_chart x).trans_lt (hlow.trans_le (hbound p hp).1))
    apply Span.of_left
    exact (hh.div he).congr fun p hp => div_div_div_cancel_left₀ _ _ (hne p hp)
  · have hhi : u < gap x := lt_of_not_ge (fun hy => hbad ⟨le_of_not_gt hlow, hy⟩)
    have hh := outside (z := chart x) hd
      (fun p hp => ((hbound p hp).2.trans_lt hhi).trans_eq (norm_chart x).symm)
    apply Span.of_log
    exact (hh.div he).congr fun p hp => div_div_cancel₀ (hne p hp)

end L292.TorusChart
