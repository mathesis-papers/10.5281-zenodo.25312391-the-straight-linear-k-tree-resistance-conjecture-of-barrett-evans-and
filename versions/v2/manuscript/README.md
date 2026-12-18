# The straight linear k-tree resistance conjecture of Barrett, Evans and Francis: extending the 2-tree and Evans–Hendel 3-tree results

Build the note with `tectonic note.tex` (Tectonic 0.17.0) or run `pdflatex note.tex` twice with a TeX distribution containing Latin Modern, AMS-LaTeX, geometry, booktabs, hyperref and xurl. The bibliography is in `note.tex`.

Run `python3 verify.py` for exact finite comparisons of the grounded vertex Laplacian and cut Gram matrix, defect identities, stabilized moments and two-size inverse-polynomial bounds. The [Lean declaration `LinearKTreeResistance.result`](https://github.com/the-omega-institute/trureturing/blob/a3bd63271ba9a93417e72a1187b62a5e4db94ada/D5/S3/Combinatorics/SpectralGraph/LinearKTreeResistance.lean#L793) proves existence of the unit-conductance Kirchhoff resistance sequence and the increment limit for all fixed positive k. The weighted extension and quantitative estimates are written proofs. The exact-arithmetic comparisons cover the finite cases listed in `check-results.txt`.

Haobo Ma and Wenlin Zhang. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
