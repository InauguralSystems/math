# Testing the area bound on angular intervals

Status: Proof draft

[Argument](notes/areaprofile.md) · [L135](../../../lemmas/analysis/L135-areaprofile.md) · [Example](examples/areaprofile.json)

Run from the lab directory with Python 3.

```sh
python3 areaprofile.py examples/areaprofile.json --details
python3 -m unittest -v test_areaprofile
```

Supply `area_over_pi` and a list `caps` of upper bounds on **squared circumradius** on equal cells of the normalized angle interval from zero to one. The cells marked `null` form one proper centered interval. Bounds must hold throughout each retained open cell, apart from a possible set of measure zero. Use integers or rational strings. Use `-` to read standard input. Reverse angles give the same maximum, so each cell also receives the cap of its mirror if that is smaller.

The tool computes the smallest common cap on the missing cells compatible with the scalar conditions in A112 (1). For a genuine curve with certified input bounds, `radius_squared_lower` is a lower bound for the largest squared radius **anywhere in that interval**. A single interval does not isolate the square angle.

* `costs` are the lines whose minimum is the number of cells times the maximal final value as a function of the unknown cap.
* `deleted_capacity` is that maximal final value at cap zero, after dividing by the number of cells.
* `compatible` is false if even an arbitrarily large missing cap cannot account for the stated area.
* `integral_only_lower` drops subadditivity. With `--details` the program also provides the maximizing profile at the threshold.

The example is a rational input testing the recursion. No geometric realization is assumed. The program neither bounds rectangle sizes from a polygon nor evaluates Floer homology.
