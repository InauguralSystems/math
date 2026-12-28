import L292.Statement
import L292.LevelPacking
import L292.LevelLoop
import L292.TorusArea
import L292.WindingParity
import L292.Nesting

/-! # L292, all side lengths for a regular C² traversal

We apply §3's length bound and shortest-loop argument using an
antisymmetric circle map on the level. If an arc of the shortest loop
joins a chord to its reversal, reflecting the arc gives another simple
loop. The two record windings would have opposite parity. Otherwise the
loop and its swap have disjoint records and §2's area argument applies.
-/

open Set Isoperimetric

namespace L292

local notation "𝕋" => UnitAddCircle

variable {γ : ℝ → ℂ} {s : ℝ}

theorem larger_chord (hp : Function.Periodic γ 1)
    (hD : s < Metric.diam (range γ)) :
    ∃ p, s < ‖torusChord γ p‖ := by
  by_contra! h
  have hs : 0 ≤ s := (norm_nonneg _).trans (h (0,0))
  apply hD.not_ge
  refine Metric.diam_le_of_forall_dist_le hs ?_
  rintro _ ⟨a, rfl⟩ _ ⟨b, rfl⟩
  simpa only [torusChord, torusEnds_coe hp, dist_eq_norm] using h (b,a)

/-- Loop criterion of §3. The level of the auxiliary function only
needs to be contained in the chord level. In §7 this allows us to use
the boundary of the symmetric open set instead of all length-s chords. -/
theorem rectangle_of_packing (hγ : LocallyLipschitz γ) (hact : ZeroChordAction γ)
    (hp : Function.Periodic γ 1) (hi : InjOn γ (Ico 0 1)) (hs : 0 < s)
    {r : 𝕋 × 𝕋 → ℝ} (hr : Continuous r) (hswap : ∀ p, r p.swap = r p)
    (hdiag : ∀ a, r (a,a) = 0) (hbig : ∃ p, s < r p)
    (hlevel : {p | r p = s} ⊆ {p | ‖torusChord γ p‖ = s})
    (hpack : FinePacking {p // r p = s}) : Rectangle γ s := by
  by_contra h
  obtain ⟨p, hl, hreflect⟩ :=
    Separator.stable_level_loop hr hswap hdiag hs hbig hpack
  obtain ⟨H, hH⟩ := exists_height hγ.continuous hp
  obtain ⟨hj, h0, harea, hw⟩ :=
    torus_loop_area hγ hact hp hi hs hH h hl.lip hl.closed hl.simple
      (fun t => hlevel (hl.level t))
  -- The two ends of the arc point in opposite directions. Reversing it
  -- changes the winding by an odd number, whereas both windings are ±1.
  have noarc (a b : ℝ) (ha : 0 ≤ a) (hab : a < b) (hb : b ≤ 1)
      (he : p a = (p b).swap) : False := by
    obtain ⟨q, hq, hout, hin⟩ := hreflect a b ha hab hb he
    obtain ⟨_, _, _, hw'⟩ :=
      torus_loop_area hγ hact hp hi hs hH h hq.lip hq.closed hq.simple
        (fun t => hlevel (hq.level t))
    apply winding_parity (f := torusPlot H γ ∘ p) (g := torusPlot H γ ∘ q) hw hw' ha hab hb
    · intro t ht
      exact congrArg (torusPlot H γ) (hout t (ht.imp (fun h' => h'.2) (fun h' => h'.1)))
    · intro t ht
      simp only [Function.comp_apply, hin t ht]
      obtain ⟨hV, hR⟩ := torusEnds_mem_range γ (p (a+b-t))
      exact record_swap_ratio (hH _ hV _ hR) (hH _ hR _ hV)
  -- The whole swapped loop therefore gives a second disjoint Jordan
  -- curve of the same area enclosing the same point.
  have hl' := hl.swap hswap
  obtain ⟨hj', h0', harea', _⟩ :=
    torus_loop_area hγ hact hp hi hs hH h hl'.lip hl'.closed hl'.simple
      (fun t => hlevel (hl'.level t))
  refine area_ne_of_disjoint hj hj' (disjoint_left.mpr ?_) h0 h0' (harea.trans harea'.symm)
  rintro _ ⟨a, ha, rfl⟩ ⟨b, hb, he⟩
  have heq : p a = (p b).swap :=
    torus_plot_injective hi hs hH h (hlevel (hl.level a)) (hlevel (hl'.level b)) he.symm
  rcases lt_trichotomy a b with hab | rfl | hba
  · exact noarc a b ha.1 hab hb.2 heq
  · have hz := hl.level a
    have hdiag' : (p a).1 = (p a).2 := congrArg Prod.fst heq
    have he' : p a = ((p a).2, (p a).2) := Prod.ext hdiag' rfl
    rw [he'] at hz
    exact hs.ne ((hdiag _).symm.trans hz)
  · exact noarc b a hb.1 hba ha.2 (congrArg Prod.swap heq.symm)

/-- Specialize the loop criterion to the full chord level. -/
theorem rectangle_of_chord_packing (hγ : LocallyLipschitz γ) (hact : ZeroChordAction γ)
    (hp : Function.Periodic γ 1)
    (hi : InjOn γ (Ico 0 1)) (hs : 0 < s) (hD : s < Metric.diam (range γ))
    (hpack : FinePacking {p // ‖torusChord γ p‖ = s}) : Rectangle γ s := by
  refine rectangle_of_packing hγ hact hp hi hs (torusChord_continuous hγ.continuous hp).norm
    ?_ ?_ (larger_chord hp hD) Subset.rfl hpack
  · intro p
    simp only [torusChord_swap, norm_neg]
  · intro a
    simp only [torusChord_diag, norm_zero]

/-- Every positive length strictly below the diameter occurs as a
rectangle side on a regular simple closed C² plane curve. -/
theorem smooth_prescribed_side : SmoothPrescribedSide := by
  intro γ hγ hv hp hi s hs hD
  have hγ₁ : ContDiff ℝ 1 γ := hγ.of_le (by decide)
  have hact : ZeroChordAction γ := by
    intro a b ha hb n ha1 hb1
    exact chord_action_lip hγ₁ hp ha hb ha1 hb1
  apply rectangle_of_chord_packing hγ₁.locallyLipschitz hact hp hi hs hD
  apply LinearPacking.fine
  apply level_packing hγ hv hs (fun p => ‖torusChord γ p‖)
  intro a b
  simp only [torusChord, torusEnds_coe hp, rho]

end L292

/-- info: 'L292.smooth_prescribed_side' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.smooth_prescribed_side
