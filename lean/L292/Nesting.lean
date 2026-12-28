import Isoperimetric.Jordan

/-!
# The nesting argument in L292, §2

Disjoint Jordan traces around a common point cannot enclose equal areas.
The separation and frontier results come from the Jordan theorem used by
`Isoperimetric.Jordan`.
-/

open Set Isoperimetric MeasureTheory

namespace L292

variable {f g : ℝ → Plane}

/-- A connected set that avoids the trace and meets the interior stays inside. -/
private theorem stays_inside (hf : RectifiableJordan f) {s : Set Plane}
    (hc : IsPreconnected s) (hd : Disjoint s (trace f))
    (hi : (s ∩ enclosed f).Nonempty) : s ⊆ enclosed f := by
  apply hc.subset_of_closure_inter_subset hf.isOpen_enclosed hi
  rintro x ⟨hx, hs⟩
  rw [closure_eq_self_union_frontier, hf.frontier_enclosed] at hx
  exact hx.resolve_right (disjoint_left.mp hd hs)

/-- If a point of the second trace is outside the first interior, the first
interior lies in the second and the difference contains a nonempty open set. -/
private theorem area_lt_of_outer_point (hf : RectifiableJordan f) (hg : RectifiableJordan g)
    (hd : Disjoint (trace f) (trace g)) (hi : (enclosed f ∩ enclosed g).Nonempty)
    {p : Plane} (hp : p ∈ trace g) (ho : p ∉ enclosed f) : area f < area g := by
  have hd' : Disjoint (enclosed f) (trace g) := by
    refine disjoint_left.mpr fun x hx hxg => ho ?_
    exact stays_inside hf (isPreconnected_Icc.image g hg.continuousOn) hd.symm
      ⟨x, hxg, hx⟩ hp
  have hsub := stays_inside hg hf.isConnected_enclosed.isPreconnected hd' hi
  have hout : p ∈ (closure (enclosed f))ᶜ := by
    rw [closure_eq_self_union_frontier, hf.frontier_enclosed]
    exact fun h => ho (h.resolve_right (disjoint_left.mp hd.symm hp))
  have hcl : p ∈ closure (enclosed g) := by
    rw [closure_eq_self_union_frontier, hg.frontier_enclosed]
    exact Or.inr hp
  have hpos : 0 < volume ((closure (enclosed f))ᶜ ∩ enclosed g) :=
    (isClosed_closure.isOpen_compl.inter hg.isOpen_enclosed).measure_pos volume
      (mem_closure_iff.mp hcl _ isClosed_closure.isOpen_compl hout)
  have hdiff : 0 < volume (enclosed g \ enclosed f) :=
    hpos.trans_le (measure_mono fun _ h => ⟨h.2, fun hx => h.1 (subset_closure hx)⟩)
  rw [measure_sdiff hsub hf.measurableSet_enclosed.nullMeasurableSet
    hf.volume_enclosed_ne_top] at hdiff
  exact (ENNReal.toReal_lt_toReal hf.volume_enclosed_ne_top
    hg.volume_enclosed_ne_top).mpr (tsub_pos_iff_lt.mp hdiff)

/-- Two disjoint rectifiable Jordan loops enclosing the origin have different
areas. A frontier point of the union picks the outer loop. -/
theorem area_ne_of_disjoint (hf : RectifiableJordan f) (hg : RectifiableJordan g)
    (hd : Disjoint (trace f) (trace g)) (hf0 : (0 : Plane) ∈ enclosed f)
    (hg0 : (0 : Plane) ∈ enclosed g) : area f ≠ area g := by
  have hne : enclosed f ∪ enclosed g ≠ univ := by
    intro he
    apply NormedSpace.unbounded_univ ℝ Plane
    rw [← he]
    exact hf.isBounded_enclosed.union hg.isBounded_enclosed
  obtain ⟨p, hp⟩ := nonempty_frontier_iff.mpr ⟨⟨0, Or.inl hf0⟩, hne⟩
  rw [(hf.isOpen_enclosed.union hg.isOpen_enclosed).frontier_eq, closure_union] at hp
  rcases hp with ⟨h | h, ho⟩
  · rw [closure_eq_self_union_frontier, hf.frontier_enclosed] at h
    exact (area_lt_of_outer_point hg hf hd.symm ⟨0, hg0, hf0⟩
      (h.resolve_left fun hx => ho (Or.inl hx)) (fun hx => ho (Or.inr hx))).ne'
  · rw [closure_eq_self_union_frontier, hg.frontier_enclosed] at h
    exact (area_lt_of_outer_point hf hg hd ⟨0, hf0, hg0⟩
      (h.resolve_left fun hx => ho (Or.inr hx)) (fun hx => ho (Or.inl hx))).ne

end L292
