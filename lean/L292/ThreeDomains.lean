import L292.CylinderBoundary
import L292.MinimalSeparator

/-! # The three domains of §6

On the torus the ends of the cylinder join along the diagonal. The
component V containing the diagonal represents the union of the polar
domains A and B. Only their common role in separating the chosen chord
from the diagonal matters, even if A and B already coincide.
-/

open Set

namespace L292

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

/-- The frontier relations used in the isolated-visit and grid arguments. -/
structure ThreeDomains (K U V O : Set T) : Prop where
  closed : IsClosed K
  openU : IsOpen U
  openV : IsOpen V
  openO : IsOpen O
  connU : IsConnected U
  connV : IsConnected V
  connO : IsConnected O
  disjUV : Disjoint U V
  disjUO : Disjoint U O
  disjVO : Disjoint V O
  frontU : frontier U = K
  frontV : frontier V = K
  frontO : frontier O ⊆ K
  disjOK : Disjoint O K

theorem ThreeDomains.swap {K U V O : Set T} (h : ThreeDomains K U V O) :
    ThreeDomains (Prod.swap ⁻¹' K) (Prod.swap ⁻¹' U) (Prod.swap ⁻¹' V) (Prod.swap ⁻¹' O) := by
  let e := Homeomorph.prodComm 𝕋 𝕋
  exact ⟨h.closed.preimage e.continuous, h.openU.preimage e.continuous,
    h.openV.preimage e.continuous, h.openO.preimage e.continuous,
    e.isConnected_preimage.mpr h.connU, e.isConnected_preimage.mpr h.connV,
    e.isConnected_preimage.mpr h.connO, h.disjUV.preimage e, h.disjUO.preimage e,
    h.disjVO.preimage e, (e.preimage_frontier U).symm.trans (congrArg (preimage e) h.frontU),
    (e.preimage_frontier V).symm.trans (congrArg (preimage e) h.frontV),
    (e.preimage_frontier O).symm.subset.trans (preimage_mono h.frontO), h.disjOK.preimage e⟩

private theorem separate_components {F : Set T} {x y : T}
    (h : connectedComponentIn F x ≠ connectedComponentIn F y) :
    Disjoint (connectedComponentIn F x) (connectedComponentIn F y) :=
  disjoint_left.mpr fun _ hx hy =>
    h ((connectedComponentIn_eq hx).trans (connectedComponentIn_eq hy).symm)

private theorem diagonal_preconnected : IsPreconnected (diagonal 𝕋) := by
  have he : diagonal 𝕋 = range (fun x : 𝕋 => (x,x)) := by
    ext ⟨x,y⟩
    constructor
    · intro h
      exact ⟨x, Prod.ext rfl (mem_diagonal_iff.mp h)⟩
    · rintro ⟨a, ha⟩
      exact ha ▸ (show (a,a) ∈ diagonal 𝕋 from rfl)
  rw [he]
  exact isPreconnected_range (continuous_id.prodMk continuous_id)

/-- A minimal separator K has both full frontiers. The domain hypothesis
supplies O, and the lift argument gives connectedness of its frontier. -/
theorem exists_three_domains {F : Set T} (hf : IsClosed F)
    (hd : Disjoint F (diagonal 𝕋)) {x : T} (hx : x ∉ F)
    (hsep : ((0 : 𝕋), (0 : 𝕋)) ∉ connectedComponentIn Fᶜ x)
    (hdom : ∀ K : Set T, IsCompact K → K ⊆ F → ¬ ∃! U, Nonpolar K U) :
    ∃ K U V O : Set T, K ⊆ F ∧ ThreeDomains K U V O ∧
      Disjoint (closure O) (diagonal 𝕋) ∧ IsConnected (frontier O) := by
  have : LocallyPathConnectedSpace 𝕋 :=
    (QuotientAddGroup.isQuotientMap_mk _).locallyPathConnectedSpace
  let y : T := (0,0)
  have hy : y ∉ F := fun hm => disjoint_left.mp hd hm rfl
  obtain ⟨K, hKF, hk, hn, fu, fv⟩ := minimal_separator hf hx hy hsep
  let U := connectedComponentIn Kᶜ x
  let V := connectedComponentIn Kᶜ y
  have mx : x ∈ Kᶜ := fun h => hx (hKF h)
  have my : y ∈ Kᶜ := fun h => hy (hKF h)
  have duv : Disjoint U V := separate_components (fun he =>
    hn (he.symm ▸ mem_connectedComponentIn my))
  have diag : diagonal 𝕋 ⊆ V := diagonal_preconnected.subset_connectedComponentIn
    rfl (fun _ hz hkz => disjoint_left.mp hd (hKF hkz) hz)
  have npu : Nonpolar K U := ⟨⟨x, mx, rfl⟩, duv.mono_right diag⟩
  have extra : ∃ O, Nonpolar K O ∧ O ≠ U := by
    by_contra! hun
    exact hdom K hk.isCompact hKF ⟨U, npu, hun⟩
  obtain ⟨O, ⟨⟨z, mz, rfl⟩, dodiag⟩, hne⟩ := extra
  let O := connectedComponentIn Kᶜ z
  have dvo : Disjoint V O := separate_components (fun he =>
    disjoint_left.mp dodiag (he ▸ mem_connectedComponentIn my) rfl)
  have ho := hk.isOpen_compl
  have h : ThreeDomains K U V O :=
    ⟨hk, ho.connectedComponentIn, ho.connectedComponentIn, ho.connectedComponentIn,
      ⟨⟨x, mem_connectedComponentIn mx⟩, isPreconnected_connectedComponentIn⟩,
      ⟨⟨y, mem_connectedComponentIn my⟩, isPreconnected_connectedComponentIn⟩,
      ⟨⟨z, mem_connectedComponentIn mz⟩, isPreconnected_connectedComponentIn⟩,
      duv, separate_components (Ne.symm hne), dvo, fu, fv, complementary_frontier hk z,
      disjoint_left.mpr (connectedComponentIn_subset _ _)⟩
  have dO := (h.disjVO.symm.closure_left h.openV).mono_right diag
  exact ⟨K, U, V, O, hKF, h, dO, connected_extra_frontier h.connU h.connO h.openO h.disjUO
    ((duv.closure_left h.openV).mono_right diag) dO (h.frontO.trans h.frontU.symm.subset)⟩

end L292
