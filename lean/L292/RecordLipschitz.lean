import L292.Collision
import Mathlib.Analysis.Calculus.ContDiff.RCLike

/-! # Lipschitz bound for the record in endpoint coordinates

The positive height condition holds on the entire product of the
curve with itself. Smoothness of the radial scaling there gives a
uniform Lipschitz bound by compactness, without excluding the diagonal.
-/

open Set
open scoped NNReal

namespace L292

theorem record_lipschitz {γ : ℝ → ℂ} {L : ℝ≥0} {H : ℝ}
    (hl : LipschitzWith L γ) (hp : Function.Periodic γ 1)
    (hH : ∀ V ∈ range γ, ∀ R ∈ range γ, 0 < H + inner ℝ ((V + R) / 2) (R - V)) :
    ∃ B : ℝ≥0, LipschitzWith B (fun p : ℝ × ℝ => record H (γ p.1) (γ p.2)) := by
  let f (p : ℂ × ℂ) := record H p.1 p.2
  have hlocal : LocallyLipschitzOn (range γ ×ˢ range γ) f := by
    intro p hp
    have hd : ContDiffAt ℝ 1 f p :=
      ((contDiffAt_const.add (((contDiffAt_fst.add contDiffAt_snd).div_const 2).inner ℝ
        (contDiffAt_snd.sub contDiffAt_fst))).sqrt (hH _ hp.1 _ hp.2).ne').smul
          (contDiffAt_snd.sub contDiffAt_fst)
    obtain ⟨K, U, hu, hk⟩ := hd.exists_lipschitzOnWith
    exact ⟨K, U, mem_nhdsWithin_of_mem_nhds hu, hk⟩
  have hc := hp.compact_of_continuous one_ne_zero hl.continuous
  obtain ⟨B, hb⟩ := hlocal.exists_lipschitzOnWith_of_compact (hc.prod hc)
  let g (p : ℝ × ℝ) := (γ p.1, γ p.2)
  have he : LipschitzWith L g := by
    have hm := (hl.comp (LipschitzWith.prod_fst (β := ℝ))).prodMk
      (hl.comp (LipschitzWith.prod_snd (α := ℝ)))
    simpa only [mul_one, max_self, Function.comp_def, g] using hm
  have hg : MapsTo g univ (range γ ×ˢ range γ) := fun p _ => ⟨mem_range_self _, mem_range_self _⟩
  change ∃ C, LipschitzWith C (f ∘ g)
  exact ⟨B * L, lipschitzOnWith_univ.mp (hb.comp he.lipschitzOnWith hg)⟩

end L292
