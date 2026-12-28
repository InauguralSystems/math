import Mathlib.Analysis.Normed.Group.AddCircle
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.Tactic.Linarith

/-!
# Isolated visits to the common frontier (§6)

On a vertical line, an isolated visit to K at a common frontier point leaves
two open intervals missing K. Each interval can meet at most one domain.
For a domain missed by both, enclose the visit in a rational box whose
horizontal sides miss that domain. In each box there are at most two possible
abscissas, by connectedness of the domain.
-/

noncomputable section

open Set MeasureTheory Filter
open scoped Topology

namespace L292

local notation "𝕋" => UnitAddCircle

namespace Visits

private def point (x y : ℝ) : 𝕋 × 𝕋 := (x, y)

private def arc (x z : ℝ) : Set 𝕋 := (fun t : ℝ => (t : 𝕋)) '' Ioo x z

private theorem arc_open (x z : ℝ) : IsOpen (arc x z) := by
  have h : IsOpenMap (fun t : ℝ => (t : 𝕋)) := QuotientAddGroup.isOpenMap_coe
  exact h _ isOpen_Ioo

private def closedArc (x z : ℝ) : Set 𝕋 := (fun t : ℝ => (t : 𝕋)) '' Icc x z

private theorem arc_compact (x z : ℝ) : IsCompact (closedArc x z) :=
  isCompact_Icc.image (AddCircle.continuous_mk' (1 : ℝ))

private theorem arc_subset (x z : ℝ) : arc x z ⊆ closedArc x z := image_mono Ioo_subset_Icc_self

variable {G : Set (𝕋 × 𝕋)} {q w l r x y z : ℝ}

/-- A vertical segment in the box misses G but meets its closure in the interior.
The two horizontal sides miss G, and G has a point outside the box. -/
private structure Visit (G : Set (𝕋 × 𝕋)) (q w l r x : ℝ) : Prop where
  inside : x ∈ Ioo q w
  vertical : ∀ b ∈ Icc l r, point x b ∉ G
  contact : ∃ b ∈ Ioo l r, point x b ∈ closure G
  sides : ∀ a ∈ Icc q w, point a l ∉ G ∧ point a r ∉ G
  outside : ¬ G ⊆ arc q w ×ˢ arc l r

/-- Three visits would trap part of G between the two outer segments. -/
private theorem no_three (cg : IsConnected G) (hx : Visit G q w l r x)
    (hy : Visit G q w l r y) (hz : Visit G q w l r z) (hxy : x < y) (hyz : y < z) :
    False := by
  let box := arc x z ×ˢ arc l r
  have hb : IsOpen box := (arc_open x z).prod (arc_open l r)
  have hcl : closure box ⊆ closedArc x z ×ˢ closedArc l r :=
    closure_minimal (prod_mono (arc_subset x z) (arc_subset l r))
      ((arc_compact x z).prod (arc_compact l r)).isClosed
  have hin : closure box ∩ G ⊆ box := by
    rintro ⟨u, v⟩ ⟨hc, hg⟩
    obtain ⟨⟨a, ha, ea⟩, ⟨b, hb', eb⟩⟩ := hcl hc
    change (a : 𝕋) = u at ea
    change (b : 𝕋) = v at eb
    subst u v
    change point a b ∈ G at hg
    have hs := hx.sides a (Icc_subset_Icc hx.inside.1.le hz.inside.2.le ha)
    exact ⟨⟨a, ⟨ha.1.lt_of_ne (by rintro rfl; exact hx.vertical b hb' hg),
                  ha.2.lt_of_ne (by rintro rfl; exact hz.vertical b hb' hg)⟩, rfl⟩,
           ⟨b, ⟨hb'.1.lt_of_ne (by rintro rfl; exact hs.1 hg),
                  hb'.2.lt_of_ne (by rintro rfl; exact hs.2 hg)⟩, rfl⟩⟩
  obtain ⟨b, hb', hc⟩ := hy.contact
  have hmem : point y b ∈ box := ⟨⟨y, ⟨hxy, hyz⟩, rfl⟩, ⟨b, hb', rfl⟩⟩
  obtain ⟨p, hp, hp'⟩ := mem_closure_iff.mp hc box hb hmem
  have hsub := cg.isPreconnected.subset_of_closure_inter_subset hb ⟨p, hp', hp⟩ hin
  exact hx.outside (hsub.trans
    (prod_mono (image_mono (Ioo_subset_Ioo hx.inside.1.le hz.inside.2.le)) Subset.rfl))

private theorem countable_of_no_three {s : Set ℝ}
    (h : ∀ x ∈ s, ∀ y ∈ s, ∀ z ∈ s, x < y → y < z → False) : s.Countable := by
  rcases s.eq_empty_or_nonempty with rfl | ⟨y, hy⟩
  · exact countable_empty
  have hl : (s ∩ Iio y).Subsingleton := by
    rintro x ⟨hx, hxy⟩ z ⟨hz, hzy⟩
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · exact h x hx z hz y hy hlt hzy
    · exact h z hz x hx y hy hgt hxy
  have hr : (s ∩ Ioi y).Subsingleton := by
    rintro x ⟨hx, hyx⟩ z ⟨hz, hyz⟩
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · exact h y hy x hx z hz hyx hlt
    · exact h y hy z hz x hx hyz hgt
  refine ((hl.countable.union (countable_singleton y)).union hr.countable).mono ?_
  intro x hx
  rcases lt_trichotomy x y with hxy | rfl | hyx
  · exact .inl (.inl ⟨hx, hxy⟩)
  · exact .inl (.inr rfl)
  · exact .inr ⟨hx, hyx⟩

private def exceptional (G : Set (𝕋 × 𝕋)) : Set ℝ :=
  ⋃ q : ℚ, ⋃ w : ℚ, ⋃ l : ℚ, ⋃ r : ℚ, {x | Visit G q w l r x}

private theorem countable_exceptional (cg : IsConnected G) : (exceptional G).Countable := by
  refine countable_iUnion (fun q => countable_iUnion (fun w =>
    countable_iUnion (fun l => countable_iUnion (fun r => ?_))))
  exact countable_of_no_three (fun _ hx _ hy _ hz => no_three cg hx hy hz)

private theorem avoid_near {a b : ℝ} (h : point a b ∉ closure G) :
    ∀ᶠ x in 𝓝 a, point x b ∉ G := by
  have hc : Continuous (fun x => point x b) :=
    (AddCircle.continuous_mk' (1 : ℝ)).prodMk continuous_const
  have hn : ∀ᶠ x in 𝓝 a, point x b ∉ closure G :=
    (isClosed_closure.isOpen_compl.preimage hc).mem_nhds h
  exact hn.mono (fun _ hx hx' => hx (subset_closure hx'))

/-- Shrink the box horizontally, keeping a chosen point of G outside. -/
private theorem enclose (cg : IsConnected G) {a b : ℝ}
    (hb : b ∈ Ioo l r) (hc : point a b ∈ closure G)
    (hseg : ∀ t ∈ Icc l r, point a t ∉ G)
    (hl : point a l ∉ closure G) (hr : point a r ∉ closure G) :
    ∃ q w : ℚ, Visit G q w l r a := by
  obtain ⟨p, hp⟩ := cg.nonempty
  have hout : ∀ᶠ x : ℝ in 𝓝 a, p.2 ∈ arc l r → (x : 𝕋) ≠ p.1 := by
    by_cases h : p.2 ∈ arc l r
    · obtain ⟨t, ht, et⟩ := h
      have ha : (a : 𝕋) ≠ p.1 := by
        intro ea
        have he : point a t = p := Prod.ext ea et
        exact hseg t (Ioo_subset_Icc_self ht) (he.symm ▸ hp)
      have hh : ∀ᶠ x : ℝ in 𝓝 a, (x : 𝕋) ≠ p.1 :=
        (isClosed_singleton.isOpen_compl.preimage
          (AddCircle.continuous_mk' (1 : ℝ))).mem_nhds ha
      exact hh.mono (fun _ hx _ => hx)
    · exact Eventually.of_forall (fun _ h' => (h h').elim)
  have hw := (avoid_near hl).and ((avoid_near hr).and hout)
  obtain ⟨u, v, ⟨hua, hav⟩, hbox⟩ := mem_nhds_iff_exists_Ioo_subset.mp hw
  obtain ⟨q, huq, hqa⟩ := exists_rat_btwn hua
  obtain ⟨w, haw, hwv⟩ := exists_rat_btwn hav
  have hw' (x : ℝ) (hx : x ∈ Icc (q : ℝ) w) := hbox
    (show x ∈ Ioo u v from ⟨huq.trans_le hx.1, hx.2.trans_lt hwv⟩)
  refine ⟨q, w, ⟨hqa, haw⟩, hseg, ⟨b, hb, hc⟩, ?_, ?_⟩
  · exact fun x hx => ⟨(hw' x hx).1, (hw' x hx).2.1⟩
  · intro hsub
    obtain ⟨⟨x, hx, ex⟩, hpy⟩ := hsub hp
    exact (hw' x (Ioo_subset_Icc_self hx)).2.2 hpy ex

variable {K U V O : Set (𝕋 × 𝕋)} {a b ε : ℝ}

private theorem exceptional_of_disjoint (hg : IsOpen G) (cg : IsConnected G)
    (fg : frontier G ⊆ K) (hp : point a b ∈ frontier G)
    (he : 0 < ε) (hiso : ∀ t : ℝ, t ≠ b → |t - b| < ε → point a t ∉ K)
    (hleft : Disjoint (point a '' Ioo (b - ε) b) G)
    (hright : Disjoint (point a '' Ioo b (b + ε)) G) : a ∈ exceptional G := by
  obtain ⟨l, hl, hlb⟩ := exists_rat_btwn (sub_lt_self b he)
  obtain ⟨r, hbr, hr⟩ := exists_rat_btwn (lt_add_of_pos_right b he)
  rw [hg.frontier_eq] at hp fg
  have hseg : ∀ t ∈ Icc (l : ℝ) r, point a t ∉ G := by
    rintro t ⟨hlt, htr⟩
    rcases lt_trichotomy t b with htb | rfl | hbt
    · exact hleft.notMem_of_mem_left ⟨t, ⟨hl.trans_le hlt, htb⟩, rfl⟩
    · exact hp.2
    · exact hright.notMem_of_mem_left ⟨t, ⟨hbt, htr.trans_lt hr⟩, rfl⟩
  have hd := (hlb.trans hbr).le
  have hcl : point a l ∉ closure G := fun h =>
    hiso l hlb.ne (abs_lt.mpr (by constructor <;> linarith)) (fg ⟨h, hseg l ⟨le_rfl, hd⟩⟩)
  have hcr : point a r ∉ closure G := fun h =>
    hiso r hbr.ne' (abs_lt.mpr (by constructor <;> linarith)) (fg ⟨h, hseg r ⟨hd, le_rfl⟩⟩)
  obtain ⟨q, w, h⟩ := enclose cg ⟨hlb, hbr⟩ hp.1 hseg hcl hcr
  exact mem_iUnion.mpr ⟨q, mem_iUnion.mpr ⟨w, mem_iUnion.mpr ⟨l, mem_iUnion.mpr ⟨r, h⟩⟩⟩⟩

/-- A connected subset avoiding K that enters G stays in G. -/
private theorem contained {A : Set (𝕋 × 𝕋)} (ha : IsPreconnected A) (da : Disjoint A K)
    (hg : IsOpen G) (fg : frontier G ⊆ K) (h : ¬ Disjoint A G) : A ⊆ G := by
  apply ha.subset_of_closure_inter_subset hg (not_disjoint_iff_nonempty_inter.mp h)
  rintro p ⟨hp, hpa⟩
  by_contra hpg
  rw [hg.frontier_eq] at fg
  exact da.notMem_of_mem_left hpa (fg ⟨hp, hpg⟩)

private theorem misses_one {A B : Set (𝕋 × 𝕋)} (ca : IsPreconnected A) (da : Disjoint A K)
    (cb : IsPreconnected B) (db : Disjoint B K)
    (hu : IsOpen U) (hv : IsOpen V) (duv : Disjoint U V) (duo : Disjoint U O)
    (dvo : Disjoint V O) (fu : frontier U = K) (fv : frontier V = K) :
    (Disjoint A U ∧ Disjoint B U) ∨ (Disjoint A V ∧ Disjoint B V) ∨
      (Disjoint A O ∧ Disjoint B O) := by
  by_cases hau : Disjoint A U
  · by_cases hbu : Disjoint B U
    · exact .inl ⟨hau, hbu⟩
    have hsub := contained cb db hu fu.subset hbu
    by_cases hav : Disjoint A V
    · exact .inr (.inl ⟨hav, duv.mono_left hsub⟩)
    · exact .inr (.inr ⟨dvo.mono_left (contained ca da hv fv.subset hav),
                       duo.mono_left hsub⟩)
  · have hsub := contained ca da hu fu.subset hau
    by_cases hbv : Disjoint B V
    · exact .inr (.inl ⟨duv.mono_left hsub, hbv⟩)
    · exact .inr (.inr ⟨duo.mono_left hsub,
                       dvo.mono_left (contained cb db hv fv.subset hbv)⟩)

private theorem isolated_exceptional (hu : IsOpen U) (hv : IsOpen V) (ho : IsOpen O)
    (cu : IsConnected U) (cv : IsConnected V) (co : IsConnected O)
    (duv : Disjoint U V) (duo : Disjoint U O) (dvo : Disjoint V O)
    (fu : frontier U = K) (fv : frontier V = K) (fo : frontier O ⊆ K)
    (hp : point a b ∈ frontier O) (he : 0 < ε)
    (hiso : ∀ t : ℝ, t ≠ b → |t - b| < ε → point a t ∉ K) :
    a ∈ exceptional U ∪ exceptional V ∪ exceptional O := by
  have hc : Continuous (point a) :=
    continuous_const.prodMk (AddCircle.continuous_mk' (1 : ℝ))
  have hl : Disjoint (point a '' Ioo (b - ε) b) K := by
    rw [disjoint_left]
    rintro _ ⟨t, ⟨hlt, htb⟩, rfl⟩
    exact hiso _ htb.ne (abs_lt.mpr (by constructor <;> linarith))
  have hr : Disjoint (point a '' Ioo b (b + ε)) K := by
    rw [disjoint_left]
    rintro _ ⟨t, ⟨hbt, htr⟩, rfl⟩
    exact hiso _ hbt.ne' (abs_lt.mpr (by constructor <;> linarith))
  rcases misses_one (isPreconnected_Ioo.image _ hc.continuousOn) hl
      (isPreconnected_Ioo.image _ hc.continuousOn) hr hu hv duv duo dvo fu fv with
    h | h | h
  · have hp' : point a b ∈ frontier U := fu.symm ▸ fo hp
    exact .inl (.inl (exceptional_of_disjoint hu cu fu.subset hp' he hiso h.1 h.2))
  · have hp' : point a b ∈ frontier V := fv.symm ▸ fo hp
    exact .inl (.inr (exceptional_of_disjoint hv cv fv.subset hp' he hiso h.1 h.2))
  · exact .inr (exceptional_of_disjoint ho co fo hp he hiso h.1 h.2)

end Visits

open Visits in
/-- Almost every vertical line has no isolated K-visit on the frontier of O. -/
theorem ae_nonisolated {K U V O : Set (𝕋 × 𝕋)}
    (_hk : IsClosed K) (hu : IsOpen U) (hv : IsOpen V) (ho : IsOpen O)
    (cu : IsConnected U) (cv : IsConnected V) (co : IsConnected O)
    (duv : Disjoint U V) (duo : Disjoint U O) (dvo : Disjoint V O)
    (fu : frontier U = K) (fv : frontier V = K) (fo : frontier O ⊆ K)
    (_dok : Disjoint O K) :
    ∀ᵐ a : ℝ ∂volume.restrict (Ioo 0 1), ∀ b : ℝ, ((a : 𝕋), (b : 𝕋)) ∈ frontier O →
      ∀ ε : ℝ, 0 < ε → ∃ z : ℝ, z ≠ b ∧ |z - b| < ε ∧ ((a : 𝕋), (z : 𝕋)) ∈ K := by
  have hcount := ((countable_exceptional cu).union (countable_exceptional cv)).union
    (countable_exceptional co)
  apply ae_restrict_of_ae
  have h : ∀ᵐ a : ℝ, a ∉ exceptional U ∪ exceptional V ∪ exceptional O := by
    rw [ae_iff]
    simpa only [not_not, ofPred_mem_eq] using hcount.measure_zero volume
  filter_upwards [h] with a ha b hp ε he
  by_contra hex
  exact ha (isolated_exceptional hu hv ho cu cv co duv duo dvo fu fv fo hp he
    (fun z hz hz' hz'' => hex ⟨z, hz, hz', hz''⟩))

end L292
