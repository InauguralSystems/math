import L292.LiftChain
import Mathlib.Data.Finset.Sort

/-! # Packing a set together with its endpoint swap (§7) -/

noncomputable section

open Set

namespace L292

local notation "𝕋" => UnitAddCircle

/-- Retain the indices of a separated sequence that land in P, in increasing order. -/
private theorem packing_subsequence {P : Set (𝕋 × 𝕋)} {δ B : ℝ}
    (hB : 0 ≤ B) (hpack : ∀ (m : ℕ) (y : ℕ → P),
      (∀ i j : ℕ, i < j → j < m → δ < dist (y i) (y j)) → m * δ ≤ B)
    {n : ℕ} (x : ℕ → 𝕋 × 𝕋)
    (hsep : ∀ i j : ℕ, i < j → j < n → δ < dist (x i) (x j))
    (S : Finset ℕ) (hs : ∀ i ∈ S, i < n ∧ x i ∈ P) :
    S.card * δ ≤ B := by
  by_cases h : S.Nonempty
  · obtain ⟨k, hk⟩ := h
    let e := S.orderEmbOfFin rfl
    have he (i : Fin S.card) := hs (e i) (S.orderEmbOfFin_mem rfl i)
    let y : ℕ → P := fun i => if hi : i < S.card then
      ⟨x (e ⟨i, hi⟩), (he ⟨i, hi⟩).2⟩ else ⟨x k, (hs k hk).2⟩
    apply hpack _ y
    intro i j hij hj
    have hi := hij.trans hj
    simp only [y, dite_eq_left hi, dite_eq_left hj]
    exact hsep _ _ (e.strictMono (show (⟨i, hi⟩ : Fin S.card) < ⟨j, hj⟩ from hij))
      (he ⟨j, hj⟩).1
  · simpa [Finset.not_nonempty_iff_eq_empty.mp h] using hB

/-- A subset of the union of P and its swap has a packing bound of twice
the original constant, at exactly the same good scales. -/
theorem swap_finePacking {P Q : Set (𝕋 × 𝕋)} (hp : FinePacking P)
    (hsub : Q ⊆ P ∪ Prod.swap ⁻¹' P) : FinePacking Q := by
  classical
  obtain ⟨B, hB, h⟩ := hp
  refine ⟨B + B, add_nonneg hB hB, fun ε he => ?_⟩
  obtain ⟨δ, hδ, hδε, hpack⟩ := h ε he
  refine ⟨δ, hδ, hδε, fun n x hsep => ?_⟩
  let memP := fun i => (x i).val ∈ P
  let s := (Finset.range n).filter memP
  let t := (Finset.range n).filter (fun i => ¬memP i)
  have hs : s.card * δ ≤ B := by
    apply packing_subsequence hB hpack (fun i => (x i).val) hsep
    intro i hi
    obtain ⟨hni, hi'⟩ := Finset.mem_filter.mp hi
    exact ⟨Finset.mem_range.mp hni, hi'⟩
  have ht : t.card * δ ≤ B := by
    refine packing_subsequence (n := n) hB hpack (fun i => (x i).val.swap) ?_ t ?_
    · intro i j hij hj
      rw [Prod.dist_eq, max_comm]
      exact hsep i j hij hj
    · intro i hi
      obtain ⟨hni, hi'⟩ := Finset.mem_filter.mp hi
      exact ⟨Finset.mem_range.mp hni, (hsub (x i).property).resolve_left hi'⟩
  have hcard : s.card + t.card = n :=
    (Finset.card_filter_add_card_filter_not memP).trans (Finset.card_range n)
  rw [← hcard, Nat.cast_add, add_mul]
  exact add_le_add hs ht

end L292
