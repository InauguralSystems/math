# L292 §§6–7 assuming the domain lemma

The fixed [statement](L292/DomainStatement.lean) is
`RectifiableSideOfDomainLemma`. The theorem
`L292.rectifiable_side_of_domain_lemma` takes §4's `DomainLemma` as an
explicit hypothesis. The unconditional claim in part 2 remains a proof draft.

1. Use arclength. For a fixed length below the diameter, assume there is
   no rectangle. The chord record is then injective on the level.
2. Work on the parameter torus. A minimal compact separator between a
   longer chord and the diagonal is the boundary of both its chord domain
   and the polar domain. The latter joins the two polar domains of the
   sphere, so its boundary represents the union of their boundaries.
   Apply the domain hypothesis to get another domain O. Prove its boundary
   P is connected and that isolated visits occur on only countably many lines.
3. Use a grid count for almost-everywhere finite fibers. At accumulation
   points almost every first parameter gives a normal chord, allowing at
   most two partners. Exchange the coordinates for horizontal lines.
4. Count at most 16N cells meeting P on a translated grid. Pass the
   packing bound to the boundary of W, the union of O and its endpoint swap.
5. Use the symmetric distance function of §7 to realize this boundary
   as an exact level. Apply the generalized loop and area argument there.
