import L292.LiftChain

/-! # A uniform length bound for shortest detecting chains

A shortcut between two nonadjacent vertices either skips a segment of
the chain or closes that segment on another sheet. In either case it
would contradict minimality. Thus alternate vertices form a packing.
-/

noncomputable section
namespace L292.Separator

variable {E : Type*} [MetricSpace E] {F : E → UnitAddCircle}
  {ε : ℝ} {n : ℕ} {w : ℕ → Cover F}

private theorem skip (hw : Circuit F ε n w) {i j : ℕ} (hij : i + 1 < j) (hj : j < n)
    (h : dist (w i) (w j) ≤ ε) : ∃ m < n, ∃ v, Circuit F ε m v := by
  let m := n - j + (i + 1)
  let v (k : ℕ) := if k ≤ i then w k else w (j + k - (i + 1))
  have hv0 : v 0 = w 0 := by simp [v]
  have hvm : v m = w n := by
    dsimp [v, m]
    rw [ite_eq_right (by omega), show j + (n - j + (i+1)) - (i+1) = n by omega]
  refine ⟨m, by unfold m; omega, v, ?_, by rw [hv0, hvm]; exact hw.2.1,
    by rw [hv0, hvm]; exact hw.2.2⟩
  intro k hk
  unfold m at hk
  dsimp [v]
  split_ifs
  · exact hw.1 k (by omega)
  · rw [show k = i by omega, show j + (i+1) - (i+1) = j by omega]
    exact h
  · omega
  · rw [show j + (k+1) - (i+1) = j + k - (i+1) + 1 by omega]
    exact hw.1 _ (by omega)

private theorem close_segment (hw : Circuit F ε n w) {i j : ℕ} (hij : i < j)
    (hj : j + 1 < n) (q : Cover F) (hq : point q = point (w i))
    (hd : dist (w j) q ≤ ε) (hne : angle (w i) ≠ angle q) :
    ∃ m < n, ∃ v, Circuit F ε m v := by
  let m := j - i + 1
  let v (k : ℕ) := if k < m then w (i+k) else q
  have hv0 : v 0 = w i := by simp [v, m]
  have hvm : v m = q := by simp [v]
  refine ⟨m, by unfold m; omega, v, ?_, by rw [hv0, hvm, hq],
    by rw [hv0, hvm]; exact hne⟩
  intro k hk
  dsimp [v]
  rw [ite_eq_left hk]
  unfold m at *
  split_ifs
  · rw [← add_assoc]
    exact hw.1 _ (by omega)
  · rw [show i + k = j by omega]
    exact hd

private theorem apart (hw : Circuit F ε n w)
    (hm : ∀ m < n, ¬ ∃ v, Circuit F ε m v) {i j : ℕ}
    (hij : i + 1 < j) (hj : j + 1 < n)
    (hd : dist (point (w j)) (point (w i)) ≤ ε)
    (hF : dist (F (point (w j))) (F (point (w i))) ≤ ε) : False := by
  obtain ⟨q, hq, he⟩ := nearest (w j) (point (w i))
  have h : dist (w j) q ≤ ε := by
    rw [cover_dist, hq, he]
    exact max_le hd hF
  rcases eq_or_ne (angle (w i)) (angle q) with heq | hne
  · have h' : dist (w i) (w j) ≤ ε := by
      rw [dist_comm, cover_dist, heq, he]
      exact max_le hd hF
    obtain ⟨m, hmn, hv⟩ := skip hw hij (by omega) h'
    exact hm m hmn hv
  · obtain ⟨m, hmn, hv⟩ := close_segment hw (by omega) hj q hq h hne
    exact hm m hmn hv

/-- Given a tolerance, choose a good packing scale δ below the tolerance
divided by the Lipschitz bound L. The circuit uses step size δL. -/
theorem short_circuits (hp : FinePacking E) {L : ℝ} (hL : 1 ≤ L)
    (hF : ∀ x y, dist (F x) (F y) ≤ L * dist x y)
    (hn : ¬ ∃ f : E → ℝ, Continuous f ∧ ∀ x, (f x : UnitAddCircle) = F x) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ η : ℝ, 0 < η → η ≤ 1 →
      ∃ ε : ℝ, 0 < ε ∧ ε ≤ η ∧ ∃ (n : ℕ) (w : ℕ → Cover F), Circuit F ε n w ∧ n * ε ≤ B := by
  classical
  obtain ⟨B, hB, hpack⟩ := hp
  have hL' : 0 < L := by linarith
  have hu : UniformContinuous F := by
    refine Metric.uniformContinuous_iff.mpr fun r hr =>
      ⟨r / L, div_pos hr hL', fun x y hxy => (hF x y).trans_lt ?_⟩
    rw [mul_comm]
    exact (lt_div_iff₀ hL').mp hxy
  refine ⟨2 * B * L + 1, by positivity, fun η hη hη' => ?_⟩
  obtain ⟨δ, hδ, hd, hsep⟩ := hpack (η / L) (div_pos hη hL')
  let ε := δ * L
  have hε : 0 < ε := mul_pos hδ hL'
  have he : ε ≤ η := (le_div_iff₀ hL').mp hd
  have hε' := he.trans hη'
  refine ⟨ε, hε, he, ?_⟩
  have hex := exists_circuit hu hn hε
  let n := Nat.find hex
  obtain ⟨w, hw⟩ := Nat.find_spec hex
  have hm : ∀ m < n, ¬ ∃ v, Circuit F ε m v := fun _ h => Nat.find_min hex h
  refine ⟨n, w, hw, ?_⟩
  have hδε : ε / L ≤ ε := div_le_self hε.le hL
  have ha : (↑(n / 2) : ℝ) * (ε / L) ≤ B := by
    have hratio : ε / L = δ := mul_div_cancel_right₀ _ hL'.ne'
    rw [← hratio] at hsep
    apply hsep _ (fun i => point (w (2*i)))
    intro i j hij hj
    rw [dist_comm]
    by_contra! h
    apply apart hw hm (i := 2*i) (j := 2*j) (by omega) (by omega) (h.trans hδε)
    refine (hF _ _).trans ?_
    rw [mul_comm]
    exact (le_div_iff₀ hL').mp h
  rw [← mul_div_assoc, div_le_iff₀ hL'] at ha
  have hb : (n : ℝ) ≤ 2 * ↑(n / 2) + 1 := by exact_mod_cast (show n ≤ 2 * (n/2) + 1 by omega)
  linarith [mul_le_mul_of_nonneg_right hb hε.le]

end L292.Separator
