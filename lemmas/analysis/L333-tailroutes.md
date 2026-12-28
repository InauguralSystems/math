# L333 · Every route near the tip must approach a large retained contribution

Status: Proof draft

Depends on: L327, L332

## Statement

On a square-free patch locally rectifiable off zero, cut at the first hits from outside of a small closed disk of radius $r$. Let $J$ be the primitive from each cut on its retained arm and zero in the open disk.

If there are no calm tails, some $\eta>0$ works for every small $r$ and every compact connected subset of the disk joining the cuts. There is a square with one to three vertices on the retained arms and all other vertices inside the disk within $160r^3/\eta$ of that set. The alternating sum of $J$ has magnitude at least $\eta/2$. With $|J|<\eta/8$ on retained points within $4r$ of the tip, exactly three vertices are retained.

## Argument

A nonrepeating chain of grid cells gives a simple polygonal tail within $d$ of any chosen route with length at most $40r^2/d$. Each primitive increment from the first cut costs at most $20r^3/d$. Choose $d=160r^3/\eta$ and apply the uniform obstruction to calm tails. The internal squares fall below threshold. A square with two vertices in the disk lies within $4r$ of the tip.

## Scope

The new vertices need only be near the chosen set. A different square can serve each route. The result controls internal sums even for rapid winding, but finding a route controlling the retained terms simultaneously remains open.

[Proof and quantitative route test, A304](../../experiments/square-peg/lab/notes/tailroutes.md)

[L339](L339-steercoils.md) adds the turn restriction and routes around possible completions of two unequal coils.
