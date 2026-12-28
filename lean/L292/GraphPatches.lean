import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Normed.Module.Convex
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# A finite cover of a level by Lipschitz graphs

Near a point with nonzero gradient or nonzero mixed second derivative, choose a
cone of directions in which either the first or the second derivative stays
nonzero. In the latter case, at the ends of any secant in this cone the
directional derivatives have opposite signs. Splitting the cone in two and
sorting points by these signs gives four graphs.
-/

namespace L292
open Set Metric
open scoped Topology

variable {f : ℝ × ℝ → ℝ} {z p q v : ℝ × ℝ} {r : ℝ}

/-- One of the horizontal and two diagonal directions works. -/
private theorem exists_good_slope (hf : ContDiff ℝ 2 f)
    (hz : fderiv ℝ f z ≠ 0 ∨ fderiv ℝ (fderiv ℝ f) z (0, 1) (1, 0) ≠ 0) :
    ∃ a : ℝ, fderiv ℝ f z (1, a) ≠ 0 ∨ fderiv ℝ (fderiv ℝ f) z (1, a) (1, a) ≠ 0 := by
  by_contra! h
  have hp : ((1, 1) : ℝ × ℝ) = (1, 0) + (0, 1) := by ext <;> simp
  rcases hz with hreg | hcrit
  · have hy : fderiv ℝ f z (0, 1) = 0 := by
      have he := (h 1).1
      rwa [hp, map_add, (h 0).1, zero_add] at he
    apply hreg
    apply ContinuousLinearMap.ext
    intro x
    have he : x = x.1 • ((1, 0) : ℝ × ℝ) + x.2 • ((0, 1) : ℝ × ℝ) := by ext <;> simp
    rw [he, map_add, map_smul, map_smul, (h 0).1, hy]
    simp
  · have hm : ((1, -1) : ℝ × ℝ) = (1, 0) - (0, 1) := by ext <;> simp
    have hsym := (hf.contDiffAt (x := z)).isSymmSndFDerivAt (by simp)
    have h₁ := (h 1).2
    have h₂ := (h (-1)).2
    simp only [hp, hm, map_add, map_sub, add_apply, sub_apply, hsym.eq (1, 0) (0, 1)] at h₁ h₂
    apply hcrit
    linarith

/-- Rolle gives a stationary point. The two mean value slopes of the first
derivative on either side of it have the same strict sign. -/
private theorem secant_sign (hf : ContDiff ℝ 2 f)
    (hgood : (∀ x ∈ ball z r, fderiv ℝ f x v ≠ 0) ∨
      (∀ x ∈ ball z r, ∀ y ∈ ball z r,
        0 < fderiv ℝ (fderiv ℝ f) x v v * fderiv ℝ (fderiv ℝ f) y v v))
    (hp : p ∈ ball z r) (hq : q ∈ ball z r) (he : f p = f q)
    {u : ℝ} (hu : u ≠ 0) (hpq : q - p = u • v) :
    fderiv ℝ f p v * fderiv ℝ f q v < 0 := by
  let l (t : ℝ) := p + t • (q - p)
  have hl₀ : l 0 = p := by simp [l]
  have hl₁ : l 1 = q := by simp [l]
  have hl (t : ℝ) : HasDerivAt l (u • v) t := by
    simpa only [l, one_smul, hpq] using ((hasDerivAt_id' t).smul_const (q - p)).const_add p
  have hmem {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) : l t ∈ ball z r :=
    (convex_ball z r).add_smul_sub_mem hp hq ht
  let G (t : ℝ) := fderiv ℝ f (l t) v
  let H (t : ℝ) := fderiv ℝ (fderiv ℝ f) (l t) v v
  have hg (t : ℝ) : HasDerivAt (f ∘ l) (u * G t) t := by
    have hd := (hf.differentiable (by norm_num) (l t)).hasFDerivAt.comp_hasDerivAt t (hl t)
    simpa only [map_smul, smul_eq_mul] using! hd
  have hgc : Continuous (f ∘ l) := continuous_iff_continuousAt.mpr fun t => (hg t).continuousAt
  obtain ⟨t, ht, ht'⟩ := exists_hasDerivAt_eq_zero (f' := fun t => u * G t)
    zero_lt_one hgc.continuousOn (by simp [hl₀, hl₁, he]) (fun t _ => hg t)
  have hGt := (mul_eq_zero.mp ht').resolve_left hu
  rcases hgood with hne | hpos
  · exact (hne _ (hmem (Ioo_subset_Icc_self ht)) hGt).elim
  have hf' : ContDiff ℝ 1 (fderiv ℝ f) := hf.fderiv_right (by norm_num)
  have hG (t : ℝ) : HasDerivAt G (u * H t) t := by
    have hd := (hf'.differentiable_one (l t)).hasFDerivAt.comp_hasDerivAt t (hl t)
    simpa [map_smul] using! hd.clm_apply (hasDerivAt_const t v)
  have hGc : Continuous G := continuous_iff_continuousAt.mpr fun t => (hG t).continuousAt
  obtain ⟨x, hx, hx'⟩ := exists_hasDerivAt_eq_slope G (fun t => u * H t)
    ht.1 hGc.continuousOn (fun t _ => hG t)
  obtain ⟨y, hy, hy'⟩ := exists_hasDerivAt_eq_slope G (fun t => u * H t)
    ht.2 hGc.continuousOn (fun t _ => hG t)
  have hm : 0 < (u * H x) * (u * H y) := by
    rw [mul_mul_mul_comm]
    exact mul_pos (mul_self_pos.mpr hu)
      (hpos _ (hmem ⟨hx.1.le, (hx.2.trans ht.2).le⟩) _ (hmem ⟨(ht.1.trans hy.1).le, hy.2.le⟩))
  rw [hx', hy', hGt, zero_sub, sub_zero, sub_zero, div_mul_div_comm,
    div_pos_iff_of_pos_right (mul_pos ht.1 (sub_pos.mpr ht.2)), neg_mul, neg_pos] at hm
  simpa only [G, hl₀, hl₁] using hm

/-- The sign test holds simultaneously on a ball for an open interval of slopes. -/
theorem exists_secant_cone (hf : ContDiff ℝ 2 f)
    (hz : fderiv ℝ f z ≠ 0 ∨ fderiv ℝ (fderiv ℝ f) z (0, 1) (1, 0) ≠ 0) :
    ∃ (a r : ℝ), 0 < r ∧ ∀ t : ℝ, |t - a| < r →
      ∀ p ∈ ball z r, ∀ q ∈ ball z r, f p = f q →
      ∀ u : ℝ, u ≠ 0 → q - p = u • ((1, t) : ℝ × ℝ) →
        fderiv ℝ f p (1, t) * fderiv ℝ f q (1, t) < 0 := by
  obtain ⟨a, ha⟩ := exists_good_slope hf hz
  rcases ha with hreg | hcrit
  · have hd : Continuous (fun x : (ℝ × ℝ) × ℝ => fderiv ℝ f x.1 (1, x.2)) :=
      ((hf.continuous_fderiv (by norm_num)).comp continuous_fst).clm_apply
        (continuous_const.prodMk continuous_snd)
    obtain ⟨r, hr, hne⟩ := Metric.eventually_nhds_iff.mp
      ((hd.continuousAt (x := (z, a))).eventually_ne hreg)
    refine ⟨a, r, hr, fun t ht p hp q hq he u hu hu' =>
      secant_sign hf (.inl ?_) hp hq he hu hu'⟩
    intro x hx
    apply hne (y := (x, t))
    rw [Prod.dist_eq, Real.dist_eq]
    exact max_lt hx ht
  · have hf' : ContDiff ℝ 1 (fderiv ℝ f) := hf.fderiv_right (by norm_num)
    let H (x : ℝ × ℝ) (t : ℝ) := fderiv ℝ (fderiv ℝ f) x (1, t) (1, t)
    have hc : Continuous (fun x : (ℝ × ℝ) × ℝ => H x.1 x.2) :=
      (((hf'.continuous_fderiv one_ne_zero).comp continuous_fst).clm_apply
        (continuous_const.prodMk continuous_snd)).clm_apply (continuous_const.prodMk continuous_snd)
    have hmul : Continuous (fun w : (ℝ × ℝ) × (ℝ × ℝ) × ℝ => H w.1 w.2.2 * H w.2.1 w.2.2) :=
      (hc.comp (continuous_fst.prodMk continuous_snd.snd)).mul (hc.comp continuous_snd)
    have hpos : 0 < H z a * H z a := mul_self_pos.mpr hcrit
    obtain ⟨r, hr, hne⟩ := Metric.eventually_nhds_iff.mp
      (continuousAt_const.eventually_lt (hmul.continuousAt (x := (z, z, a))) hpos)
    refine ⟨a, r, hr, fun t ht p hp q hq he u hu hu' =>
      secant_sign hf (.inr ?_) hp hq he hu hu'⟩
    intro x hx y hy
    apply hne (y := (x, y, t))
    rw [Prod.dist_eq, Prod.dist_eq (x := (y, t)), Real.dist_eq]
    exact max_lt hx (max_lt hy ht)

/-- The directional derivative is affine in the slope. Moving to one side
of the center preserves its weak sign, even if it is zero at the center. -/
private theorem choose_half_cone (L : ℝ × ℝ →L[ℝ] ℝ) (a d : ℝ) :
    ∃ m ∈ ({a - d, a + d} : Finset ℝ), ∃ s ∈ ({1, -1} : Finset ℝ),
      ∀ t : ℝ, |t - m| < d → 0 ≤ s * L (1, t) := by
  obtain ⟨s, hs, ha⟩ : ∃ s ∈ ({1, -1} : Finset ℝ), 0 ≤ s * L (1, a) := by
    rcases le_total 0 (L (1, a)) with h | h
    · exact ⟨1, by simp, by simpa using h⟩
    · exact ⟨-1, by simp, by simpa using h⟩
  have hlinear (t : ℝ) : s * L (1, t) = s * L (1, a) + (t - a) * (s * L (0, 1)) := by
    have he : ((1, t) : ℝ × ℝ) = (1, a) + (t - a) • ((0, 1) : ℝ × ℝ) := by
      ext <;> simp
    rw [he, map_add, map_smul, smul_eq_mul]
    ring
  rcases le_total 0 (s * L (0, 1)) with h | h
  · refine ⟨a + d, by simp, s, hs, fun t ht => ?_⟩
    rw [hlinear]
    exact add_nonneg ha (mul_nonneg (by linarith [(abs_lt.mp ht).1]) h)
  · refine ⟨a - d, by simp, s, hs, fun t ht => ?_⟩
    rw [hlinear]
    exact add_nonneg ha (mul_nonneg_of_nonpos_of_nonpos (by linarith [(abs_lt.mp ht).2]) h)

/-- A set with no secants of slopes in `(m-d,m+d)` has a Lipschitz inverse
to projection along `(1,m)`. The product metric is the maximum of the two distances. -/
private theorem projection_bound {m d : ℝ} (hd : 0 < d)
    (hexcl : ∀ t : ℝ, |t - m| < d → ∀ u : ℝ, u ≠ 0 → q - p ≠ u • ((1, t) : ℝ × ℝ)) :
    dist p q ≤ max (1 / d) (1 + |m| / d) * dist (p.2 - m * p.1) (q.2 - m * q.1) := by
  let x := q.1 - p.1
  let y := q.2 - p.2
  have hx : |x| ≤ (1 / d) * |y - m * x| := by
    rw [div_mul_eq_mul_div, one_mul, le_div_iff₀ hd, mul_comm]
    by_cases hu : x = 0
    · simp [hu]
    have h : d ≤ |y / x - m| := by
      apply le_of_not_gt
      intro ht
      apply hexcl _ ht x hu
      exact Prod.ext (by simp [x]) (mul_div_cancel₀ y hu).symm
    rw [← mul_div_cancel_right₀ m hu, ← sub_div, abs_div, le_div_iff₀ (abs_pos.mpr hu)] at h
    exact h
  have hy : |y| ≤ (1 + |m| / d) * |y - m * x| := by
    calc
      |y| ≤ |y - m * x| + |m * x| := by simpa using abs_sub_le y (m * x) 0
      _ ≤ |y - m * x| + |m| * ((1 / d) * |y - m * x|) := by
        rw [abs_mul]
        exact add_le_add le_rfl (mul_le_mul_of_nonneg_left hx (abs_nonneg _))
      _ = _ := by ring
  have he : (q.2 - m * q.1) - (p.2 - m * p.1) = y - m * x := by dsimp [x, y]; ring
  rw [dist_comm p, Prod.dist_eq, Real.dist_eq, Real.dist_eq,
    dist_comm (p.2 - m * p.1), Real.dist_eq, he]
  exact max_le (hx.trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (abs_nonneg _)))
    (hy.trans (mul_le_mul_of_nonneg_right (le_max_right _ _) (abs_nonneg _)))

/-- Near a point with nonzero gradient or nonzero mixed partial, finitely many
sets cover the level. On each set a continuous real projection has Lipschitz
inverse. This yields local finite length without using the area formula. -/
theorem local_graph_patches (hf : ContDiff ℝ 2 f)
    (hz : fderiv ℝ f z ≠ 0 ∨ fderiv ℝ (fderiv ℝ f) z (0, 1) (1, 0) ≠ 0) :
    ∃ U ∈ 𝓝 z, ∃ (D : Finset (Set (ℝ × ℝ))) (C : ℝ),
      (U ∩ {p | f p = f z}) ⊆ ⋃₀ (D : Set (Set (ℝ × ℝ))) ∧
      ∀ s ∈ D, ∃ g : ℝ × ℝ → ℝ, Continuous g ∧
        ∀ x ∈ s, ∀ y ∈ s, dist x y ≤ C * dist (g x) (g y) := by
  classical
  obtain ⟨a, r, hr, hcone⟩ := exists_secant_cone hf hz
  let d := r / 2
  have hd : 0 < d := half_pos hr
  let M : Finset ℝ := {a - d, a + d}
  let S : Finset ℝ := {1, -1}
  let patch (w : ℝ × ℝ) := {p | p ∈ ball z r ∧ f p = f z ∧
    ∀ t : ℝ, |t - w.1| < d → 0 ≤ w.2 * fderiv ℝ f p (1, t)}
  let K (m : ℝ) := max (1 / d) (1 + |m| / d)
  let C := max (K (a - d)) (K (a + d))
  refine ⟨ball z r, ball_mem_nhds _ hr, (M ×ˢ S).image patch, C, ?_, ?_⟩
  · rintro p ⟨hp, he⟩
    obtain ⟨m, hm, s, hs, h⟩ := choose_half_cone (fderiv ℝ f p) a d
    exact mem_sUnion.mpr ⟨patch (m, s), Finset.mem_image.mpr
      ⟨(m, s), Finset.mem_product.mpr ⟨hm, hs⟩, rfl⟩, hp, he, h⟩
  intro T hT
  obtain ⟨⟨m, s⟩, hms, rfl⟩ := Finset.mem_image.mp hT
  obtain ⟨hm, hs⟩ := Finset.mem_product.mp hms
  simp only [M, S, Finset.mem_insert, Finset.mem_singleton] at hm hs
  have hC : K m ≤ C := by
    rcases hm with rfl | rfl
    · exact le_max_left _ _
    · exact le_max_right _ _
  have hma : |m - a| ≤ d := by
    rcases hm with rfl | rfl <;> rw [abs_le] <;> constructor <;> linarith
  have hs' : s * s = 1 := by rcases hs with rfl | rfl <;> norm_num
  refine ⟨fun p => p.2 - m * p.1, continuous_snd.sub (continuous_const.mul continuous_fst), ?_⟩
  rintro p ⟨hp, he, hp'⟩ q ⟨hq, he', hq'⟩
  refine le_trans (projection_bound (m := m) hd ?_) (mul_le_mul_of_nonneg_right hC dist_nonneg)
  intro t ht u hu hu'
  have hta : |t - a| < r :=
    (abs_sub_le t m a).trans_lt ((add_lt_add_of_lt_of_le ht hma).trans_eq (add_halves r))
  have hneg := hcone t hta p hp q hq (he.trans he'.symm) u hu hu'
  have hpos := mul_nonneg (hp' t ht) (hq' t ht)
  rw [mul_mul_mul_comm, hs', one_mul] at hpos
  exact hneg.not_ge hpos

end L292

/-- info: 'L292.exists_secant_cone' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.exists_secant_cone

/-- info: 'L292.local_graph_patches' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms L292.local_graph_patches
