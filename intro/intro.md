---
title: "Counting Relativistic Bound States by Parity and Catching the Zero Mode Dive"
author: "Michaël Perreault"
description: "A plain-language companion to the phase-lift bound-state count, analytic diving threshold enclosure, and certified rational bracket for the 1D Dirac kink-well system."
date: "2026-12-31"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Counting relativistic bound states and catching the dive"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** In quantum mechanics, a Dirac particle moving across a topological mass kink traps a famous zero-energy bound state discovered by Jackiw and Rebbi. Adding an attractive electrostatic well pulls that state (and any other trapped states) downward until it dives into the lower sea of negative-energy states, while simultaneously pulling new excited bound states out of the upper continuum. This plain-English introduction explains how a regularized spinor phase angle counts every trapped state by parity, pins down universal analytic bounds on the diving threshold, and certifies the threshold at unit rescaled mass using Lean 4 and exact interval arithmetic.

**Keywords.** Dirac equation, Jackiw-Rebbi zero mode, supercritical diving, phase lift, computer-assisted proof.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822527](https://doi.org/10.5281/zenodo.25822527). Preprint. CC BY 4.0.*

# From the Jackiw-Rebbi zero mode to supercritical diving {#sec.intro}

When a relativistic fermion described by a two-component wavefunction $\psi(x) = (f(x), g(x))^T$ moves in one spatial dimension with a mass profile that changes sign across the origin, $m_0 \tanh(x/L)$, Jackiw and Rebbi [JR76] showed that the kink traps one zero-energy state sitting squarely at energy $E_{\mathrm{phys}} = 0$ in the middle of the mass gap $(-m_0, m_0)$. Without an electrostatic potential, the bare kink model can be solved completely in closed form [CG14].

Switching on an attractive electrostatic well $-V_0\,\mathrm{sech}^2(x/L)$ ($V_0 \ge 0$) breaks the symmetry between positive and negative energies, illustrating the phenomenon of relativistic supercritical diving [DKC00]. Every trapped state is pushed downward as the well deepens: new bound states enter from the upper continuum threshold $+m_0$, while the Jackiw-Rebbi mode itself marches steadily downward until it reaches the lower continuum edge $-m_0$ and dives into the negative-energy sea. Because the mass kink and the electrostatic well enter the Dirac equation in different matrix channels ($\sigma_z$ versus the identity $I$), squaring the operator introduces a derivative commutator proportional to $V_0 \partial_x\,\mathrm{sech}^2(x/L)$ that obstructs the bare Pöschl-Teller reduction.

# Counting every bound state with a single phase angle {#sec.phase}

Rescaling length by $L$ gives dimensionless mass $m = m_0 L > 0$, well strength $v = V_0 L \ge 0$, and energy $E = E_{\mathrm{phys}} L$. Instead of tracking decaying wavefunctions out to $x \to +\infty$ in a finite numerical box, where a state near the edge $-m$ can disappear below a cutoff long before it truly dives, we map the right half-line $x \in [0, \infty)$ onto the finite interval $u = 1 - \tanh(x/L) \in (0, 1]$ and factor out the asymptotic decay rate $u^s$ ($s = \frac{1}{2}\sqrt{m^2 - E^2}$).

Because the remaining spinor profile stays smooth and nonzero all the way to $u = 0$ even at the continuum edges $E = \pm m$, we can track a continuous unwrapped polar angle $\theta(u; E, v)$ of $(f, g)$ across the entire closed energy interval $[-m, m]$. At $x = 0$ ($u = 1$), the reflection-spin symmetry $P\psi(x) = \sigma_x \psi(-x) = (g(-x), f(-x))^T$ forces any bound state to satisfy $f(0) = \pm g(0)$, which happens precisely when the endpoint phase $T(E, v) := \theta(1; E, v)$ hits a parity lattice point $\frac{\pi}{4} + j\frac{\pi}{2}$ ($j \in \mathbb{Z}$, alternating even parity for even $j$ and odd parity for odd $j$). Since $T(E, v)$ increases strictly with both $E$ and $v$, counting every discrete bound state in $(-m, m)$ reduces to counting how many parity lattice points sit strictly inside the open interval $(T(-m, v), T(m, v))$.

![Kink mass and electrostatic well profiles alongside the supercritical dive of the Jackiw-Rebbi zero mode at $m = 1$. Panel (a) shows the antisymmetric mass kink $m\tanh(\xi)$ and the symmetric electrostatic well $-v\,\mathrm{sech}^2(\xi)$ in dimensionless coordinate $\xi = x/L$. Panel (b) tracks the two lowest bound-state branches as $v$ increases: the odd-parity Jackiw-Rebbi mode leaves $E = 0$ at $v = 0$ and dives into the lower continuum $E = -1$ at $v_{\mathrm{crit}}(1) \approx 1.649851$, while an even-parity excited state enters from $E = +1$ and moves downward across the gap.](figures/fig1_intro_dive.pdf)

<!-- audio-description
Two-panel figure. Panel (a) plots the antisymmetric tanh(xi) mass kink and the symmetric -v sech^2(xi) electrostatic well over xi in [-5, 5]. Panel (b) tracks the lowest bound-state energies against well depth v in [0, 2.5], showing the odd-parity Jackiw-Rebbi mode diving monotonically from E = 0 into the lower continuum E = -1 at v_crit near 1.65 while an even-parity excited mode enters from E = +1 and descends across the gap.
-->

Figure 1 contrasts the spatial potential channels with the resulting flow of discrete levels: as the electrostatic well deepens, every branch shifts downward rigidly in energy without crossing neighbors of either parity.

# Universal bounds and a machine-checked threshold {#sec.cert}

At $v = 0$, the Jackiw-Rebbi state sits at $E = 0$ with phase $T(0, 0) = 3\pi/4$ ($j = 1$, odd parity). Tracking where $T(-m, v)$ crosses $3\pi/4$ locates the exact diving threshold $v_{\mathrm{crit}}(m)$ for every kink mass $m > 0$. Two elementary comparison inequalities enclose $v_{\mathrm{crit}}(m)$ between straight lines for all $m > 0$:
$$\frac{\pi}{4} + m \log 2 \le v_{\mathrm{crit}}(m) \le \frac{\pi}{4} + m.$$
At $m = 1$, expanding the threshold spinor as a rational power series around $u = 0$ up to degree $55$ with a geometric majorant $r = 2/3$ at the endpoints $164985/100000$ and $164986/100000$ bounds the omitted infinite tail below $2 \times 10^{-9}$. Combined with the analytic phase monotonicity and residual crossing proved in the paper, Lean 4 (`lean/DiracKinkWell/Basic.lean`, zero `sorry`) and zero-libm C99 interval arithmetic (`code/dirac_cert.c`) certify $1.64985 < v_{\mathrm{crit}}(1) < 1.64986$.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Roman Jackiw and Claudio Rebbi, whose zero-mode construction in *Solitons with fermion number 1/2*, led us to the kink-well phase-lift analysis on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

The full argument, including every theorem, Frobenius regularity proof, Lean 4 certificate, and C99/Python verification check, is given in the accompanying research paper *Parity-Classified Phase-Lift Bound-State Count and Certified Supercritical Diving Threshold for the 1D Dirac Kink-Well System*.

# References {#sec.refs .unnumbered}

**[CG14]** F. Charmchi and S. S. Gousheh, *A Complete Spectral Analysis of the Jackiw-Rebbi Model, Including its Zero Mode*, Phys. Rev. D **89** (2014), 025002, doi:10.1103/PhysRevD.89.025002, arXiv:1402.2444.

**[DKC00]** N. Dombey, P. Kennedy, and A. Calogeracos, *Supercriticality and Transmission Resonances in the Dirac equation*, Phys. Rev. Lett. **85** (2000), 1787-1790, doi:10.1103/PhysRevLett.85.1787, arXiv:hep-th/0007132.

**[JR76]** R. Jackiw and C. Rebbi, *Solitons with fermion number 1/2*, Phys. Rev. D **13** (1976), 3398-3409, doi:10.1103/PhysRevD.13.3398.
