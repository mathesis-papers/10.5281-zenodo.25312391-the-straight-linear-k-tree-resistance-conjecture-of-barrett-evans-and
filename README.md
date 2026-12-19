# The straight linear k-tree resistance conjecture of Barrett, Evans and Francis: extending the 2-tree and Evans–Hendel 3-tree results

**Authors:** Haobo Ma, Wenlin Zhang

We extend the k=2 result of Barrett, Evans, and Francis (2017, Theorem 30) and the k=3 theorem of Evans and Hendel (2025, eq. (1)) to every fixed k≥1, establishing Conjecture 44 in §7, p. 20 of arXiv:1712.05883v1. The successive endpoint effective-resistance increments tend to 6/[k(k+1)(2k+1)]. More generally, if edges of length ℓ have conductance w_ℓ, with w_1>0 and the other conductances nonnegative, the limit is 1/∑_{ℓ=1}^k ℓ²w_ℓ. A boundary correction to the affine resistance profile converges exponentially, with an explicit bound obtained by polynomial approximation of a banded matrix inverse.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25312392](https://doi.org/10.5281/zenodo.25312392)
- Concept DOI: [https://doi.org/10.5281/zenodo.25312391](https://doi.org/10.5281/zenodo.25312391)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [linear-k-tree-resistance](https://mathesis-omega-research.apps.chrono-ai.fun/papers/linear-k-tree-resistance?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The straight linear k-tree resistance conjecture of Barrett, Evans and Francis: extending the 2-tree and Evans–Hendel 3-tree results. Mathesis, version 2. https://doi.org/10.5281/zenodo.25312392

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a3bd63271ba9a93417e72a1187b62a5e4db94ada/D5/S3/Combinatorics/SpectralGraph/LinearKTreeResistance.lean#L793) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a3bd63271ba9a93417e72a1187b62a5e4db94ada/D5/S3/Combinatorics/SpectralGraph/LinearKTreeResistance.lean#L793) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
