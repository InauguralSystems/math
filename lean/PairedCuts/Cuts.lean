import Std

set_option autoImplicit false

/-!
Paired cuts, §§2 and 5. The logical step from reports along sequences
to uniform coverage. The geometric existence of those reports is an input.

S is the scale space, X and Y the two target spaces. In the intended
application small n r means 0 < r < 1/(n+1). Level n allows K = n+1,
e = 1/(n+1) and a fixed κ. Each report predicate must include m > 0
and require *one* assignment satisfying all its tests.
-/

namespace PairedCuts

variable {S X Y : Type}

/-- The two targets can be chosen independently. Each report depends only
on its own target. The choice of a successful report can depend on both. -/
theorem independent_iff (P : X → Prop) (Q : Y → Prop) :
    (∀ x y, P x ∨ Q y) ↔ (∀ x, P x) ∨ (∀ y, Q y) := by
  classical
  constructor
  · intro pair
    by_cases h : ∀ x, P x
    · exact Or.inl h
    · right
      intro y
      apply Classical.byContradiction
      intro hy
      exact h (fun x => (pair x y).resolve_right hy)
  · intro h x y
    exact h.imp (fun a => a x) (fun b => b y)

/-- A control on the integer grid in hundredths. The first report misses
[160,170], the second [120,130]. All common targets pass, but the pair
(165,125) fails. No realizability by a curve is asserted. -/
theorem synchronized_fails :
    let P := fun x : Nat => ¬ (160 ≤ x ∧ x ≤ 170)
    let Q := fun x : Nat => ¬ (120 ≤ x ∧ x ≤ 130)
    (∀ x, P x ∨ Q x) ∧ ¬ (∀ x, P x) ∧ ¬ (∀ y, Q y) := by
  dsimp
  refine ⟨?_, ?_, ?_⟩
  · intro x
    by_cases h : 160 ≤ x
    · exact Or.inr (fun gap => (by decide : ¬ (160 ≤ 130)) (Nat.le_trans h gap.2))
    · exact Or.inl (fun gap => h gap.1)
  · exact fun all => all 165 (by decide)
  · exact fun all => all 125 (by decide)

/-- Relaxing the search bounds preserves a successful report. -/
def Relaxes (report : S → X → Nat → Prop) : Prop :=
  ∀ r x i j, i ≤ j → report r x i → report r x j

/-- One bound works for every sufficiently small scale. The family may
vary with the scale, and the assignment may vary with the target. -/
def UniformCoverage (small : Nat → S → Prop)
    (L : S → X → Nat → Prop) (R : S → Y → Nat → Prop) : Prop :=
  ∃ k, ∀ r, small k r → (∀ x, L r x k) ∨ (∀ y, R r y k)

/-- For every sequence of independently chosen cuts, some fixed bound
works at arbitrarily late indices. Even the family need not be fixed. -/
def Recurs (small : Nat → S → Prop)
    (L : S → X → Nat → Prop) (R : S → Y → Nat → Prop) : Prop :=
  ∀ (s : Nat → S) (x : Nat → X) (y : Nat → Y),
    (∀ n, small n (s n)) →
    ∃ k, ∀ N, ∃ n, N ≤ n ∧ (L (s n) (x n) k ∨ R (s n) (y n) k)

variable {small : Nat → S → Prop} {L : S → X → Nat → Prop} {R : S → Y → Nat → Prop}

/-- Diagonal argument. No metric, convergence rate, compactness or
regularity of the success predicates is used in this implication. -/
theorem uniform_of_recurs (hl : Relaxes L) (hr : Relaxes R)
    (seq : Recurs small L R) : UniformCoverage small L R := by
  classical
  apply Classical.byContradiction
  intro fail
  have bad : ∀ n : Nat, ∃ t : S × X × Y, small n t.1 ∧
      ¬ (L t.1 t.2.1 n ∨ R t.1 t.2.2 n) := by
    intro n
    apply Classical.byContradiction
    intro none
    apply fail
    refine ⟨n, ?_⟩
    intro r h
    apply (independent_iff (fun x => L r x n) (fun y => R r y n)).mp
    intro x y
    apply Classical.byContradiction
    intro miss
    exact none ⟨(r, x, y), h, miss⟩
  let t := fun n => Classical.choose (bad n)
  have ht : ∀ n, small n (t n).1 ∧
      ¬ (L (t n).1 (t n).2.1 n ∨ R (t n).1 (t n).2.2 n) :=
    fun n => Classical.choose_spec (bad n)
  obtain ⟨k, often⟩ := seq (fun n => (t n).1) (fun n => (t n).2.1)
    (fun n => (t n).2.2) (fun n => (ht n).1)
  obtain ⟨n, hkn, hit⟩ := often k
  exact (ht n).2 (hit.imp (hl _ _ _ _ hkn) (hr _ _ _ _ hkn))

/-- With nested scale windows, recurrence captures precisely the uniform
claim. It suffices to test the diagonal rate encoded by 'small'. -/
theorem recurs_iff_uniform (nested : ∀ i j, i ≤ j → ∀ r, small j r → small i r)
    (hl : Relaxes L) (hr : Relaxes R) :
    Recurs small L R ↔ UniformCoverage small L R := by
  constructor
  · exact uniform_of_recurs hl hr
  · rintro ⟨k, cover⟩ s x y hs
    refine ⟨k, ?_⟩
    intro N
    let n := Nat.max N k
    have h : small k (s n) := nested k n (Nat.le_max_right N k) _ (hs n)
    exact ⟨n, Nat.le_max_left N k,
      (cover (s n) h).imp (fun a => a (x n)) (fun b => b (y n))⟩

/-- If the right family has an obstruction at every sufficiently small
scale for each fixed bound, coverage eventually locks to the left family.
The obstruction threshold may depend on that bound. -/
theorem lock_left (nested : ∀ i j, i ≤ j → ∀ r, small j r → small i r)
    (cover : UniformCoverage small L R)
    (hole : ∀ k, ∃ i, ∀ r, small i r → ∃ y, ¬ R r y k) :
    ∃ k i, ∀ r, small i r → ∀ x, L r x k := by
  obtain ⟨k, hk⟩ := cover
  obtain ⟨i, hi⟩ := hole k
  refine ⟨k, Nat.max k i, ?_⟩
  intro r h
  obtain ⟨y, hy⟩ := hi r (nested i _ (Nat.le_max_right k i) r h)
  exact (hk r (nested k _ (Nat.le_max_left k i) r h)).resolve_right (fun all => hy (all y))

/-- Conditional geometric application. 'geometry' is the remaining input
from the cut construction under absence of a turn-calm sequence. Two
obstructions must occur at the *same scale*, possibly at different targets.
They can for instance be proved from projected error bounds. -/
theorem calm_of_paired_holes {Calm : Prop} (hl : Relaxes L) (hr : Relaxes R)
    (geometry : ¬ Calm → Recurs small L R)
    (holes : ∀ k, ∃ r, small k r ∧ (∃ x, ¬ L r x k) ∧ (∃ y, ¬ R r y k)) :
    Calm := by
  apply Classical.byContradiction
  intro noCalm
  obtain ⟨k, cover⟩ := uniform_of_recurs hl hr (geometry noCalm)
  obtain ⟨r, h, ⟨x, hx⟩, ⟨y, hy⟩⟩ := holes k
  exact (cover r h).elim (fun all => hx (all x)) (fun all => hy (all y))

/-- Uniform coverage can coexist with arbitrarily late failures of
*each* family separately. In this model each depth has two scales,
and the successful family switches between them. This tests both
the same-scale hypothesis above and the eventual hypothesis in lock_left. -/
theorem switching_families :
    let window := fun i : Nat => fun r : Nat × Bool => i ≤ r.1
    let left := fun (r : Nat × Bool) (_ : Unit) (_ : Nat) => r.2 = true
    let right := fun (r : Nat × Bool) (_ : Unit) (_ : Nat) => r.2 = false
    UniformCoverage window left right ∧
      ∀ k i, (∃ r, window i r ∧ ¬ left r () k) ∧
             (∃ r, window i r ∧ ¬ right r () k) := by
  refine ⟨⟨0, ?_⟩, ?_⟩
  · intro r _
    cases h : r.2 with
    | false => exact Or.inr (fun _ => h)
    | true => exact Or.inl (fun _ => h)
  · intro k i
    exact ⟨⟨(i, false), Nat.le_refl i, by intro contra; cases contra⟩,
           ⟨(i, true), Nat.le_refl i, by intro contra; cases contra⟩⟩

end PairedCuts
