# Parity-Classified Phase-Lift Bound-State Count and Certified Supercritical Diving Threshold for the 1D Dirac Kink-Well System

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31. (DOI: [10.5281/zenodo.25822527](https://doi.org/10.5281/zenodo.25822527))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822527.svg)](https://doi.org/10.5281/zenodo.25822527)

Consider the one-dimensional massive Dirac operator $H = -i\sigma_y \partial_x + m_0 \tanh(x/L)\sigma_z - V_0\,\mathrm{sech}^2(x/L) I$ with rescaled kink mass $m = m_0 L > 0$, electrostatic well coupling $v = V_0 L \ge 0$, and energy $E \in [-m, m]$. Under the regularized half-line coordinate $u = 1 - \tanh(x/L) \in [0, 1]$, we construct the continuous lifted phase $T(E, v)$ of the right-decaying spinor at $x = 0$, prove an exact parity-classified bound-state count, establish a universal analytic enclosure for the diving threshold of the Jackiw-Rebbi zero mode, and certify a tight rational bracket at $m = 1$ in Lean 4 and zero-libm C99 interval arithmetic.

## Main results

- **Endpoint-regularized phase lift and parity count.** Factoring $u^s$ ($s = \frac{1}{2}\sqrt{m^2 - E^2}$) regularizes the Frobenius singularity at $u = 0$ uniformly up to $E = \pm m$. The lifted phase $T(E, v)$ is continuous on $[-m, m] \times [0, \infty)$ and strictly increasing in both $E$ and $v$. Discrete eigenvalues in $(-m, m)$ are simple and in exact bijection with the parity lattice points $\frac{\pi}{4} + j\frac{\pi}{2}$ ($j \in \mathbb{Z}$) strictly inside $(T(-m, v), T(m, v))$, with alternating parity $(-1)^j$ under $P = \Pi\sigma_x$.
- **Jackiw-Rebbi dive and universal analytic enclosure.** The zero mode ($E = 0$ at $v = 0$, $j = 1$) dives into the lower continuum $E = -m$ at the unique threshold $v_{\mathrm{crit}}(m)$ solving $T(-m, v_{\mathrm{crit}}) = 3\pi/4$, which satisfies $\frac{\pi}{4} + m\log 2 \le v_{\mathrm{crit}}(m) \le \frac{\pi}{4} + m$ for all $m > 0$.
- **Certified degree-55 rational bracket at $m = 1$.** Via an exact rational Taylor recurrence with geometric majorant $r = 2/3$ (omitted tail bounded by $8(2/3)^{55} < 2 \times 10^{-9}$), we certify $164985/100000 < v_{\mathrm{crit}}(1) < 164986/100000$.

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `dirac-kink-well-phase-count-diving-threshold.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | a plain-language introduction |
| `lean/` | Lean 4 formalization on Mathlib v4.36.0 plus `Challenge.lean` |
| `code/` | zero-libm C99 interval certifier, Python verification, and figure script |
| `figures/` | the two manuscript figures, as PDF and PNG |
| `results/` | archived outputs of checks, Lean build, C99 parity, and checksums |
| `PROVENANCE.md` | timeline, priority audit record, and authorship |

## Verification

```
pip install -r code/requirements.txt
make check      # SymPy, Fraction, mpmath, RK4 phase-lift, and Galerkin spectral checks
make c99        # zero-libm C99 interval certifier (-O0 == -O2 == UBSan)
make figures    # redraws the figures
make pdf        # builds paper and intro PDFs via mdtexpdf
make lean       # builds DiracKinkWell and runs leanchecker
```

The Lean 4 project (`lean/DiracKinkWell/Basic.lean`) builds with zero `sorry` and standard axioms only, certifying the conditional majorant induction step (`n >= 6, v in [3/2, 2]`), all-degree majorant bounds at `v_L, v_R`, infinite tail bound, exact degree-55 rational partial-sum signs, and abstract `StrictAntiOn` bracket interface. The endpoint Frobenius regularity, ODE comparison, parity count, winding restriction, and instantiation on $3\pi/4 - T(-1, v)$ are proved analytically in `paper.md`.

## Cite as

Michaël Perreault, *Parity-Classified Phase-Lift Bound-State Count and Certified Supercritical Diving Threshold for the 1D Dirac Kink-Well System*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The code and the Lean project are licensed under the MIT License (`LICENSE`).
