import Mathlib.Topology.Connected.LocallyPathConnected
import Mathlib.Order.Zorn

/-! # Minimal closed separators

Work in the ambient space, with the two sets to separate represented by
points. Compactness is needed only for the image of a joining path.
-/

open Set

namespace L292

variable {X : Type*} [TopologicalSpace X] [LocallyPathConnectedSpace X]
  {F : Set X} {x y : X}

theorem complementary_frontier (hF : IsClosed F) (x : X) :
    frontier (connectedComponentIn Fᶜ x) ⊆ F := by
  rw [hF.isOpen_compl.connectedComponentIn.frontier_eq]
  rintro z ⟨hz, hn⟩
  by_contra hout
  have hmem := mem_connectedComponentIn (show z ∈ Fᶜ from hout)
  obtain ⟨w, hwz, hwx⟩ := mem_closure_iff.mp hz _
    hF.isOpen_compl.connectedComponentIn hmem
  rw [connectedComponentIn_eq hwz, ← connectedComponentIn_eq hwx] at hmem
  exact hn hmem

private theorem separates_sInter [T2Space X] {c : Set (Set X)} (hc : c.Nonempty)
    (ht : IsChain (· ⊆ ·) c) (hf : ∀ K ∈ c, IsClosed K)
    (hx : x ∉ ⋂₀ c) (hy : ∀ K ∈ c, y ∉ connectedComponentIn Kᶜ x) :
    y ∉ connectedComponentIn (⋂₀ c)ᶜ x := by
  intro h
  have mx := mem_connectedComponentIn (show x ∈ (⋂₀ c)ᶜ from hx)
  have ho : IsOpen (connectedComponentIn (⋂₀ c)ᶜ x) :=
    (isClosed_sInter hf).isOpen_compl.connectedComponentIn
  obtain ⟨p, hp⟩ := (ho.isConnected_iff_isPathConnected.mp
    ⟨⟨x, mx⟩, isPreconnected_connectedComponentIn⟩).joinedIn x mx y h
  have : Nonempty c := hc.to_subtype
  have hdir : Directed (· ⊇ ·) (fun i : c => range p ∩ i.val) := by
    intro i j
    rcases ht.total i.property j.property with hij | hji
    · exact ⟨i, Subset.rfl, inter_subset_inter_right _ hij⟩
    · exact ⟨j, inter_subset_inter_right _ hji, Subset.rfl⟩
  have hmeet (i : c) : (range p ∩ i.val).Nonempty := by
    by_contra hn
    apply hy i.val i.property
    exact (isPreconnected_range p.continuous).subset_connectedComponentIn (F := i.valᶜ)
      ⟨0, p.source⟩ (fun z hz hi => hn ⟨z, hz, hi⟩) ⟨1, p.target⟩
  have hcomp := isCompact_range p.continuous
  obtain ⟨z, hz⟩ := IsCompact.nonempty_iInter_of_directed_nonempty_isCompact_isClosed
    _ hdir hmeet (fun i => hcomp.inter_right (hf _ i.property))
      (fun i => hcomp.isClosed.inter (hf _ i.property))
  obtain ⟨i, hi⟩ := hc
  obtain ⟨t, rfl⟩ := (mem_iInter.mp hz ⟨i, hi⟩).1
  exact connectedComponentIn_subset _ _ (hp t)
    (mem_sInter.mpr fun K hK => (mem_iInter.mp hz ⟨K, hK⟩).2)

/-- Each of the two distinguished complementary components has all of
the minimal separator as its frontier. -/
theorem minimal_separator [T2Space X] (hF : IsClosed F) (hx : x ∉ F) (hy : y ∉ F)
    (hsep : y ∉ connectedComponentIn Fᶜ x) :
    ∃ K ⊆ F, IsClosed K ∧ y ∉ connectedComponentIn Kᶜ x ∧
      frontier (connectedComponentIn Kᶜ x) = K ∧
      frontier (connectedComponentIn Kᶜ y) = K := by
  let S := {K : Set X | IsClosed K ∧ K ⊆ F ∧ y ∉ connectedComponentIn Kᶜ x}
  have chain (c : Set (Set X)) (hc : c ⊆ S) (ht : IsChain (· ⊆ ·) c) (hne : c.Nonempty) :
      ∃ lb ∈ S, ∀ K ∈ c, lb ⊆ K := by
    obtain ⟨i, hi⟩ := hne
    have hf : ∀ K ∈ c, IsClosed K := fun _ h => (hc h).1
    have hsub := (sInter_subset_of_mem hi).trans (hc hi).2.1
    exact ⟨⋂₀ c, ⟨isClosed_sInter hf, hsub, separates_sInter ⟨i, hi⟩ ht hf
      (fun h => hx (hsub h)) (fun _ h => (hc h).2.2)⟩, fun _ h => sInter_subset_of_mem h⟩
  obtain ⟨K, hKF, hm⟩ := zorn_superset_nonempty S chain F ⟨hF, Subset.rfl, hsep⟩
  obtain ⟨hk, _, hn⟩ := hm.prop
  have mx := mem_connectedComponentIn (show x ∈ Kᶜ from fun h => hx (hKF h))
  have my := mem_connectedComponentIn (show y ∈ Kᶜ from fun h => hy (hKF h))
  have bound (z : X) (hz : z = x ∨ z = y) :
      frontier (connectedComponentIn Kᶜ z) = K := by
    have hf := complementary_frontier hk z
    refine hm.eq_of_subset ⟨isClosed_frontier, hf.trans hKF, ?_⟩ hf
    let U := connectedComponentIn Kᶜ z
    have ho : IsOpen U := hk.isOpen_compl.connectedComponentIn
    intro h
    have hx' := mem_connectedComponentIn
      (show x ∈ (frontier U)ᶜ from fun h => hx (hKF (hf h)))
    have hu : (connectedComponentIn (frontier U)ᶜ x ∩ U).Nonempty := by
      rcases hz with rfl | rfl
      · exact ⟨_, hx', mx⟩
      · exact ⟨_, h, my⟩
    have sub := isPreconnected_connectedComponentIn.subset_of_closure_inter_subset ho hu
      (fun w hw => by
        by_contra hnw
        exact connectedComponentIn_subset _ _ hw.2 (ho.frontier_eq.symm ▸ ⟨hw.1, hnw⟩))
    rcases hz with rfl | rfl
    · exact hn (sub h)
    · exact hn (by rw [← connectedComponentIn_eq (sub hx')]; exact my)
  exact ⟨K, hKF, hk, hn, bound x (.inl rfl), bound y (.inr rfl)⟩

end L292
