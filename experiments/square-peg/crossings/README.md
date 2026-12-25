# Four prescribed crossings

[Open the interactive page locally](Four_Crossings.html) to vary the four crossings and the length of each box. The [L11 draft](../../../lemmas/geometry/L11-local-crossings.md) states the assumptions on connected crossings, their orientations and the bound on side length.

Run `node test.cjs` in this directory. It exercises 153 mode and length settings plus the complete grid of $41^4=2{,}825{,}761$ straight offsets in hundredths. At transverse allowance $\delta=0.20$, all grid choices fit for $L=0.60$ and 320 fail for $L=0.59$. The failing examples concern these prescribed contacts only. A curve through them can still have a square elsewhere.

[Independent directions](../observer/local.md) and the [two-arc argument](../observer/cross.md) treat distinct sufficient conditions. The grid calculation alone establishes no result about arbitrary continuous crossings.
