import L292.LiftChain
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.Tactic.FieldSimp

/-!
# Packing a connected set on the torus by counting grid cells (§7)

Translate both families of grid lines to avoid the exceptional slices.
There are at most four hits per index (two on each line). A hit belongs
to at most four cells, distinguished by the signs of the displacements
of the centers from the hit. Connectedness makes these cells a cover
unless a single cell already suffices.
-/

noncomputable section

open MeasureTheory Set Filter

namespace L292

local notation "𝕋" => UnitAddCircle

namespace Mesh

variable {N : ℕ} {P : Set (𝕋 × 𝕋)}

private def Good (P : Set (𝕋 × 𝕋)) (x : 𝕋) : Prop :=
  (∃ b c : 𝕋, ∀ y : 𝕋, (x, y) ∈ P → y = b ∨ y = c) ∧
  (∃ b c : 𝕋, ∀ y : 𝕋, (y, x) ∈ P → y = b ∨ y = c)

private def line (a : ℝ) (i : Fin N) : 𝕋 := ↑(a + (i.val : ℝ) / N)

private theorem translate (hN : 0 < N)
    (hg : ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1), Good P a) :
    ∃ a : ℝ, ∀ i : Fin N, Good P (line a i) := by
  have h : (0 : ℝ) < N := by exact_mod_cast hN
  have ha : ∀ᵐ a : ℝ ∂volume, ∀ i : Fin N,
      a + (i.val : ℝ) / N ∈ Ioo (0 : ℝ) 1 → Good P (line a i) := by
    refine ae_all_iff.mpr (fun i => ?_)
    exact (measurePreserving_add_right volume ((i.val : ℝ) / N)).quasiMeasurePreserving.ae
      ((ae_restrict_iff' measurableSet_Ioo).mp hg)
  let I := Ioo 0 (1 / (N : ℝ))
  have : (ae (volume.restrict I)).NeBot := by
    rw [ae_restrict_neBot, Real.volume_Ioo, sub_zero]
    exact (ENNReal.ofReal_pos.mpr (by positivity)).ne'
  obtain ⟨a, ⟨ha₀, ha₁⟩, hgood⟩ := ((ae_restrict_mem (μ := volume)
    (show MeasurableSet I from measurableSet_Ioo)).and (ae_restrict_of_ae ha)).exists
  refine ⟨a, fun i => hgood i ⟨by positivity, ?_⟩⟩
  have hi : (i.val : ℝ) + 1 ≤ N := by exact_mod_cast i.isLt
  change a < 1 / (N : ℝ) at ha₁
  field_simp at ha₁ ⊢
  linarith

private abbrev Hit (N : ℕ) := Fin N × Bool × Bool

private theorem hits {a : ℝ} (hg : ∀ i : Fin N, Good P (line a i)) :
    ∃ f : Hit N → 𝕋 × 𝕋, ∀ p ∈ P, ∀ i : Fin N,
      p.1 = line a i ∨ p.2 = line a i → ∃ j, f j = p := by
  choose b c hv using fun i => (hg i).1
  choose d e hh using fun i => (hg i).2
  refine ⟨fun (i, v, t) =>
    if v then (line a i, if t then b i else c i)
    else (if t then d i else e i, line a i), ?_⟩
  rintro ⟨x, y⟩ hp i (hx | hy)
  · change x = _ at hx
    subst x
    rcases hv i y hp with rfl | rfl
    · exact ⟨(i, true, true), rfl⟩
    · exact ⟨(i, true, false), rfl⟩
  · change y = _ at hy
    subst y
    rcases hh i x hp with rfl | rfl
    · exact ⟨(i, false, true), rfl⟩
    · exact ⟨(i, false, false), rfl⟩

/-- A signed shortest displacement, including a fixed choice at a tie. -/
private def offset (x y : 𝕋) : ℝ := (AddCircle.equivIco 1 (-(1/2)) (x - y)).val

private theorem coe_offset (x y : 𝕋) : (↑(offset x y) : 𝕋) = x - y :=
  AddCircle.coe_equivIco

private theorem abs_offset (x y : 𝕋) : |offset x y| = dist x y := by
  have ⟨hl, hu⟩ : offset x y ∈ Ico (-(1/2)) (-(1/2) + 1) :=
    (AddCircle.equivIco 1 (-(1/2)) (x - y)).property
  change offset x y < -(1/2) + 1 at hu
  rw [dist_eq_norm, ← coe_offset]
  exact ((AddCircle.norm_coe_eq_abs_iff 1 one_ne_zero).mpr
    (by rw [abs_one, abs_le]; exact ⟨hl, by linarith⟩)).symm

private def center (a : ℝ) (i : Fin N) : 𝕋 :=
  ↑(a + ((i.val : ℝ) + 1 / 2) / N)

private theorem near_center (hN : 0 < N) (a : ℝ) (x : 𝕋) :
    ∃ i : Fin N, dist x (center a i) ≤ (1 / (N : ℝ)) / 2 := by
  obtain ⟨t, ht, ht'⟩ := AddCircle.eq_coe_Ico (x - (a : 𝕋))
  have h : (0 : ℝ) < N := by exact_mod_cast hN
  have hn := mul_nonneg ht.1 h.le
  have hl := Nat.floor_le hn
  have hu := Nat.lt_floor_add_one (t * N)
  have hi : ⌊t * N⌋₊ < N :=
    (Nat.floor_lt hn).mpr (by simpa using mul_lt_mul_of_pos_right ht.2 h)
  refine ⟨⟨_, hi⟩, ?_⟩
  rw [← dist_sub_right _ _ (a : 𝕋), ← ht', center, AddCircle.coe_add, add_sub_cancel_left,
    dist_eq_norm, ← AddCircle.coe_sub]
  apply le_trans QuotientAddGroup.norm_mk_le_norm
  change ‖t - ((⌊t * N⌋₊ : ℝ) + 1 / 2) / N‖ ≤ _
  rw [Real.norm_eq_abs, abs_le]
  generalize ⌊t * N⌋₊ = k at hl hu ⊢
  constructor <;> field_simp <;> linarith

private theorem on_line (hN : 0 < N) {a : ℝ} {i : Fin N} {x : 𝕋}
    (hx : dist x (center a i) = (1 / (N : ℝ)) / 2) :
    ∃ j : Fin N, x = line a j := by
  have h : (0 : ℝ) < N := by exact_mod_cast hN
  rw [← abs_offset, abs_eq (by positivity)] at hx
  have he := (sub_eq_iff_eq_add.mp (coe_offset x (center a i)).symm)
  rw [center, ← AddCircle.coe_add] at he
  unfold center at hx
  rcases hx with hpos | hneg
  · rw [hpos, show 1 / (N : ℝ) / 2 + (a + (i.val + 1 / 2) / N) =
        a + ((i.val : ℝ) + 1) / N by ring] at he
    by_cases hi : i.val + 1 < N
    · refine ⟨⟨_, hi⟩, ?_⟩
      simpa only [line, Nat.cast_add, Nat.cast_one] using he
    · have hi' : (i.val : ℝ) + 1 = N := by exact_mod_cast (show i.val + 1 = N by omega)
      rw [hi', div_self h.ne', AddCircle.coe_add, AddCircle.coe_period, add_zero] at he
      refine ⟨⟨0, hN⟩, ?_⟩
      simpa [line] using he
  · rw [hneg, show -(1 / (N : ℝ) / 2) + (a + (i.val + 1 / 2) / N) =
        a + (i.val : ℝ) / N by ring] at he
    exact ⟨i, he⟩

/-- Distinct centers are at least one mesh width apart, also across the seam. -/
private theorem eq_center (hN : 0 < N) {a : ℝ} {i j : Fin N}
    (hd : dist (center a i) (center a j) < 1 / (N : ℝ)) :
    center a i = center a j := by
  have h : (0 : ℝ) < N := by exact_mod_cast hN
  let w := offset (center a i) (center a j)
  have hw : (w : 𝕋) = center a i - center a j := coe_offset _ _
  have hd' : |w| * N < 1 := (lt_div_iff₀ h).mp (by rwa [← abs_offset] at hd)
  unfold center at hw
  rw [← AddCircle.coe_sub, ← sub_eq_zero, ← AddCircle.coe_sub,
    AddCircle.coe_eq_zero_iff] at hw
  obtain ⟨k, hk⟩ := hw
  rw [zsmul_eq_mul, mul_one] at hk
  have he : w * N = ((k * N + i.val - j.val : ℤ) : ℝ) := by
    push_cast
    field_simp at hk
    linarith
  rw [← abs_of_pos h, ← abs_mul, he] at hd'
  have hz : |(k * N + i.val - j.val : ℤ)| < 1 := by exact_mod_cast hd'
  have : k * N + i.val - j.val = (0 : ℤ) := by rw [abs_lt] at hz; omega
  rw [this, Int.cast_zero] at he
  apply dist_eq_zero.mp
  rw [← abs_offset]
  exact abs_eq_zero.mpr ((mul_eq_zero.mp he).resolve_right h.ne')

private def side (x y : 𝕋) : Bool := decide (0 ≤ offset x y)

/-- On one side of a hit, there is at most one center of an incident interval. -/
private theorem unique_center (hN : 0 < N) {a : ℝ} {i j : Fin N} {r : 𝕋}
    (hi : dist (center a i) r ≤ (1 / (N : ℝ)) / 2)
    (hj : dist (center a j) r ≤ (1 / (N : ℝ)) / 2)
    (hs : side (center a i) r = side (center a j) r) : center a i = center a j := by
  apply eq_center hN
  rw [← dist_sub_right _ _ r, ← coe_offset, ← coe_offset, dist_eq_norm,
    ← AddCircle.coe_sub]
  apply lt_of_le_of_lt QuotientAddGroup.norm_mk_le_norm
  change ‖offset (center a i) r - offset (center a j) r‖ < _
  rw [Real.norm_eq_abs, abs_lt]
  rw [← abs_offset, abs_le] at hi hj
  have h : 0 < 1 / (N : ℝ) := by positivity
  by_cases hin : 0 ≤ offset (center a i) r
  · have hjn : 0 ≤ offset (center a j) r := by simpa [side, hin] using hs.symm
    constructor <;> linarith
  · have hjn : offset (center a j) r < 0 := by simpa [side, hin] using hs.symm
    constructor <;> linarith

private def grid (a : ℝ) (i : Fin N × Fin N) : 𝕋 × 𝕋 :=
  (center a i.1, center a i.2)

/-- A closed grid cell is a ball for the maximum metric. -/
private theorem cell_cover (hN : 0 < N) (hc : IsConnected P)
    {a : ℝ} (hg : ∀ i : Fin N, Good P (line a i)) :
    ∃ C : Set (𝕋 × 𝕋), C.Finite ∧ Nat.card C ≤ 16 * N ∧
      ∀ p ∈ P, ∃ q : C, dist p q.val ≤ (1 / (N : ℝ)) / 2 := by
  let d := (1 / (N : ℝ)) / 2
  let Q := range (grid (N := N) a)
  by_cases hsingle : ∃ q ∈ Q, ∀ p ∈ P, dist p q ≤ d
  · obtain ⟨q, _, hq⟩ := hsingle
    refine ⟨{q}, finite_singleton _, ?_, fun p hp => ⟨⟨q, rfl⟩, hq p hp⟩⟩
    rw [Nat.card_eq_fintype_card, Fintype.card_unique]
    omega
  let C := {q | q ∈ Q ∧ ∃ p ∈ P, dist p q ≤ d}
  have hcover : ∀ p ∈ P, ∃ q : C, dist p q.val ≤ d := by
    intro p hp
    obtain ⟨i, hi⟩ := near_center hN a p.1
    obtain ⟨j, hj⟩ := near_center hN a p.2
    have hd : dist p (grid a (i, j)) ≤ d := by
      rw [Prod.dist_eq]
      exact max_le hi hj
    exact ⟨⟨_, ⟨(i,j), rfl⟩, p, hp, hd⟩, hd⟩
  obtain ⟨f, hf⟩ := hits hg
  -- An occupied cell has a point of P on its perimeter.
  have hhit : ∀ q : C, ∃ k : Hit N, dist q.val (f k) ≤ d := by
    rintro ⟨q, hq, p, hp, hd⟩
    have hnot : ¬ ∀ z ∈ P, dist z q ≤ d := fun h => hsingle ⟨q, hq, h⟩
    push Not at hnot
    obtain ⟨z, hz, hz'⟩ := hnot
    obtain ⟨r, hr, hr'⟩ := hc.isPreconnected.intermediate_value hp hz
      (continuous_id.dist (continuous_const (y := q))).continuousOn
      (show d ∈ Icc (dist p q) (dist z q) from ⟨hd, hz'.le⟩)
    change dist r q = d at hr'
    suffices ∃ k, f k = r by
      obtain ⟨k, hk⟩ := this
      exact ⟨k, by change dist q (f k) ≤ d; rw [hk, dist_comm, hr']⟩
    obtain ⟨i, rfl⟩ := hq
    rw [Prod.dist_eq, max_eq_iff] at hr'
    rcases hr' with h | h
    · obtain ⟨j, hj⟩ := on_line (a := a) (i := i.1) hN h.1
      exact hf r hr j (.inl hj)
    · obtain ⟨j, hj⟩ := on_line (a := a) (i := i.2) hN h.1
      exact hf r hr j (.inr hj)
  choose hit hdist using hhit
  -- The hit and the two signs recover the center, hence the cell.
  let code (q : C) : Hit N × Bool × Bool :=
    (hit q, side q.val.1 (f (hit q)).1, side q.val.2 (f (hit q)).2)
  have inj : Function.Injective code := by
    rintro ⟨q, ⟨i, rfl⟩, hp⟩ ⟨r, ⟨j, rfl⟩, hr⟩ he
    have hi := hdist ⟨grid a i, ⟨i, rfl⟩, hp⟩
    have hj := hdist ⟨grid a j, ⟨j, rfl⟩, hr⟩
    simp only [code, Prod.mk.injEq] at he
    rw [he.1] at hi
    have hs := he.2
    rw [he.1] at hs
    rw [Prod.dist_eq, max_le_iff] at hi hj
    apply Subtype.ext
    exact Prod.ext (unique_center (a := a) (i := i.1) (j := j.1) hN hi.1 hj.1 hs.1)
      (unique_center (a := a) (i := i.2) (j := j.2) hN hi.2 hj.2 hs.2)
  refine ⟨C, Finite.of_injective code inj, (Nat.card_le_card_of_injective code inj).trans ?_,
    hcover⟩
  simp only [Hit, Nat.card_eq_fintype_card, Fintype.card_prod, Fintype.card_fin,
    Fintype.card_bool]
  omega

end Mesh

/-- Connectedness and at most two partners on almost every line give the
packing bound of §7, at the exact mesh sizes `1/N`. -/
theorem boundary_finePacking {P : Set (𝕋 × 𝕋)} (hc : IsConnected P)
    (hv : ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1),
      ∃ b c : 𝕋, ∀ y : 𝕋, ((a : 𝕋), y) ∈ P → y = b ∨ y = c)
    (hh : ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1),
      ∃ b c : 𝕋, ∀ y : 𝕋, (y, (a : 𝕋)) ∈ P → y = b ∨ y = c) :
    FinePacking P := by
  refine ⟨16, by norm_num, fun ε hε => ?_⟩
  obtain ⟨N, hN, hε'⟩ := ((eventually_gt_atTop (0 : ℕ)).and
    (tendsto_one_div_atTop_nhds_zero_nat.eventually_le_const hε)).exists
  obtain ⟨a, ha⟩ := Mesh.translate (P := P) hN (hv.and hh)
  obtain ⟨C, hC, hcard, hcover⟩ := Mesh.cell_cover hN hc ha
  refine ⟨1 / (N : ℝ), by positivity, hε', fun n x hsep => ?_⟩
  choose q hq using fun i : Fin n => hcover (x i).val (x i).property
  have hneq : ∀ i j : Fin n, i < j → q i ≠ q j := by
    intro i j hij he
    have hi := hq i
    rw [he] at hi
    have h := dist_triangle_right (x i).val (x j).val (q j).val
    apply not_le.mpr (hsep i j hij j.isLt)
    exact h.trans ((add_le_add hi (hq j)).trans (by linarith))
  have inj : Function.Injective q := by
    intro i j he
    exact le_antisymm (le_of_not_gt (fun h => hneq j i h he.symm))
      (le_of_not_gt (fun h => hneq i j h he))
  have : Finite C := hC
  have hn : n ≤ 16 * N := (Nat.card_fin n) ▸
    (Nat.card_le_card_of_injective q inj).trans hcard
  rw [← mul_div_assoc, mul_one, div_le_iff₀ (by positivity)]
  exact_mod_cast hn

end L292

/-- info: 'L292.boundary_finePacking' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.boundary_finePacking
