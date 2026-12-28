import L292.ShortChain

/-! # Passage from short chains to a shortest detecting loop

Minimize the Lipschitz constant on the unit interval. The angle coordinate
records the winding even for discontinuous approximations. We use compactness
in the topology of pointwise convergence: each pair of times gives a closed
distance inequality, and the limiting inequalities imply continuity.
-/

noncomputable section
namespace L292.Separator
open Set

variable {E : Type*} [MetricSpace E] {F : E → UnitAddCircle}

/-- Transport every angle by the same whole number of turns. -/
def shift (a : ℝ) (ha : (a : UnitAddCircle) = 0) (p : Cover F) : Cover F :=
  ⟨(point p, angle p + a), by
    change ((angle p + a : ℝ) : UnitAddCircle) = F (point p)
    rw [AddCircle.coe_add, ha, add_zero, coe_angle]⟩

lemma shift_dist (a : ℝ) (ha : (a : UnitAddCircle) = 0) (p q : Cover F) :
    dist (shift a ha p) (shift a ha q) = dist p q := by
  rw [cover_dist, cover_dist p q]
  exact congrArg (max (dist (point p) (point q))) (dist_add_right _ _ a)

private theorem path_bound {ε : ℝ} {n : ℕ} {w : ℕ → Cover F} (hw : Circuit F ε n w)
    {i j : ℕ} (hij : i ≤ j) (hj : j ≤ n) :
    dist (w i) (w j) ≤ (j - (i : ℝ)) * ε := by
  induction j, hij using Nat.le_induction with
  | base => simp
  | succ j _ ih =>
    have h := dist_triangle (w i) (w j) (w (j+1))
    push_cast
    linarith [ih (by omega), hw.1 j (by omega)]

private theorem floor_bound {ε B : ℝ} {n : ℕ} {w : ℕ → Cover F} (hw : Circuit F ε n w)
    (he : 0 < ε) (hB : n * ε ≤ B) {x y : ℝ} (hx : 0 ≤ x) (hy : y ≤ 1) (hxy : x ≤ y) :
    dist (w ⌊n*x⌋₊) (w ⌊n*y⌋₊) ≤ B * dist x y + ε := by
  have hn : (0 : ℝ) ≤ n := by positivity
  have hy' : ⌊n*y⌋₊ ≤ n := by
    simpa using Nat.floor_mono (mul_le_mul_of_nonneg_left hy hn)
  refine (path_bound hw (Nat.floor_mono (mul_le_mul_of_nonneg_left hxy hn)) hy').trans ?_
  have hd : (↑⌊n*y⌋₊ : ℝ) - ↑⌊n*x⌋₊ ≤ n*(y-x) + 1 := by
    linarith [Nat.floor_le (mul_nonneg hn (hx.trans hxy)), Nat.lt_floor_add_one (n*x)]
  rw [Real.dist_eq, abs_sub_comm, abs_of_nonneg (sub_nonneg.mpr hxy)]
  linarith [mul_le_mul_of_nonneg_right hd he.le,
    mul_le_mul_of_nonneg_right hB (sub_nonneg.mpr hxy)]

/-- Require an actual change of sheet. This condition is closed. -/
def Detects (w : ℝ → Cover F) : Prop :=
  point (w 0) = point (w 1) ∧ 1 ≤ dist (angle (w 0)) (angle (w 1))

def Bound (D ε : ℝ) (w : ℝ → Cover F) : Prop :=
  ∀ x y, dist (w x) (w y) ≤ D * dist x y + ε

private theorem approximate {ε B : ℝ} {n : ℕ} {w : ℕ → Cover F} (hw : Circuit F ε n w)
    (he : 0 < ε) (hb : 0 ≤ B) (hB : n * ε ≤ B) :
    ∃ u : ℝ → Cover F, Detects u ∧ Bound B ε u := by
  let c (x : ℝ) := projIcc 0 1 zero_le_one x
  let u (x : ℝ) := w ⌊n * (c x).val⌋₊
  have h0 : u 0 = w 0 := by simp [u, c]
  have h1 : u 1 = w n := by simp [u, c]
  refine ⟨u, ?_, ?_⟩
  · rw [Detects, h0, h1]
    exact ⟨hw.2.1, sheet_gap (by rw [coe_angle, coe_angle, hw.2.1]) hw.2.2⟩
  intro x y
  have hd : dist (c x).val (c y).val ≤ dist x y := by
    change dist (c x) (c y) ≤ dist x y
    simpa only [NNReal.coe_one, one_mul] using (LipschitzWith.projIcc zero_le_one).dist_le_mul x y
  refine le_trans ?_ (add_le_add_left (mul_le_mul_of_nonneg_left hd hb) ε)
  rcases le_total (c x).val (c y).val with h | h
  · exact floor_bound hw he hB (c x).property.1 (c y).property.2 h
  · rw [dist_comm, dist_comm (c x).val]
    exact floor_bound hw he hB (c y).property.1 (c x).property.2 h

private def candidates (F : E → UnitAddCircle) (B ε : ℝ) :
    Set (ℝ × (ℝ → Cover F)) :=
  {p | p.1 ∈ Icc 0 B ∧ angle (p.2 0) ∈ Icc 0 1 ∧ Detects p.2 ∧ Bound p.1 ε p.2}

private theorem closed_candidates (F : E → UnitAddCircle) (B ε : ℝ) :
    IsClosed (candidates F B ε) := by
  have cp (t : ℝ) : Continuous (fun p : ℝ × (ℝ → Cover F) => (p.2 t).val) :=
    continuous_subtypeVal.comp ((continuous_apply t).comp continuous_snd)
  unfold candidates Detects Bound
  simp only [ofPred_and, ofPred_forall]
  refine (isClosed_Icc.preimage continuous_fst).inter
    ((isClosed_Icc.preimage (cp 0).snd).inter
    (((isClosed_eq (cp 0).fst (cp 1).fst).inter
      (isClosed_le continuous_const ((cp 0).snd.dist (cp 1).snd))).inter ?_))
  refine isClosed_iInter fun x => isClosed_iInter fun y => isClosed_le ?_ ?_
  · exact ((continuous_apply x).comp continuous_snd).dist
      ((continuous_apply y).comp continuous_snd)
  · exact (continuous_fst.mul continuous_const).add continuous_const

private theorem compact_candidates [CompactSpace E] (hF : Continuous F)
    {B ε : ℝ} (he : ε ≤ 1) : IsCompact (candidates F B ε) := by
  have hc : IsClosed {p : E × ℝ | (p.2 : UnitAddCircle) = F p.1} :=
    isClosed_eq ((AddCircle.continuous_mk' 1).comp continuous_snd) (hF.comp continuous_fst)
  let K (t : ℝ) := (Subtype.val : Cover F → E × ℝ) ⁻¹'
    (univ ×ˢ Metric.closedBall (0 : ℝ) (B * dist t 0 + 2))
  have hk (t : ℝ) : IsCompact (K t) :=
    hc.isClosedEmbedding_subtypeVal.isCompact_preimage
      (isCompact_univ.prod (isCompact_closedBall _ _))
  refine ((isCompact_Icc : IsCompact (Icc 0 B)).prod (isCompact_univ_pi hk)).of_isClosed_subset
    (closed_candidates F B ε) ?_
  rintro ⟨D, w⟩ ⟨hD, ha, _, hw⟩
  refine ⟨hD, fun t _ => ⟨mem_univ _, Metric.mem_closedBall.mpr ?_⟩⟩
  change dist (angle (w t)) 0 ≤ _
  have h0 : dist (angle (w 0)) 0 ≤ 1 := by
    rw [Real.dist_0_eq_abs, abs_of_nonneg ha.1]
    exact ha.2
  have ht := hw t 0
  rw [cover_dist, max_le_iff] at ht
  have hDB : D ≤ B := hD.2
  linarith [dist_triangle (angle (w t)) (angle (w 0)) 0, ht.2,
    mul_le_mul_of_nonneg_right hDB (dist_nonneg (x := t) (y := (0:ℝ)))]

private theorem normalize {D B ε : ℝ} (hD : D ∈ Icc 0 B)
    {w : ℝ → Cover F} (hw : Detects w) (hb : Bound D ε w) :
    ∃ u, (D,u) ∈ candidates F B ε := by
  obtain ⟨t, ht, he⟩ := AddCircle.eq_coe_Ico (angle (w 0) : UnitAddCircle)
  let a := t - angle (w 0)
  have ha : (a : UnitAddCircle) = 0 := by unfold a; rw [AddCircle.coe_sub, he, sub_self]
  refine ⟨fun x => shift a ha (w x), hD, ?_, ⟨hw.1, ?_⟩, ?_⟩
  · change angle (w 0) + (t - angle (w 0)) ∈ Icc 0 1
    rw [add_sub_cancel]
    exact ⟨ht.1, ht.2.le⟩
  · change 1 ≤ dist (angle (w 0) + a) (angle (w 1) + a)
    rw [dist_add_right]
    exact hw.2
  · intro x y
    rw [shift_dist]
    exact hb x y

private theorem limiting_loop [CompactSpace E] (hF : Continuous F)
    {B : ℝ} (hb : 0 ≤ B)
    (hc : ∀ η : ℝ, 0 < η → η ≤ 1 →
      ∃ ε : ℝ, 0 < ε ∧ ε ≤ η ∧ ∃ (n : ℕ) (w : ℕ → Cover F), Circuit F ε n w ∧ n * ε ≤ B) :
    (candidates F B 0).Nonempty := by
  let J := Ioc (0 : ℝ) 1
  let _ : Nonempty J := ⟨⟨1, zero_lt_one, le_rfl⟩⟩
  let K (e : J) := candidates F B e.val
  have hne (e : J) : (K e).Nonempty := by
    obtain ⟨ε, hε, he, n, w, hw, hB⟩ := hc e e.property.1 e.property.2
    obtain ⟨u, hu, hbu⟩ := approximate hw hε hb hB
    obtain ⟨v, hv⟩ := normalize (show B ∈ Icc 0 B from ⟨hb, le_rfl⟩) hu hbu
    exact ⟨(B, v), hv.1, hv.2.1, hv.2.2.1,
      fun x y => (hv.2.2.2 x y).trans (add_le_add_right he _)⟩
  have mono {e d : J} (hed : e ≤ d) : K e ⊆ K d := by
    rintro p ⟨h1, h2, h3, h4⟩
    exact ⟨h1, h2, h3, fun x y => (h4 x y).trans (add_le_add_right (show e.val ≤ d.val from hed) _)⟩
  have hd : Directed (· ⊇ ·) K := fun e d =>
    ⟨min e d, mono (min_le_left _ _), mono (min_le_right _ _)⟩
  obtain ⟨p, hp⟩ := IsCompact.nonempty_iInter_of_directed_nonempty_isCompact_isClosed K hd hne
    (fun e => compact_candidates hF e.property.2) (fun _ => closed_candidates _ _ _)
  have hm := mem_iInter.mp hp
  obtain ⟨h1, h2, h3, _⟩ := hm ⟨1, zero_lt_one, le_rfl⟩
  refine ⟨p, h1, h2, h3, fun x y => ?_⟩
  rw [add_zero]
  apply le_of_forall_pos_le_add
  intro ε hε
  exact ((hm ⟨min ε 1, lt_min hε zero_lt_one, min_le_right _ _⟩).2.2.2 x y).trans
    (add_le_add_right (min_le_left _ _) _)

/-- The two uses of compactness in §3. A circle map with no real lift
detects a rectifiable loop, and among such loops a minimum speed bound
is attained. Both coordinates of the lifted path use the same bound. -/
theorem shortest_loop [CompactSpace E] (hp : FinePacking E)
    {L : ℝ} (hF : ∀ x y, dist (F x) (F y) ≤ L * dist x y)
    (hn : ¬ ∃ f : E → ℝ, Continuous f ∧ ∀ x, (f x : UnitAddCircle) = F x) :
    ∃ (D : ℝ) (w : ℝ → Cover F), 0 < D ∧ point (w 0) = point (w 1) ∧
      angle (w 0) ≠ angle (w 1) ∧ (∀ x y, dist (w x) (w y) ≤ D * dist x y) ∧
      ∀ (C : ℝ) (v : ℝ → Cover F), point (v 0) = point (v 1) →
        angle (v 0) ≠ angle (v 1) → (∀ x y, dist (v x) (v y) ≤ C * dist x y) → D ≤ C := by
  have hL : 1 ≤ max 1 L := le_max_left _ _
  have hF' (x y : E) : dist (F x) (F y) ≤ max 1 L * dist x y :=
    (hF x y).trans (mul_le_mul_of_nonneg_right (le_max_right _ _) dist_nonneg)
  have hc : Continuous F :=
    (show LipschitzWith ⟨max 1 L, zero_le_one.trans hL⟩ F from
      LipschitzWith.of_dist_le_mul hF').continuous
  obtain ⟨B, hb, hcir⟩ := short_circuits hp hL hF' hn
  obtain ⟨⟨D,w⟩, ⟨hD, _, hw, h⟩, hm⟩ :=
    (compact_candidates hc zero_le_one).exists_isMinOn (limiting_loop hc hb hcir)
      continuous_fst.continuousOn
  have hle (x y : ℝ) : dist (w x) (w y) ≤ D * dist x y := by simpa using h x y
  have hd : 0 < D := by
    have h01 := hle 0 1
    rw [cover_dist, max_le_iff, Real.dist_eq 0 1] at h01
    norm_num at h01
    exact zero_lt_one.trans_le (hw.2.trans h01.2)
  refine ⟨D, w, hd, hw.1, (dist_pos.mp (zero_lt_one.trans_le hw.2)), hle, ?_⟩
  intro C v he ha hv
  by_cases hCB : C ≤ B
  · have hC : 0 ≤ C := by
      have h01 := dist_nonneg.trans (hv 0 1)
      simpa using h01
    have hdet : Detects v :=
      ⟨he, sheet_gap (by rw [coe_angle, coe_angle, he]) ha⟩
    obtain ⟨u, hu⟩ := normalize (ε := 0) (show C ∈ Icc 0 B from ⟨hC, hCB⟩) hdet
      (fun x y => by simpa using hv x y)
    exact hm hu
  · exact le_trans hD.2 (le_of_not_ge hCB)

end L292.Separator

/-- info: 'L292.Separator.shortest_loop' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.Separator.shortest_loop
