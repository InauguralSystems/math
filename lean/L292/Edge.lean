import L292.Action

/-! # Oriented integrals on a square

Both integrals are taken along the same directed edge. In the boundary
sum the lower and right edges have positive signs. The upper and left
edges use the increasing parameter with a negative sign.
-/

noncomputable section

namespace L292

/-- Angular increment about y, in radians, on an edge avoiding y. -/
def ang (f : ℝ → ℂ) (a b : ℝ) (y : ℂ) : ℝ :=
  ∫ t in a..b, (deriv f t / (f t - y)).im

/-- Determinant integral. On a closed path this is twice the signed area. -/
def edgeArea (f : ℝ → ℂ) (a b : ℝ) : ℝ :=
  ∫ t in a..b, det (f t) (deriv f t)

/-- Integrate around a square of width w starting at its lower left corner. -/
def cellSum (h v : ℝ → ℝ → ℝ → ℝ) (x y w : ℝ) : ℝ :=
  h y x (x+w) + v (x+w) y (y+w) - h (y+w) x (x+w) - v x y (y+w)

def horizontal (f : ℝ × ℝ → ℂ) (y x : ℝ) : ℂ := f (x,y)

def vertical (f : ℝ × ℝ → ℂ) (x y : ℝ) : ℂ := f (x,y)

def cellArea (f : ℝ × ℝ → ℂ) (x y w : ℝ) : ℝ :=
  cellSum (fun y => edgeArea (horizontal f y)) (fun x => edgeArea (vertical f x)) x y w

def cellAngle (f : ℝ × ℝ → ℂ) (x y w : ℝ) (p : ℂ) : ℝ :=
  cellSum (fun y a b => ang (horizontal f y) a b p)
    (fun x a b => ang (vertical f x) a b p) x y w

end L292
