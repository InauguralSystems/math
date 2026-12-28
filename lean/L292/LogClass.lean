import Mathlib.Analysis.Complex.BranchLogRoot
import Mathlib.Topology.Homotopy.Lifting
import Mathlib.Topology.TietzeExtension

/-! # Logarithms on compact sets

Two nonvanishing complex functions give the same circle class when
their quotient has a continuous logarithm. The real part is determined
by the modulus, so this tests precisely the real lift of the angle.
-/

open Set Complex

namespace L292

variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]
  {K S : Set X} {f g : X → ℂ}

/-- A continuous branch of log on K. Values off K are irrelevant. -/
def HasLog (K : Set X) (f : X → ℂ) : Prop :=
  ∃ l : X → ℂ, ContinuousOn l K ∧ ∀ x ∈ K, exp (l x) = f x

namespace HasLog

theorem continuousOn (h : HasLog K f) : ContinuousOn f K := by
  obtain ⟨l, hl, he⟩ := h
  exact hl.cexp.congr fun x hx => (he x hx).symm

theorem ne_zero (h : HasLog K f) {x : X} (hx : x ∈ K) : f x ≠ 0 := by
  obtain ⟨l, _, he⟩ := h
  rw [← he x hx]
  exact exp_ne_zero _

theorem mono (h : HasLog K f) (hs : S ⊆ K) : HasLog S f := by
  obtain ⟨l, hl, he⟩ := h
  exact ⟨l, hl.mono hs, fun x hx => he x (hs hx)⟩

theorem congr (h : HasLog K f) (hfg : EqOn f g K) : HasLog K g := by
  obtain ⟨l, hl, he⟩ := h
  exact ⟨l, hl, fun x hx => (he x hx).trans (hfg hx)⟩

theorem comp (h : HasLog K f) {p : Y → X} {T : Set Y}
    (hp : ContinuousOn p T) (hm : MapsTo p T K) : HasLog T (f ∘ p) := by
  obtain ⟨l, hl, he⟩ := h
  exact ⟨l ∘ p, hl.comp hp hm, fun x hx => he _ (hm hx)⟩

theorem const {c : ℂ} (hc : c ≠ 0) : HasLog K (fun _ => c) :=
  ⟨fun _ => log c, continuousOn_const, fun _ _ => exp_log hc⟩

theorem mul (hf : HasLog K f) (hg : HasLog K g) : HasLog K (fun x => f x * g x) := by
  obtain ⟨l, hl, he⟩ := hf
  obtain ⟨m, hm, hj⟩ := hg
  exact ⟨fun x => l x + m x, hl.add hm,
    fun x hx => by rw [exp_add, he x hx, hj x hx]⟩

theorem inv (hf : HasLog K f) : HasLog K (fun x => (f x)⁻¹) := by
  obtain ⟨l, hl, he⟩ := hf
  exact ⟨fun x => -l x, hl.neg, fun x hx => by rw [exp_neg, he x hx]⟩

theorem div (hf : HasLog K f) (hg : HasLog K g) : HasLog K (fun x => f x / g x) := by
  simpa only [div_eq_mul_inv] using hf.mul hg.inv

theorem zpow (hf : HasLog K f) (n : ℤ) : HasLog K (fun x => f x ^ n) := by
  obtain ⟨l, hl, he⟩ := hf
  exact ⟨fun x => (n : ℂ) * l x, continuousOn_const.mul hl,
    fun x hx => by rw [exp_intCast_mul, he x hx]⟩

theorem slit (hc : ContinuousOn f K) (hs : ∀ z ∈ K, f z ∈ slitPlane) : HasLog K f :=
  ⟨_, hc.clog hs, fun z hz => exp_log (slitPlane_ne_zero (hs z hz))⟩

/-- A homotopy through nonzero values transports logarithms. -/
theorem homotopy {H : unitInterval × X → ℂ}
    (hc : ContinuousOn H (univ ×ˢ K)) (hn : ∀ t, ∀ x ∈ K, H (t,x) ≠ 0)
    (h : HasLog K (fun x => H (0,x))) : HasLog K (fun x => H (1,x)) := by
  classical
  obtain ⟨l, hl, he⟩ := h
  let F : C(unitInterval × K, {z : ℂ // z ≠ 0}) :=
    ⟨fun p => ⟨H (p.1, p.2), hn _ _ p.2.property⟩,
      (hc.comp_continuous (continuous_fst.prodMk (continuous_subtypeVal.comp continuous_snd))
        (fun p => ⟨mem_univ _, p.2.property⟩)).subtype_mk _⟩
  let L : C(K, ℂ) := ⟨_, hl.domRestrict⟩
  have h0 (z : K) : F (0,z) = (⟨exp (L z), exp_ne_zero _⟩ : {w : ℂ // w ≠ 0}) :=
    Subtype.ext (he z z.property).symm
  let G := isCoveringMap_exp.liftHomotopy F L h0
  refine ⟨fun x => if hx : x ∈ K then G (1, ⟨x,hx⟩) else 0, ?_, ?_⟩
  · rw [continuousOn_iff_continuous_domRestrict]
    exact (G.continuous.comp ((continuous_const (y := (1 : unitInterval))).prodMk continuous_id)).congr
      fun x => by simp [x.property]
  · intro x hx
    simp only [dite_eq_left hx]
    exact congrArg Subtype.val (congrFun (isCoveringMap_exp.liftHomotopy_lifts F L h0)
      (1, ⟨x,hx⟩))

end HasLog

/-- Extend a complex function from a closed set by Tietze on both coordinates. -/
theorem extend_complex [NormalSpace X] (hk : IsClosed K) (hf : ContinuousOn f K) :
    ∃ F : X → ℂ, Continuous F ∧ EqOn F f K := by
  have : TietzeExtension ℂ := TietzeExtension.of_homeo equivRealProdCLM.toHomeomorph
  obtain ⟨F, hF⟩ := ContinuousMap.exists_restrict_eq hk ⟨_, hf.domRestrict⟩
  exact ⟨F, F.continuous, fun x hx => DFunLike.congr_fun hF ⟨x,hx⟩⟩

end L292
