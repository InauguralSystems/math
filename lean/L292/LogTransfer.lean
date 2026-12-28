import L292.LogPoles
import L292.LogSpan

/-! # At most one nonpolar region after a change of coordinates

Suppose an angular class A and one additional class B generate all maps
on a compact set. A planar embedding F which preserves the angular
class up to a nonzero power leaves room for at most one nonpolar hole.
-/

open Set

namespace L292.LogSpan

variable {X : Type*} [TopologicalSpace X] {K : Set X}
  {A B F f g : X → ℂ} {a b : ℂ} {d m n p q : ℤ}

private theorem remove_angle (ha : ∀ x ∈ K, A x ≠ 0)
    (hF : HasLog K (fun x => F x / A x ^ d))
    (hf : HasLog K (fun x => f x / A x ^ m)) :
    HasLog K (fun x => f x ^ d / F x ^ m) := by
  apply ((hf.zpow d).div (hF.zpow m)).congr
  intro x hx
  dsimp only
  rw [div_zpow, div_zpow, ← zpow_mul, ← zpow_mul, mul_comm d m,
    div_div_div_cancel_right₀ (zpow_ne_zero _ (ha x hx))]

private theorem remove_second (ha : ∀ x ∈ K, A x ≠ 0) (hb : ∀ x ∈ K, B x ≠ 0)
    (hf : HasLog K (fun x => f x / (A x ^ m * B x ^ n)))
    (hg : HasLog K (fun x => g x / (A x ^ p * B x ^ q))) :
    HasLog K (fun x => (f x ^ q / g x ^ n) / A x ^ (m*q - p*n)) := by
  apply ((hf.zpow q).div (hg.zpow n)).congr
  intro x hx
  dsimp only
  rw [div_zpow, div_zpow, div_div_div_comm, mul_zpow, mul_zpow, ← zpow_mul, ← zpow_mul,
    ← zpow_mul, ← zpow_mul, mul_comm q n, mul_div_mul_right _ _ (zpow_ne_zero _ (hb x hx)),
    zpow_sub₀ (ha x hx)]

private theorem outside_closure {T : Set ℂ} (ht : IsCompact T)
    (hb : b ∉ T) (hU : b ∉ connectedComponentIn Tᶜ a) :
    b ∉ closure (connectedComponentIn Tᶜ a) := by
  intro h
  exact hb (complementary_frontier ht.isClosed a
    (by rw [ht.isClosed.isOpen_compl.connectedComponentIn.frontier_eq]; exact ⟨h,hU⟩))

/-- Any relation between directions from a, b and the origin has
zero coefficient at a if a lies in a different bounded component. -/
private theorem independent [Nonempty X] (hk : IsCompact K)
    (hc : ContinuousOn F K) (hi : InjOn F K) (h0 : 0 ∉ F '' K)
    (ha : a ∉ F '' K) (hb : b ∉ F '' K)
    (hU : Bornology.IsBounded (connectedComponentIn (F '' K)ᶜ a))
    (hZ : 0 ∉ connectedComponentIn (F '' K)ᶜ a)
    (hB : b ∉ connectedComponentIn (F '' K)ᶜ a)
    (h : HasLog K (fun x => (F x - a) ^ m / ((F x - b) ^ n * F x ^ p))) :
    m = 0 := by
  let U := connectedComponentIn (F '' K)ᶜ a
  have ht := hk.image_of_continuousOn hc
  have nz (z) (hz : z ∈ closure U) : z ≠ 0 :=
    fun e => outside_closure ht h0 hZ (e ▸ hz)
  have nb (z) (hz : z ∈ closure U) : z-b ≠ 0 :=
    sub_ne_zero.mpr (fun e => outside_closure ht hb hB (e ▸ hz))
  let g (z : ℂ) := (z-b)^n * z^p
  have cg : ContinuousOn g (closure U) :=
    (((continuous_id'.sub continuous_const).continuousOn).zpow₀ n
      (fun z hz => .inl (nb z hz))).mul (continuous_id'.continuousOn.zpow₀ p
        (fun z hz => .inl (nz z hz)))
  have ng (z) (hz : z ∈ closure U) : g z ≠ 0 :=
    mul_ne_zero (zpow_ne_zero _ (nb z hz)) (zpow_ne_zero _ (nz z hz))
  refine pole_exponent_zero ht ha hU (cg.inv₀ ng)
    (fun z hz => inv_ne_zero (ng z hz)) (descend hk hc hi ?_)
  simpa only [Pi.inv_apply, g, div_eq_mul_inv] using h

/-- Values avoiding the image have a bounded component separate from
zero, or their classes are trivial or angular. -/
private def Hole (T : Set ℂ) (a : ℂ) : Prop :=
  a ∉ T ∧ Bornology.IsBounded (connectedComponentIn Tᶜ a) ∧
    0 ∉ connectedComponentIn Tᶜ a

private theorem same_hole [Nonempty X] (hk : IsCompact K)
    (hc : ContinuousOn F K) (hi : InjOn F K) (h0 : 0 ∉ F '' K)
    (ha : ∀ x ∈ K, A x ≠ 0) (hb : ∀ x ∈ K, B x ≠ 0)
    (hd : d ≠ 0) (hF : HasLog K (fun x => F x / A x ^ d))
    (hspan : ∀ z ∉ F '' K, Span K A B (fun x => F x - z))
    (hu : Hole (F '' K) a) (hv : Hole (F '' K) b) :
    b ∈ connectedComponentIn (F '' K)ᶜ a := by
  by_contra hno
  obtain ⟨m,n,hm⟩ := hspan a hu.1
  obtain ⟨p,q,hp⟩ := hspan b hv.1
  have hrel := remove_angle ha hF (remove_second ha hb hm hp)
  have e : q*d = 0 := by
    refine independent (n := n*d) (p := m*q - p*n) hk hc hi h0 hu.1 hv.1 hu.2.1 hu.2.2 hno ?_
    simpa only [div_zpow, ← zpow_mul, div_div] using hrel
  obtain rfl := (mul_eq_zero.mp e).resolve_right hd
  have hp' : HasLog K (fun x => (F x - b) / A x ^ p) := by simpa using hp
  apply hd
  refine independent (b := 0) (n := 0) (p := p) hk hc hi h0 hv.1 h0 hv.2.1 hv.2.2 hv.2.2 ?_
  simpa only [zpow_zero, one_mul] using remove_angle ha hF hp'

/-- The conclusion also allows the case of no extra region, by using
zero as a redundant second pole. -/
theorem transfer [Nonempty X] (hk : IsCompact K)
    (hc : ContinuousOn F K) (hi : InjOn F K) (h0 : ∀ x ∈ K, F x ≠ 0)
    (ha : ∀ x ∈ K, A x ≠ 0) (hb : ∀ x ∈ K, B x ≠ 0)
    (hd : d ≠ 0) (hF : HasLog K (fun x => F x / A x ^ d))
    (hspan : ∀ z ∉ F '' K, Span K A B (fun x => F x - z)) :
    ∃ y ∉ F '' K, (∀ z ∉ F '' K, HasLog K (fun x => F x - z) ∨
      HasLog K (fun x => (F x - z) / F x) ∨ HasLog K (fun x => (F x - z) / (F x - y))) ∧
      ∀ f : X → ℂ, ContinuousOn f K → (∀ x ∈ K, f x ≠ 0) →
        ∃ m n : ℤ, HasLog K (fun x => f x / (F x ^ m * (F x - y) ^ n)) := by
  have hz : 0 ∉ F '' K := by rintro ⟨x,hx,he⟩; exact h0 x hx he
  have ht := hk.image_of_continuousOn hc
  have pick : ∃ y ∉ F '' K, ∀ z, Hole (F '' K) z → z ∈ connectedComponentIn (F '' K)ᶜ y := by
    by_cases h : ∃ y, Hole (F '' K) y
    · obtain ⟨y,hy⟩ := h
      exact ⟨y, hy.1, fun _ h => same_hole hk hc hi hz ha hb hd hF hspan hy h⟩
    · exact ⟨0, hz, fun z hu => (h ⟨z,hu⟩).elim⟩
  obtain ⟨y, hy, hsel⟩ := pick
  have gen (z) (h : z ∉ F '' K) : HasLog K (fun x => F x - z) ∨
      HasLog K (fun x => (F x - z) / F x) ∨
      HasLog K (fun x => (F x - z) / (F x - y)) := by
    by_cases hbd : Bornology.IsBounded (connectedComponentIn (F '' K)ᶜ z)
    · by_cases hmem : 0 ∈ connectedComponentIn (F '' K)ᶜ z
      · right; left
        have hm : z ∈ connectedComponentIn (F '' K)ᶜ 0 := by
          rw [← connectedComponentIn_eq hmem]
          exact mem_connectedComponentIn h
        simpa only [Function.comp_def, sub_zero] using
          (direction_ratio_log ht hm).comp hc (mapsTo_image _ _)
      · exact Or.inr (Or.inr ((direction_ratio_log ht (hsel z ⟨h,hbd,hmem⟩)).comp hc
          (mapsTo_image _ _)))
    · exact Or.inl ((unbounded_direction_log ht h hbd).comp hc (mapsTo_image _ _))
  refine ⟨y, hy, gen, fun f hf hn => span_all hk hc hi h0
    (B := fun x => F x - y) (fun x hx => sub_ne_zero.mpr
      (fun e => hy ⟨x,hx,e⟩)) ?_ hf hn⟩
  intro z h
  rcases gen z h with h | h | h
  · exact Span.of_log h
  · exact Span.of_left h
  · exact Span.of_right h

end L292.LogSpan
