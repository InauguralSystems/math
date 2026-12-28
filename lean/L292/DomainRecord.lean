import L292.LocalDomainStatement
import L292.GridDirection
import L292.RecordLipschitz
import L292.ChordNull
import L292.MinimalSeparator
import Mathlib.Topology.Algebra.Module.LocallyConvex

/-! # Passing from the local record to the planar area computation

We use the same radial representation as in the smooth proof. The
only injectivity needed of this map is on the chosen compact set.
-/

noncomputable section
open Set MeasureTheory
open scoped NNReal
namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

def plot (H : ℝ) (γ : ℝ → ℂ) (p : T) : ℂ :=
  record H (torusEnds γ p).1 (torusEnds γ p).2

variable {γ : ℝ → ℂ} {L : ℝ≥0} {s H : ℝ} {K U : Set T}

theorem plot_continuous (H : ℝ) (hc : Continuous γ) (hp : Function.Periodic γ 1) :
    Continuous (plot H γ) := by
  have h := torusEnds_continuous hc hp
  exact (continuous_const.add (((h.fst.add h.snd).div_const 2).inner
    (h.snd.sub h.fst))).sqrt.smul (h.snd.sub h.fst)

theorem plane_plot (H : ℝ) (hp : Function.Periodic γ 1) :
    plane (plot H γ) = fun p => record H (γ p.1) (γ p.2) := by
  funext p
  simp only [plane, plot, point, torusEnds_coe hp]

theorem plot_injective (hs : 0 < s)
    (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (hK : K ⊆ {p | ‖torusChord γ p‖ = s}) (hi : InjOn (chordRecord γ) K) :
    InjOn (plot H γ) K := by
  intro p hp q hq he
  apply hi hp hq
  let c (p : T) := H + (chordRecord γ p).2
  have hc (p : T) : 0 < c p := by
    obtain ⟨hV,hR⟩ := torusEnds_mem_range γ p
    exact hH _ hV _ hR
  change Real.sqrt (c p) • torusChord γ p = Real.sqrt (c q) • torusChord γ q at he
  have h := congrArg norm he
  have h₁ : ‖torusChord γ p‖ = s := hK hp
  have h₂ : ‖torusChord γ q‖ = s := hK hq
  simp only [norm_smul, Real.norm_eq_abs, abs_of_nonneg (Real.sqrt_nonneg _), h₁, h₂] at h
  have eq := mul_right_cancel₀ hs.ne' h
  rw [← eq] at he
  exact Prod.ext (smul_right_injective ℂ (Real.sqrt_pos.mpr (hc p)).ne' he)
    (add_left_cancel ((Real.sqrt_inj (hc p).le (hc q).le).mp eq))

theorem plot_ne_zero (hi : InjOn γ (Ico 0 1))
    (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (p : T) (hp : p ∈ (diagonal 𝕋)ᶜ) : plot H γ p ≠ 0 := by
  obtain ⟨hV,hR⟩ := torusEnds_mem_range γ p
  refine smul_ne_zero (Real.sqrt_pos.mpr (hH _ hV _ hR)).ne' (sub_ne_zero.mpr ?_)
  intro he
  have h : torusEnds γ p = torusEnds γ (p.1,p.1) := Prod.ext rfl he
  have e := torusEnds_injective hi h
  exact hp (mem_diagonal_iff.mpr (congrArg Prod.snd e).symm)

theorem plot_swap
    (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V))
    (p : T) : ∃ t : ℝ, 0 < t ∧ plot H γ p.swap = -(t : ℂ) * plot H γ p := by
  obtain ⟨hV,hR⟩ := torusEnds_mem_range γ p
  let r (V R : ℂ) := Real.sqrt (H + inner ℝ ((V+R)/2) (R-V))
  let V := (torusEnds γ p).1
  let R := (torusEnds γ p).2
  have hc : 0 < r V R := Real.sqrt_pos.mpr (hH _ hV _ hR)
  refine ⟨r R V / r V R, div_pos (Real.sqrt_pos.mpr (hH _ hR _ hV)) hc, ?_⟩
  change r R V • (V-R) = -((r R V / r V R : ℝ) : ℂ) * (r V R • (R-V))
  rw [neg_mul, ← Complex.real_smul, smul_smul, div_mul_cancel₀ _ hc.ne', ← smul_neg, neg_sub]

theorem plot_image_null (hl : LipschitzWith L (plane (plot H γ)))
    (hnull : volume {p : ℝ × ℝ | point p.1 p.2 ∈ K} = 0) :
    volume (plot H γ '' K) = 0 := by
  refine measure_mono_null ?_ (image_null hl hnull)
  rintro _ ⟨⟨a,b⟩,hp,rfl⟩
  obtain ⟨x,_,rfl⟩ := AddCircle.eq_coe_Ico a
  obtain ⟨y,_,rfl⟩ := AddCircle.eq_coe_Ico b
  exact ⟨(x,y),hp,rfl⟩

theorem nonpolar_data (hk : IsClosed K) (hd : Disjoint K (diagonal 𝕋))
    (hu : Nonpolar K U) : IsOpen U ∧ U.Nonempty ∧ frontier U ⊆ K ∧ Disjoint U K ∧
      Disjoint (closure U ∪ K) (diagonal 𝕋) := by
  have : LocallyPathConnectedSpace 𝕋 :=
    (QuotientAddGroup.isQuotientMap_mk _).locallyPathConnectedSpace
  obtain ⟨⟨x,hx,rfl⟩,hnd⟩ := hu
  have hf := complementary_frontier hk x
  refine ⟨hk.isOpen_compl.connectedComponentIn, ⟨x,mem_connectedComponentIn hx⟩, hf,
    disjoint_left.mpr (connectedComponentIn_subset _ _), disjoint_union_left.mpr ⟨?_, hd⟩⟩
  rw [disjoint_left]
  intro p hp hdiag
  by_cases hm : p ∈ connectedComponentIn Kᶜ x
  · exact disjoint_left.mp hnd hm hdiag
  · exact disjoint_left.mp hd (hf ⟨hp,fun h => hm (interior_subset h)⟩) hdiag

end L292.Grid
