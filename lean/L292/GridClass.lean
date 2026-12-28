import L292.GridCollar
import L292.LogClass

/-! # Winding of a class along the selected grid boundary

We only need logarithms on edges at which the adjacent cell labels
differ. A logarithm on K makes the total change of argument zero for
all sufficiently fine grids, even if there is no path traversing K.
-/

noncomputable section
open Set Filter Topology
namespace L292.Grid

local notation "𝕋" => UnitAddCircle
local notation "T" => 𝕋 × 𝕋

/-- Change of argument along an edge, measured in radians. -/
def Increment (f : ℝ → ℂ) (a b d : ℝ) : Prop :=
  ∃ l : ℝ → ℂ, ContinuousOn l (Icc a b) ∧ (∀ t ∈ Icc a b, Complex.exp (l t) = f t) ∧
    (l b).im - (l a).im = d

/-- The two families of oriented edge integrals give the correct
increments on the boundary of the union of selected cells. -/
def Realizes (U : Set T) (n : ℕ) (f : T → ℂ) (h v : ℝ → ℝ → ℝ → ℝ) : Prop :=
  periodic h ∧ periodic v ∧
    (∀ x y : ℝ, mark U x y ≠ mark U x (y - w n) →
      Increment (fun t => f (point t y)) x (x + w n) (h y x (x + w n))) ∧
    (∀ x y : ℝ, mark U (x - w n) y ≠ mark U x y →
      Increment (fun t => f (point x t)) y (y + w n) (v x y (y + w n)))

namespace Increment

variable {f g : ℝ → ℂ} {a b r s : ℝ}

theorem mul (hf : Increment f a b r) (hg : Increment g a b s) :
    Increment (fun t => f t * g t) a b (r+s) := by
  obtain ⟨l, hl, he, rfl⟩ := hf
  obtain ⟨m, hm, hd, rfl⟩ := hg
  refine ⟨fun t => l t + m t, hl.add hm,
    fun t ht => by rw [Complex.exp_add, he _ ht, hd _ ht], ?_⟩
  simp only [Complex.add_im]
  ring

theorem div (hf : Increment f a b r) (hg : Increment g a b s) :
    Increment (fun t => f t / g t) a b (r-s) := by
  obtain ⟨l, hl, he, rfl⟩ := hf
  obtain ⟨m, hm, hd, rfl⟩ := hg
  refine ⟨fun t => l t - m t, hl.sub hm,
    fun t ht => by rw [Complex.exp_sub, he _ ht, hd _ ht], ?_⟩
  simp only [Complex.sub_im]
  ring

theorem zpow (hf : Increment f a b r) (m : ℤ) :
    Increment (fun t => f t ^ m) a b (m*r) := by
  obtain ⟨l, hl, he, rfl⟩ := hf
  refine ⟨fun t => m * l t, continuousOn_const.mul hl,
    fun t ht => by rw [Complex.exp_intCast_mul, he _ ht], ?_⟩
  simp [Complex.mul_im, mul_sub]

theorem unique (hab : a ≤ b) (hf : Increment f a b r) (hg : Increment f a b s) : r = s := by
  obtain ⟨l, hl, he, rfl⟩ := hf
  obtain ⟨m, hm, hd, rfl⟩ := hg
  have eq : EqOn (fun t => l t - m t) (fun _ => l a - m a) (Icc a b) := by
    have ha := left_mem_Icc.mpr hab
    refine Complex.isCoveringMap_exp.eqOn_of_comp_eqOn isPreconnected_Icc
      (hl.sub hm) continuousOn_const ?_ ha rfl
    intro t ht
    apply Subtype.ext
    change Complex.exp (l t - m t) = Complex.exp (l a - m a)
    rw [Complex.exp_sub, Complex.exp_sub]
    simp only [he _ ht, hd _ ht, he _ ha, hd _ ha]
    rw [div_self (by rw [← he _ ht]; exact Complex.exp_ne_zero _),
        div_self (by rw [← he _ ha]; exact Complex.exp_ne_zero _)]
  have ht := congrArg Complex.im (eq (right_mem_Icc.mpr hab))
  simp only [Complex.sub_im] at ht
  linarith

end Increment

variable {U K : Set T} {n : ℕ} {f g : T → ℂ} {h v h' v' : ℝ → ℝ → ℝ → ℝ}

theorem Realizes.mul (a : Realizes U n f h v) (b : Realizes U n g h' v') :
    Realizes U n (fun t => f t * g t) (h+h') (v+v') :=
  ⟨fun x s t => by simp only [Pi.add_apply, a.1 x s t, b.1 x s t],
    fun x s t => by simp only [Pi.add_apply, a.2.1 x s t, b.2.1 x s t],
    fun x y hxy => (a.2.2.1 x y hxy).mul (b.2.2.1 x y hxy),
    fun x y hxy => (a.2.2.2 x y hxy).mul (b.2.2.2 x y hxy)⟩

theorem Realizes.div (a : Realizes U n f h v) (b : Realizes U n g h' v') :
    Realizes U n (fun t => f t / g t) (h-h') (v-v') :=
  ⟨fun x s t => by simp only [Pi.sub_apply, a.1 x s t, b.1 x s t],
    fun x s t => by simp only [Pi.sub_apply, a.2.1 x s t, b.2.1 x s t],
    fun x y hxy => (a.2.2.1 x y hxy).div (b.2.2.1 x y hxy),
    fun x y hxy => (a.2.2.2 x y hxy).div (b.2.2.2 x y hxy)⟩

theorem Realizes.zpow (a : Realizes U n f h v) (m : ℤ) :
    Realizes U n (fun t => f t ^ m) ((m:ℝ) • h) ((m:ℝ) • v) :=
  ⟨fun x s t => by simp only [Pi.smul_apply, a.1 x s t],
    fun x s t => by simp only [Pi.smul_apply, a.2.1 x s t],
    fun x y hxy => (a.2.2.1 x y hxy).zpow m, fun x y hxy => (a.2.2.2 x y hxy).zpow m⟩

theorem flux_add :
    flux n U (h+h') (v+v') = flux n U h v + flux n U h' v' := by
  simp only [flux, fill, total, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp only [cellSum, Pi.add_apply]
  ring

theorem flux_sub :
    flux n U (h-h') (v-v') = flux n U h v - flux n U h' v' := by
  simp only [flux, fill, total, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp only [cellSum, Pi.sub_apply]
  ring

theorem flux_smul (c : ℝ) : flux n U (c • h) (c • v) = c * flux n U h v := by
  simp only [flux, fill, total, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp only [cellSum, Pi.smul_apply, smul_eq_mul]
  ring

end L292.Grid
