---
title: "Parity-Classified Phase-Lift Bound-State Count and Certified Supercritical Diving Threshold for the 1D Dirac Kink-Well System"
author: "Michaël Perreault"
description: "We establish a parity-classified phase-lift bound-state count, a universal analytic enclosure for the supercritical diving threshold of the Jackiw-Rebbi zero mode, and a certified rational bracket at unit rescaled mass for the 1D Dirac operator with a hyperbolic-tangent mass kink and an independent sech-squared electrostatic well."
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
header_title: "1D Dirac kink-well phase count and diving threshold"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We analyze the discrete spectrum and supercritical diving of the one-dimensional massive Dirac operator $H = -i\sigma_y \partial_x + m_0 \tanh(x/L)\sigma_z - V_0\,\mathrm{sech}^2(x/L) I$ with rescaled kink mass $m = m_0 L > 0$ and electrostatic well depth $v = V_0 L \ge 0$. Using the compactified half-line coordinate $u = 1 - \tanh(x/L) \in [0, 1]$ and factoring out the Frobenius weight $u^s$ ($s = \frac{1}{2}\sqrt{m^2 - E^2}$), we construct a continuous lifted phase $T(E, v)$ of the Frobenius-selected spinor at $x = 0$ up to both continuum edges $E = \pm m$. We prove that $T(E, v)$ is strictly increasing in both $E$ and $v$, placing the simple discrete eigenvalues in $(-m, m)$ in exact bijection with parity lattice points $\frac{\pi}{4} + j\frac{\pi}{2}$ ($j \in \mathbb{Z}$) strictly inside $(T(-m, v), T(m, v))$, with parity $(-1)^j$ under $P = \Pi\sigma_x$. Consequently, the Jackiw-Rebbi zero mode ($j = 1$) dives into the lower continuum $E = -m$ at a unique threshold $v_{\mathrm{crit}}(m)$ obeying $\frac{\pi}{4} + m\log 2 \le v_{\mathrm{crit}}(m) \le \frac{\pi}{4} + m$ for all $m > 0$. At $m = 1$, a degree-55 rational Taylor recurrence with geometric majorant $r = 2/3$ at $v_L = 164985/100000$ and $v_R = 164986/100000$, formalized in Lean 4 on Mathlib (`lean/DiracKinkWell/Basic.lean`) alongside an abstract bracket interface and cross-checked in zero-libm C99 interval arithmetic, certifies $164985/100000 < v_{\mathrm{crit}}(1) < 164986/100000$.

**Keywords.** Dirac operator, Jackiw-Rebbi zero mode, supercritical diving, phase lift, parity lattice, computer-assisted proof, Lean 4.

**MSC 2020.** 34L40 (primary); 34B24, 81Q10, 65G20 (secondary).

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822527](https://doi.org/10.5281/zenodo.25822527). Preprint. CC BY 4.0.*

```{=latex}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
```

# Introduction {#sec.intro}

## Motivation and prior work {#sec.motivation}

One-dimensional massive Dirac operators with sign-changing mass profiles and localized electrostatic wells arise in relativistic zero-mode models and supercriticality [JR76, Tha92, DKC00]. In the absence of an electrostatic potential ($V_0 = 0$), the massive kink operator $-i\sigma_y \partial_x + m_0 \tanh(x/L)\sigma_z$ admits the celebrated Jackiw-Rebbi zero-energy bound state $\psi_0(x) \propto \mathrm{sech}^{m_0 L}(x/L)\,(1, -1)^T$ [JR76], and its complete bound and scattering spectrum is explicitly solvable in terms of hypergeometric functions [CG14]. When an attractive electrostatic well $-V_0\,\mathrm{sech}^2(x/L) I$ ($V_0 > 0$) is superimposed with independent kink mass $m_0$ and well depth $V_0$ at a common length scale $L > 0$, squaring the first-order Dirac system introduces a non-vanishing commutator proportional to $V_0 \partial_x\,\mathrm{sech}^2(x/L)$ that obstructs the bare Pöschl-Teller reduction. Related models treat scalar-vector kink mixing with algebraically linked profiles [CdC15] or constant-mass electrostatic $\mathrm{sech}^2$ waveguides solved via confluent Heun or spheroidal functions [HP17], while finite-range electrostatic supercriticality is studied via transmission resonances in [DKC00].

General phase-counting, renormalized oscillation, and parity-resolved relativistic Levinson methods for one-dimensional Dirac operators are well established [Tes98, Tes09, MDW06, Mis14]; those works treat Wronskian spectral shifts, scattering phase increments, or finite-range exterior matching rather than an endpoint-regularized Frobenius phase lift at the spatial origin for an unbounded kink-well profile. Specifically, [CG14] maps the bare kink via $(1-\tanh)/2$ and obtains the strict gap-state count $2\lceil m \rceil - 1$ by enforcing normalizable decay, [DKC00] matches exterior parity spinors at threshold, and [HP17, Eq. (27)] recovers the limiting zero-mass half-line area threshold $v = \pi/4$ for the $\mathrm{sech}^2$ electrostatic well. A cross-family literature audit conducted on 30 December 2026 inspecting [CG14, CdC15, HP17, DKC00, Tes98, Mis14] and the abstract of [MDW06] (with OpenAlex partially rate-limited and Zenodo intermittently timing out during automated queries) found no prior proof establishing the endpoint-regularized Frobenius phase-lift bijection for the coupled $(\tanh, \mathrm{sech}^2)$ kink-well system, the universal positive-mass enclosure $\frac{\pi}{4} + m\log 2 \le v_{\mathrm{crit}}(m) \le \frac{\pi}{4} + m$, or the certified degree-55 rational threshold bracket at $m = 1$.

In numerical box truncations that merely filter eigenvalues away from the continuum edges $|E| < m - \delta$, the vanishing of a bound state near $-m$ cannot distinguish genuine supercritical diving at $E = -m$ from slow numerical drift, nor identify which parity sector crosses first when $m > 1$ admits lower negative-energy bound states. This paper resolves the spectral counting and diving problem for the kink-well model on the full line $\mathbb{R}$ through three main theorems.

## Main results {#sec.results}

After rescaling $\xi = x/L$, $m = m_0 L > 0$, $v = V_0 L \ge 0$, and $E = E_{\mathrm{phys}} L \in [-m, m]$, we map the right half-line $\xi \in [0, \infty)$ onto $u = 1 - \tanh\xi \in (0, 1]$ and work with the continuous lifted phase $\theta(u; E, v)$ of the Frobenius-selected spinor $(f, g) = r(\cos\theta, \sin\theta)$ anchored at $\theta(0; E, v) = \pi - \arctan\sqrt{(m-E)/(m+E)} \in [\pi/2, \pi]$. Writing $T(E, v) := \theta(1; E, v)$ for the lifted phase at $x = 0$ ($u = 1$), our results are as follows.

```{=latex}
\begin{theorem}[Endpoint-regularized phase lift and exact parity bound-state count]\label{thm.count}
For every $m > 0$, the lifted phase $T(E, v) := \theta(1; E, v)$ extends continuously to $[-m, m] \times [0, \infty)$ and is strictly increasing in both $E$ and $v$. For each fixed $v \ge 0$, the discrete eigenvalues of $HL$ in the spectral gap $(-m, m)$ are simple and in exact bijection with the parity lattice points
\[
\Theta_j := \frac{\pi}{4} + j \frac{\pi}{2} \qquad (j \in \mathbb{Z})
\]
strictly inside the open interval $(T(-m, v), T(m, v))$. The eigenfunction corresponding to $\Theta_j$ has definite parity $(-1)^j$ under $P := \Pi\sigma_x$ (even for $j$ even, odd for $j$ odd).
\end{theorem}
```

<!-- statement
id: thm-count
label: PROVED
-->

Notice that Theorem 1.1 requires $\Theta_j$ to lie *strictly* inside $(T(-m, v), T(m, v))$. At integer $m = 1$ and $v = 0$, the exact threshold solutions $(f(u), g(u)) = (u/2, 1 - u/2)$ at $E = -1$ and $(u/2 - 1, -u/2)$ at $E = +1$ are bounded on $\mathbb{R}$ and satisfy $T(-1, 0) = \pi/4 = \Theta_0$ and $T(1, 0) = 5\pi/4 = \Theta_2$, yet neither is square-integrable; excluding the endpoints $T(\pm m, v)$ omits both non-$L^2$ half-bound resonances automatically (reconciling the strict bound-state count $2\lceil m \rceil - 1 = 1$ at $m = 1, v = 0$ [CG14]).

```{=latex}
\begin{theorem}[Labeled Jackiw-Rebbi dive and universal analytic enclosure]\label{thm.dive}
At $v = 0$, the Jackiw-Rebbi zero mode lies at $E = 0$ with $j = 1$ (odd parity under $P$, $T(0, 0) = 3\pi/4$). For every $m > 0$, this branch $E_1(v)$ decreases strictly and continuously with $v$ on $[0, v_{\mathrm{crit}}(m))$ and dives into the lower continuum $\lim_{v \uparrow v_{\mathrm{crit}}(m)} E_1(v) = -m$ at a unique critical coupling $v_{\mathrm{crit}}(m) > 0$ solving $T(-m, v_{\mathrm{crit}}(m)) = 3\pi/4$ (and is absent from $(-m, m)$ for all $v \ge v_{\mathrm{crit}}(m)$), obeying the universal analytic enclosure
\[
\frac{\pi}{4} + m \log 2 \le v_{\mathrm{crit}}(m) \le \frac{\pi}{4} + m \qquad \text{for all } m > 0.
\]
\end{theorem}
```

<!-- statement
id: thm-dive
label: PROVED
certificate: [results/c99_cert.txt]
-->

To demonstrate that the phase-lift criterion yields sharp, machine-checked rational bounds without floating-point root-finding uncertainty, we certify $v_{\mathrm{crit}}(1)$ via an exact degree-55 rational Taylor recurrence around $u = 0$.

```{=latex}
\begin{theorem}[Certified rational bracket at $m = 1$]\label{thm.cert}
At $m = 1$ and $E = -1$, the Frobenius-selected spinor $(f, g)$ with $(f(0), g(0)) = (0, 1)$ and auxiliary ratio $z(u) = g(u)/(2 - u)$ has Taylor expansion $f(u) = \sum_{n=0}^\infty f_n u^n$, $g(u) = \sum_{n=0}^\infty g_n u^n$, $z(u) = \sum_{n=0}^\infty z_n u^n$ generated by $f_0 = 0$, $g_0 = 1$, $z_0 = 1/2$, and
\[
(n+1)f_{n+1} = z_n - v g_n, \qquad (n+1)g_{n+1} = v f_n - f_{n+1}, \qquad z_{n+1} = \frac{z_n + g_{n+1}}{2}.
\]
The conditional inductive step preserving $|f_n|, |g_n| \le 2(2/3)^n$ and $|z_n| \le 4(2/3)^n$ holds for every $v \in [3/2, 2]$ and $n \ge 6$. At the bracket endpoints $v_L = 164985/100000$ and $v_R = 164986/100000$, the bounds $|f_n|, |g_n| \le 2(2/3)^n$ and $|z_n| \le 4(2/3)^n$ hold for all $n \ge 0$, so the omitted tail at degree $55$ is bounded by $8(2/3)^{55} < 2 \times 10^{-9}$. Evaluating the degree-$55$ partial sums certifies $f(1) + g(1) > 0$ at $v_L$ and $f(1) + g(1) < 0$ at $v_R$ with zero winding ambiguity, establishing
\[
\frac{164985}{100000} < v_{\mathrm{crit}}(1) < \frac{164986}{100000}.
\]
\end{theorem}
```

<!-- statement
id: thm-cert
label: PROVED
certificate: [results/c99_cert.txt]
-->

Figure 1 illustrates the phase-lift curves $T(E, v)/\pi$ crossing the alternating parity lattice lines $\Theta_j/\pi$ alongside the parity-labeled bound-state branches $E_n(v)$ at $m = 1$ estimated via spectral Galerkin diagonalization.

![Parity-classified phase lift and discrete spectrum at $m = 1$. Panel (a) displays the continuous lifted phase $T(E, v)/\pi$ across $E \in \lbrack -1, 1 \rbrack$ for six values of the well coupling $v$, intersecting the horizontal odd-parity (dashed gray) and even-parity (dotted teal) lattice lines $\Theta_j/\pi = \frac{1}{4} + \frac{j}{2}$ at the Galerkin eigenvalue estimates (filled circles) and the Jackiw-Rebbi zero mode at $(v = 0, E = 0)$ (black square). Panel (b) tracks the corresponding parity-labeled bound-state energies $E(v)$ from spectral Galerkin diagonalization, showing the $j = 1$ odd-parity Jackiw-Rebbi branch diving into the lower continuum at the certified threshold $v_{\mathrm{crit}}(1) \in (1.64985, 1.64986)$ (red diamond).](figures/fig1_phase_lift_and_parity.pdf)

<!-- audio-description
Two-panel figure at unit rescaled mass m = 1. Panel (a) plots the lifted phase T(E, v)/pi against energy E in [-1, 1] for six values of v from 0.0 to 2.5, with each curve rising monotonically across horizontal odd-parity (j = 1, 3) and even-parity (j = 2, 4) lattice lines and marked by filled circles at the crossings plus a black square at (0, 0.75). Panel (b) plots the bound-state energy branches E(v) against well strength v in [0, 2.6], showing the j = 1 odd-parity Jackiw-Rebbi branch descending monotonically from (0, 0) to the lower continuum boundary E = -1 at the certified vertical dashed threshold v_crit(1) between 1.64985 and 1.64986, while higher even and odd branches descend from the upper continuum E = +1.
-->

In Figure 1(a), increasing $v$ shifts the phase curve upward without reversing its strict monotonicity in $E$, so every parity intersection marches monotonically toward $E = -1$ until it crosses the lower continuum edge. Section 2 turns this geometric picture into an exact self-adjoint spectral analysis.

# Operator setting, endpoint regularization, and phase lift {#sec.lift}

## Self-adjointness, parity decomposition, and compactified coordinates {#sec.coords}

Fix $L > 0$. In units where $\hbar = c = 1$ and using the real representation $\sigma_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, $-i\sigma_y = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, $\sigma_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, the Hamiltonian
$$H = -i\sigma_y \partial_x + m_0 \tanh(x/L)\sigma_z - V_0\,\mathrm{sech}^2(x/L) I$$
acts as an unbounded self-adjoint operator on $H^1(\mathbb{R}, \mathbb{C}^2) \subset L^2(\mathbb{R}, \mathbb{C}^2)$ because Fourier transformation turns $-i\sigma_y \partial_x$ into multiplication by the Hermitian matrix $k\sigma_y$ on $H^1(\mathbb{R}, \mathbb{C}^2)$ and the potential matrix is bounded and Hermitian [Tha92]. Rescaling $\xi = x/L$, $m = m_0 L > 0$, $v = V_0 L \ge 0$, and $E = E_{\mathrm{phys}} L$, the eigenvalue problem $HL\psi = E\psi$ for $\psi(\xi) = (f(\xi), g(\xi))^T$ reads
$$\begin{aligned}
-g'(\xi) + (m\tanh\xi - v\,\mathrm{sech}^2\xi) f(\xi) &= E f(\xi),\\
f'(\xi) - (m\tanh\xi + v\,\mathrm{sech}^2\xi) g(\xi) &= E g(\xi).
\end{aligned} \tag{1}$$
To determine $\sigma_{\mathrm{ess}}(HL)$ cleanly despite the two distinct asymptotic mass limits $\tanh(\xi) \to \pm 1$, write $D := -i\sigma_y \partial_\xi + m\tanh(\xi)\sigma_z$. On $H^2(\mathbb{R}, \mathbb{C}^2)$, squaring gives
$$D^2 = (-\partial_\xi^2 + m^2)I + (m\sigma_x - m^2 I)\mathrm{sech}^2(\xi).$$
Because $\mathrm{sech}^2(\xi) \to 0$ exponentially as $|\xi| \to \infty$, the multiplication term $(m\sigma_x - m^2 I)\mathrm{sech}^2(\xi)$ is $(-\partial_\xi^2 + m^2)I$-compact by local Rellich compactness and small tails [Tes09], so $\sigma_{\mathrm{ess}}(D^2) = [m^2, \infty)$. Since $\sigma_x D \sigma_x = -D$ makes $\sigma(D)$ symmetric about zero, spectral mapping gives $\sigma_{\mathrm{ess}}(D) = (-\infty, -m] \cup [m, \infty)$. Finally, $-v\,\mathrm{sech}^2(\xi)I$ is $D$-compact by the same argument, so Weyl's theorem yields $\sigma_{\mathrm{ess}}(HL) = (-\infty, -m] \cup [m, \infty)$ [Tha92, Tes09]. Moreover, defining the unitary reflection $(\Pi\psi)(\xi) := \psi(-\xi)$ and parity involution $P := \Pi\sigma_x$, we have $\Pi \partial_\xi \Pi = -\partial_\xi$, $\sigma_x \sigma_y \sigma_x = -\sigma_y$, $\Pi \tanh(\xi) \Pi = -\tanh(\xi)$, $\sigma_x \sigma_z \sigma_x = -\sigma_z$, and $\Pi\,\mathrm{sech}^2(\xi)\,\Pi = \mathrm{sech}^2(\xi)$, whence $[HL, P] = 0$ and $P^2 = I$.

On the right half-line $\xi \in [0, \infty)$, introduce the compactified coordinate
$$u := 1 - \tanh\xi \in (0, 1], \qquad \frac{du}{d\xi} = -\mathrm{sech}^2\xi = -u(2 - u), \qquad \tanh\xi = 1 - u,$$
with $u = 1$ at the spatial origin $\xi = 0$ and $u \to 0^+$ as $\xi \to +\infty$. Using $\partial_\xi = -u(2-u)\partial_u$, system (1) becomes
$$\begin{aligned}
f'(u) &= -\left(v + \frac{E + m(1 - u)}{u(2 - u)}\right) g(u),\\
g'(u) &= \left(v + \frac{E - m(1 - u)}{u(2 - u)}\right) f(u).
\end{aligned} \tag{2}$$
Since $d\xi = -\frac{du}{u(2-u)}$, reversing integration limits from $\xi \in [0, \infty)$ to $u \in (0, 1]$ shows that a real solution $(f, g)$ on $(0, 1]$ belongs to $L^2((0, \infty), d\xi; \mathbb{C}^2)$ if and only if
$$\int_0^\infty (|f(\xi)|^2 + |g(\xi)|^2)\,d\xi = \int_0^1 \frac{|f(u)|^2 + |g(u)|^2}{u(2 - u)}\,du < \infty. \tag{3}$$
Writing a real nonzero spinor $(f(u), g(u)) = r(u)(\cos\theta(u), \sin\theta(u))$ with $r(u) > 0$, differentiating $\theta$ along (2) via $\theta' = (f g' - g f')/(f^2 + g^2)$ gives the scalar phase equation
$$\theta'(u) = v + \frac{E - m(1 - u)\cos(2\theta(u))}{u(2 - u)}, \tag{4}$$
and at the lower continuum edge $E = -m$, shifting $\alpha(u) := \theta(u) - \pi/2$ transforms (2) and (4) to
$$f'(u) = \left(\frac{m}{2 - u} - v\right) g(u), \qquad g'(u) = \left(v - \frac{m}{u}\right) f(u), \tag{5}$$
$$\alpha'(u) = v - \frac{m\cos^2\alpha(u)}{2 - u} - \frac{m\sin^2\alpha(u)}{u}. \tag{6}$$

## Endpoint Frobenius regularity up to $E = \pm m$ {#sec.frobenius}

To pass continuously to the continuum thresholds $E = \pm m$ without losing control of the $1/u$ singularity in (2), we factor out the Frobenius exponent $s := \frac{1}{2}\sqrt{m^2 - E^2} \ge 0$.

```{=latex}
\begin{lemma}[Uniform Frobenius analyticity and uniqueness of the selected branch]\label{lem.frob}
Fix $m > 0$ and $(E, v) \in [-m, m] \times [0, \infty)$, and let $s := \frac{1}{2}\sqrt{m^2 - E^2} \ge 0$. Define the normalized endpoint vector $y_0(E) := (\cos\theta_0(E), \sin\theta_0(E))^T$ with $\theta_0(E) := \pi - \arctan\sqrt{\frac{m-E}{m+E}} \in [\pi/2, \pi]$ (understood as $\theta_0(-m) = \pi/2$ and $\theta_0(m) = \pi$). Then:
\begin{enumerate}[label=(\arabic*)]
\item System (2) admits a unique solution of the form $(f(u), g(u))^T = u^s Y(u; E, v)$ where $Y(u; E, v) = \sum_{n=0}^\infty y_n(E, v) u^n$ is analytic in $u$ on the disk $|u| < 2$ with $Y(0; E, v) = y_0(E)$. For any $V_{\max} > 0$ and $R \in (1, 2)$, the coefficients satisfy uniform geometric bounds $\|y_n(E, v)\| \le C_0 R^{-n}$ on $[-m, m] \times [0, V_{\max}]$, so $Y(u; E, v)$ and $\partial_u Y(u; E, v)$ are jointly continuous on $[0, 1] \times [-m, m] \times [0, \infty)$.
\item $Y(u; E, v) \neq (0, 0)$ for all $u \in [0, 1]$, yielding a unique continuous phase lift $\theta(u; E, v)$ of $Y(u; E, v)$ on $[0, 1]$ satisfying $\theta(0; E, v) = \theta_0(E)$ and (4) on $(0, 1]$, with $\theta \in C^1([0, 1])$ for each fixed $(E, v)$.
\item For $|E| < m$ ($s > 0$), a nontrivial solution of (2) belongs to $L^2((0, \infty), d\xi; \mathbb{C}^2)$ if and only if it is a scalar multiple of $u^s Y(u; E, v)$. Every eigenvalue of $HL$ in $(-m, m)$ is therefore simple. At $E = \pm m$ ($s = 0$), neither $Y(u; \pm m, v)$ nor any linear combination with the independent logarithmic companion solution belongs to $L^2((0, \infty), d\xi; \mathbb{C}^2)$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-frob
label: PROVED
-->

```{=latex}
\begin{proof}
Using the partial fractions $\frac{1}{u(2-u)} = \frac{1}{2u} + \frac{1}{2(2-u)}$ and $\frac{1-u}{u(2-u)} = \frac{1}{2u} - \frac{1}{2(2-u)}$, system (2) takes the regular-singular form $u \frac{d}{du}\Phi = A(u; E, v)\Phi$, where
\[
A(u; E, v) = R_0(E) + u v J + \frac{u}{2(2 - u)} M_1(E),
\]
with $R_0(E) := -\frac{1}{2}\begin{pmatrix} 0 & m+E \\ m-E & 0 \end{pmatrix}$, $J := \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, and $M_1(E) := \begin{pmatrix} 0 & m-E \\ m+E & 0 \end{pmatrix}$. Direct multiplication gives $R_0(E)^2 = s^2 I$, so the eigenvalues of $R_0(E)$ are $+s$ and $-s$. At $E \in (-m, m)$, $\cos\theta_0(E) = -\sqrt{\frac{m+E}{2m}}$ and $\sin\theta_0(E) = \sqrt{\frac{m-E}{2m}}$, which satisfies $R_0(E) y_0(E) = s\,y_0(E)$, and both formulas extend continuously to $y_0(-m) = (0, 1)^T$ and $y_0(m) = (-1, 0)^T$ (where $R_0(\pm m)$ are nilpotent with $s = 0$).

Substituting $\Phi(u) = u^s \sum_{n=0}^\infty y_n u^n$ and $\frac{u}{2-u} = \sum_{k=1}^\infty 2^{-k} u^k$, the $n = 0$ equation reads $(s I - R_0(E)) y_0 = 0$, while for every $n \ge 1$,
\[
((n + s)I - R_0(E)) y_n = v J y_{n-1} + \frac{1}{2} \sum_{k=1}^n 2^{-k} M_1(E) y_{n-k}.
\]
Because $R_0(E)^2 = s^2 I$, we have the exact inverse
\[
((n + s)I - R_0(E))^{-1} = \frac{(n + s)I + R_0(E)}{n(n + 2s)},
\]
whose operator norm is at most $\frac{n + s + m}{n(n + 2s)} \le \frac{1 + m}{n}$ uniformly for all $s \ge 0$ and $E \in [-m, m]$ (since $\|R_0(E)\| \le m$). Using $\|M_1(E)\| \le 2m$, we obtain for all $v \in [0, V_{\max}]$ and $n \ge 1$:
\[
\|y_n\| \le \frac{1 + m}{n} \left( V_{\max} \|y_{n-1}\| + m \sum_{k=1}^n 2^{-k} \|y_{n-k}\| \right).
\]
Fix any $R \in (1, 2)$, set $N_0 := \lceil (1 + m)(V_{\max} R + \frac{m R}{2 - R}) \rceil$, and let $C_0 := \sup_{(E, v) \in [-m, m] \times [0, V_{\max}]} \max_{0 \le j < N_0} R^j \|y_j(E, v)\| < \infty$ (finite by continuity of the finite initial recursion on the compact parameter rectangle). Inductively, for every $n \ge N_0$,
\[\begin{aligned}
\|y_n\| &\le \frac{1 + m}{n} C_0 R^{-n} \left( V_{\max} R + m \sum_{k=1}^n \left(\frac{R}{2}\right)^k \right)\\
&\le \frac{1 + m}{N_0}\left(V_{\max} R + \frac{m R}{2 - R}\right) C_0 R^{-n} \le C_0 R^{-n}.
\end{aligned}\]
Hence $\|y_n(E, v)\| \le C_0 R^{-n}$ for all $n \ge 0$ uniformly on $[-m, m] \times [0, V_{\max}]$, so $Y(u; E, v)$ and its termwise derivative $\partial_u Y(u; E, v)$ converge uniformly on every closed disk $|u| \le \rho < R$ (and letting $R \uparrow 2$, on $|u| \le \rho < 2$), establishing joint continuity on $[0, 1] \times [-m, m] \times [0, \infty)$ and uniqueness of the analytic expansion, proving (1).

For (2), if $Y(u_0; E, v) = 0$ at some $u_0 \in (0, 1]$, then $\Phi(u) = u^s Y(u; E, v)$ would solve the regular linear ODE (2) on $(0, 1]$ with $\Phi(u_0) = 0$, forcing $\Phi \equiv 0$ on $(0, 1]$ and contradicting $\|Y(0)\| = \|y_0(E)\| = 1$. Hence $Y(u; E, v) \neq (0, 0)$ everywhere on $[0, 1]$. Lifting the unit vector $Y(u; E, v)/\|Y(u; E, v)\|$ continuously from $\theta_0(E)$ on the contractible domain $[0, 1] \times [-m, m] \times [0, \infty)$ uniquely defines $\theta(u; E, v)$, with $\theta \in C^1([0, 1])$ because $Y$ is $C^1$ in $u$ up to $u = 0$ and nonvanishing.

For (3), when $|E| < m$ we have $s > 0$, so $\int_0^1 u^{2s-1} \|Y(u)\|^2\,du < \infty$ puts $u^s Y(u)$ in $L^2((0, \infty), d\xi)$ by (3). Because the coefficient matrix of (2) has trace zero, any linearly independent solution $\Phi_2$ pairs with $\Phi_1 = u^s Y$ to give a nonzero constant Wronskian $W = f_1 g_2 - g_1 f_2 \neq 0$, forcing $\|\Phi_2(u)\| \ge |W| / \|u^s Y(u)\| \ge c\,u^{-s}$ near $u = 0$, which fails (3) since $\int_0^1 u^{-2s-1}\,du = \infty$. At $E = \pm m$ ($s = 0$), the selected branch $Y(u)$ has $\|Y(0)\| = 1$ while any independent companion satisfies $\|\Phi_2(u)\| \ge |W|/\|Y(u)\| \ge c > 0$ near $u = 0$ (since $Y$ is bounded and $W = f_1 g_2 - g_1 f_2 \neq 0$ is constant), so every nontrivial linear combination $c_1 Y + c_2 \Phi_2$ is bounded away from zero on some $(0, \delta)$ (using $Y(0) \neq 0$ when $c_2 = 0$ and the Wronskian lower bound on $c_1 Y + c_2 \Phi_2$ when $c_2 \neq 0$) and fails (3) because $\int_0^\delta \frac{du}{u(2-u)} = \infty$. Finally, for $|E| < m$, if $HL\psi = E\psi$ had two linearly independent $L^2(\mathbb{R})$ eigenfunctions, a nontrivial combination would vanish at $x = 0$, forcing it to vanish identically on $(0, \infty)$ and $(-\infty, 0)$; thus every gap eigenvalue is simple.
\end{proof}
```

## Monotonicity and proof of Theorem 1.1 {#sec.proof1}

```{=latex}
\begin{proof}[Proof of Theorem~\ref{thm.count}]
By Lemma~\ref{lem.frob}, $T(E, v) = \theta(1; E, v)$ is continuous on $[-m, m] \times [0, \infty)$. To prove strict monotonicity in $E$, fix $v \ge 0$ and $-m \le E_1 < E_2 \le m$. Because $\theta_0(E) = \pi - \arctan\sqrt{(m-E)/(m+E)}$ is strictly increasing on $[-m, m]$, we have $\theta(0; E_1, v) < \theta(0; E_2, v)$. If there were a first contact point $u_* \in (0, 1]$ where $\theta(u_*; E_1, v) = \theta(u_*; E_2, v) = \theta_*$, then $\theta(u; E_2, v) > \theta(u; E_1, v)$ for all $u \in [0, u_*)$ would force $\theta'(u_*; E_2, v) - \theta'(u_*; E_1, v) \le 0$. Yet by (4),
\[
\theta'(u_*; E_2, v) - \theta'(u_*; E_1, v) = \frac{E_2 - E_1}{u_*(2 - u_*)} > 0,
\]
a contradiction. Thus $T(E_1, v) < T(E_2, v)$.

To prove strict monotonicity in $v$, fix $E \in [-m, m]$ and $0 \le v_1 < v_2$. Here $\theta(0; E, v_1) = \theta(0; E, v_2) = \theta_0(E)$. From Lemma~\ref{lem.frob}(1)-(2), $\theta(u; E, v)$ is $C^1$ on $[0, 1]$ up to $u = 0$. Setting $q := J y_0 = (-\sin\theta_0, \cos\theta_0)^T$, trace-zero symmetry gives $q^T R_0(E) = -s\,q^T$ and direct multiplication gives $q^T M_1(E) y_0 = 2E$. Projecting $((1+s)I - R_0(E))y_1 = (v J + \frac{1}{4} M_1(E)) y_0$ onto $q^T$ yields $(1 + 2s)\,q^T y_1 = v + E/2$, i.e.,
\[
\theta'(0; E, v) = q^T y_1(E, v) = \frac{v + E/2}{1 + 2s} \qquad \text{for all } E \in [-m, m]
\]
(at the edges $s = 0$, this matches $f'(0) = (m/2 - v)g(0)$ with $g(0) = 1$ at $E = -m$, and $g'(0) = (v + m/2)f(0)$ with $f(0) = -1$ at $E = +m$). Consequently, $\theta'(0; E, v_2) - \theta'(0; E, v_1) = \frac{v_2 - v_1}{1 + 2s} > 0$, so $\theta(u; E, v_2) > \theta(u; E, v_1)$ for all sufficiently small $u > 0$. If a first contact occurred at $u_* \in (0, 1]$, (4) would give $\theta'(u_*; E, v_2) - \theta'(u_*; E, v_1) = v_2 - v_1 > 0$, again impossible. Hence $T(E, v_1) < T(E, v_2)$.

Now fix $v \ge 0$. Suppose $E \in (-m, m)$ is a discrete eigenvalue of $HL$ with real eigenfunction $\psi \in L^2(\mathbb{R}, \mathbb{C}^2)$ (choosing a real representative since (1) has real coefficients). Since $E$ is simple by Lemma~\ref{lem.frob}(3) and $[HL, P] = 0$ with $P^2 = I$, we must have $P\psi = \sigma \psi$ for some $\sigma \in \{+1, -1\}$, meaning $(g(-\xi), f(-\xi)) = \sigma (f(\xi), g(\xi))$. By Lemma~\ref{lem.frob}(3), the restriction of $\psi$ to $\xi \ge 0$ is a nonzero scalar multiple of $u^s Y(u; E, v)$, so at the spatial origin $\xi = 0$ ($u = 1$) we obtain $g(0) = \sigma f(0)$, i.e., $\sin T(E, v) = \sigma \cos T(E, v)$. When $\sigma = +1$ (even parity), this holds if and only if $T(E, v) = \frac{\pi}{4} + 2k\frac{\pi}{2}$ ($j = 2k$ even); when $\sigma = -1$ (odd parity), if and only if $T(E, v) = \frac{\pi}{4} + (2k + 1)\frac{\pi}{2}$ ($j = 2k + 1$ odd). Conversely, if $T(E, v) = \Theta_j = \frac{\pi}{4} + j\frac{\pi}{2}$ for some $E \in (-m, m)$ and $j \in \mathbb{Z}$, extending the right $L^2$ spinor $(f(\xi), g(\xi))$ to $\xi < 0$ by $(f(\xi), g(\xi)) := (-1)^j (g(-\xi), f(-\xi))$ matches continuously at $\xi = 0$ (since $f(0) = (-1)^j g(0)$) and satisfies (1) in $H^1(\mathbb{R}, \mathbb{C}^2)$, giving an $L^2$ eigenfunction of parity $(-1)^j$. Because $E \mapsto T(E, v)$ is continuous and strictly increasing from $(-m, m)$ onto $(T(-m, v), T(m, v))$, each $\Theta_j \in (T(-m, v), T(m, v))$ corresponds to a unique eigenvalue $E_j(v) \in (-m, m)$, establishing the exact bijection.
\end{proof}
```

# Jackiw-Rebbi diving threshold and rational certificate {#sec.dive}

## Universal analytic enclosure (Proof of Theorem 1.2) {#sec.proof2}

```{=latex}
\begin{proof}[Proof of Theorem~\ref{thm.dive}]
At $v = 0$ and $E = 0$, we have $\theta_0(0) = \pi - \arctan(1) = 3\pi/4$, where $\cos(2\theta_0) = \cos(3\pi/2) = 0$. Therefore the constant function $\theta(u; 0, 0) \equiv 3\pi/4$ lifts the normalized bare Jackiw-Rebbi spinor $[u(1-u/2)]^{m/2}(-1, 1)^T/\sqrt{2}$ (which solves (2) and satisfies $u^{-m/2}\Phi(u)\big|_{u=0} = y_0(0) = (-1, 1)^T/\sqrt{2}$ identically for every $m > 0$) and solves (4) on $(0, 1]$, giving $T(0, 0) = 3\pi/4 = \Theta_1$, which identifies the Jackiw-Rebbi zero mode as the $j = 1$ odd-parity branch.

At $E = -m$, recall $\alpha(u; v) := \theta(u; -m, v) - \pi/2$, which satisfies $\alpha(0; v) = 0$ and (6). When $v = 0$, (6) gives $\alpha'(u; 0) = -\frac{m\cos^2\alpha}{2-u} - \frac{m\sin^2\alpha}{u} \le 0$ for all $u \in (0, 1]$ with $\alpha'(0; 0) = -m/2 < 0$, so $\alpha(1; 0) < 0$ and $T(-m, 0) < \pi/2 < 3\pi/4$.

For the upper bound on $v_{\mathrm{crit}}(m)$, let $h := \pi/4$ and take $v \ge h + m$. Consider the linear comparison function $\underline{\alpha}(u) := h u$ on $[0, 1]$. Because $\frac{d^2}{du^2}\sin^2(h u) = 2h^2 \cos(2h u) \ge 0$ for $u \in [0, 1]$ (where $2h u = \frac{\pi}{2} u \in [0, \pi/2]$), the function $u \mapsto \sin^2(h u)$ is convex on $[0, 1]$ and matches $u/2$ at $u = 0$ and $u = 1$, giving $\sin^2(h u) \le u/2$ for all $u \in [0, 1]$. Consequently, for every $u \in (0, 1]$,
\[
\frac{\cos^2(h u)}{2 - u} + \frac{\sin^2(h u)}{u} = \frac{1}{2 - u} + \frac{2(1 - u)}{u(2 - u)}\sin^2(h u) \le \frac{1}{2 - u} + \frac{1 - u}{2 - u} = 1.
\]
Thus $\underline{\alpha}(u)$ satisfies $\underline{\alpha}(0) = 0$ and
\[
\underline{\alpha}'(u) = h \le v - m \le v - m\left(\frac{\cos^2\underline{\alpha}(u)}{2 - u} + \frac{\sin^2\underline{\alpha}(u)}{u}\right) \qquad \forall u \in (0, 1].
\]
Moreover, $\alpha'(0; v) = v - m/2 > h = \underline{\alpha}'(0)$, so $\alpha(u; v) > \underline{\alpha}(u)$ for small $u > 0$. At any first contact $u_* \in (0, 1]$ where $\alpha(u_*; v) = \underline{\alpha}(u_*)$, the differential inequality gives $\alpha'(u_*; v) \ge \underline{\alpha}'(u_*)$ (strictly when $u_* < 1$ because $v - m \ge h$ and $\frac{\cos^2(h u_*)}{2-u_*} + \frac{\sin^2(h u_*)}{u_*} < 1$ on $(0, 1)$), ruling out any crossing below $\underline{\alpha}$. Hence $\alpha(1; v) \ge \underline{\alpha}(1) = \pi/4$, i.e., $T(-m, \frac{\pi}{4} + m) \ge \frac{3\pi}{4}$. Since $v \mapsto T(-m, v)$ is continuous and strictly increasing by Theorem~\ref{thm.count}, there exists a unique $v_{\mathrm{crit}}(m) \in (0, \frac{\pi}{4} + m]$ solving $T(-m, v_{\mathrm{crit}}(m)) = 3\pi/4$.

For the branch trajectory, note that $T(m, v) \ge T(m, 0) > T(0, 0) = \Theta_1$ for all $v \ge 0$, while $T(-m, v) < \Theta_1$ for $0 \le v < v_{\mathrm{crit}}(m)$ and $T(-m, v) \ge \Theta_1$ for $v \ge v_{\mathrm{crit}}(m)$. Thus $\Theta_1 \in (T(-m, v), T(m, v))$ holds if and only if $v \in [0, v_{\mathrm{crit}}(m))$, defining a unique branch $E_1(v) \in (-m, m)$ with $E_1(0) = 0$. For $0 \le v_1 < v_2 < v_{\mathrm{crit}}(m)$, $T(E_1(v_2), v_2) = \Theta_1 = T(E_1(v_1), v_1) < T(E_1(v_1), v_2)$ implies $E_1(v_2) < E_1(v_1)$ by strict monotonicity in $E$. For any sequence $v_n \to v_* \in [0, v_{\mathrm{crit}}(m))$, every subsequential limit $E_* \in [-m, m]$ of $E_1(v_n)$ satisfies $T(E_*, v_*) = \Theta_1 = T(E_1(v_*), v_*)$ by continuity of $T$, forcing $E_* = E_1(v_*)$ by strict monotonicity in $E$, so $E_1$ is continuous on $[0, v_{\mathrm{crit}}(m))$. Likewise, every subsequential limit $E_*$ of $E_1(v)$ as $v \uparrow v_{\mathrm{crit}}(m)$ satisfies $T(E_*, v_{\mathrm{crit}}(m)) = \Theta_1 = T(-m, v_{\mathrm{crit}}(m))$, forcing $E_* = -m$ by strict monotonicity in $E$; hence $\lim_{v \uparrow v_{\mathrm{crit}}(m)} E_1(v) = -m$, and for $v \ge v_{\mathrm{crit}}(m)$ the label $j = 1$ lies outside $(T(-m, v), T(m, v))$.

For the lower bound on $v_{\mathrm{crit}}(m)$, note that for every $u \in (0, 1]$ we have $\frac{1}{u} \ge 1 \ge \frac{1}{2 - u}$, and therefore
\[
\frac{\cos^2\alpha}{2 - u} + \frac{\sin^2\alpha}{u} \ge \frac{\cos^2\alpha + \sin^2\alpha}{2 - u} = \frac{1}{2 - u}.
\]
Substituting into (6) at $v = v_{\mathrm{crit}}(m)$ yields $\alpha'(u; v_{\mathrm{crit}}(m)) \le v_{\mathrm{crit}}(m) - \frac{m}{2 - u}$ for all $u \in (0, 1]$. Integrating from $u = 0$ to $u = 1$ gives
\[
\frac{\pi}{4} = \alpha(1; v_{\mathrm{crit}}(m)) \le v_{\mathrm{crit}}(m) - m \int_0^1 \frac{du}{2 - u} = v_{\mathrm{crit}}(m) - m\log 2,
\]
completing the proof of $\frac{\pi}{4} + m\log 2 \le v_{\mathrm{crit}}(m) \le \frac{\pi}{4} + m$.
\end{proof}
```

## Degree-55 rational Taylor certificate and Lean 4 formalization (Proof of Theorem 1.3) {#sec.proof3}

```{=latex}
\begin{proof}[Proof of Theorem~\ref{thm.cert}]
At $m = 1$ and $E = -1$, Lemma~\ref{lem.frob}(1) gives $s = 0$ and $(f(0), g(0)) = (0, 1)$, so $z(u) = g(u)/(2 - u)$ has $z(0) = 1/2$. Expanding $(2 - u) z(u) = g(u)$, $f'(u) = z(u) - v g(u)$, and $u g'(u) = u v f(u) - f(u)$ from (5) as power series around $u = 0$ and equating coefficients of $u^n$ produces $f_0 = 0$, $g_0 = 1$, $z_0 = 1/2$, and for all $n \ge 0$:
\[
(n + 1) f_{n+1} = z_n - v g_n, \qquad (n + 1) g_{n+1} = v f_n - f_{n+1}, \qquad z_{n+1} = \frac{z_n + g_{n+1}}{2},
\]
verified symbolically up to degree $8$ by coefficient extraction (\texttt{code/verify\_dirac.py}).

Let $r := 2/3$. For any $v \in [3/2, 2]$ and $n \ge 6$, we have $n + 1 \ge 7$ and $|v| \le 2$, so whenever $|f_n|, |g_n| \le 2r^n$ and $|z_n| \le 4r^n$, the recurrence preserves these bounds at $n + 1$ (\texttt{majorant\_step}):
\begin{align*}
|f_{n+1}| &\le \frac{|z_n| + 2|g_n|}{n + 1} \le \frac{8r^n}{7} \le \frac{4}{3} r^n = 2 r^{n+1},\\
|g_{n+1}| &\le \frac{2|f_n| + |f_{n+1}|}{n + 1} \le \frac{(4 + 4/3) r^n}{7} = \frac{16}{21} r^n \le 2 r^{n+1},\\
|z_{n+1}| &\le \frac{|z_n| + |g_{n+1}|}{2} \le \frac{(4 + 4/3) r^n}{2} = \frac{8}{3} r^n = 4 r^{n+1}.
\end{align*}
Direct rational evaluation verifies $|f_n|, |g_n| \le 2r^n$ and $|z_n| \le 4r^n$ for $n = 0, \dots, 6$ at both $v_L = 164985/100000$ and $v_R = 164986/100000$ (maximum majorant ratio $0.862395$ at $n = 1$ on $v_R$; note that for $v > 11/6$, $|f_1| = |1/2 - v| > 2r$). Induction from $n = 6$ establishes the majorant for all $n \ge 0$ at $v \in \{v_L, v_R\}$ (\texttt{majorant\_all}). Consequently, the remainder of $f(1) + g(1) = \sum_{n=0}^\infty (f_n + g_n)$ past degree $55$ is bounded absolutely by
\[
\sum_{n=56}^\infty |f_n + g_n| \le \sum_{n=56}^\infty 4 r^n = 12 r^{56} = 8 r^{55} < 1.6523 \times 10^{-9} < 2 \times 10^{-9}
\]
(\texttt{tail\_geom}). Exact rational summation (\texttt{left\_pos\_right\_neg}) proves
\[
S_{55}(v_L) := \sum_{n=0}^{55} (f_n(v_L) + g_n(v_L)) > 10^{-6}, \qquad S_{55}(v_R) := \sum_{n=0}^{55} (f_n(v_R) + g_n(v_R)) < -10^{-5}
\]
(rational values $+1.9184251 \times 10^{-6}$ and $-1.6001671 \times 10^{-5}$), so subtracting the tail bound yields $f(1) + g(1) > 0$ at $v_L$ and $f(1) + g(1) < 0$ at $v_R$ (\texttt{certified\_series\_signs}).

Finally, we rule out winding ambiguity for $v \in [v_L, v_R]$. Because $\alpha(0; v) = 0$, $\alpha'(0; v) = v - 1/2 > 0$, and at any zero of $\alpha$ equation (6) gives $\alpha'(u) = v - 1/(2-u) \ge v - 1 > 0$, we have $\alpha(u; v) > 0$ on $(0, 1]$. Conversely, (6) implies $\alpha'(u; v) \le v$, so $0 < \alpha(u; v) \le v u \le v_R < \pi$ on $(0, 1]$. Because $f(1) + g(1) = r(1)(\cos\theta(1) + \sin\theta(1)) = r(1)(\cos\alpha(1) - \sin\alpha(1))$ with $r(1) > 0$ and $\alpha(1) \in (0, \pi)$, the sign of $f(1) + g(1)$ agrees identically with the sign of $\pi/4 - \alpha(1) = 3\pi/4 - T(-1, v)$. Applying \texttt{unique\_bracket} to $F(v) := 3\pi/4 - T(-1, v)$ (which is continuous and strictly decreasing on $[v_L, v_R]$ by Theorem~\ref{thm.count}) yields a unique root $v_{\mathrm{crit}}(1) \in (v_L, v_R)$.
\end{proof}
```

The rational recurrence, inductive majorant bounds, infinite tail bound, degree-55 partial-sum signs, and abstract monotone bracket lemma are machine-checked in Lean 4 on Mathlib v4.36.0 (`lean/DiracKinkWell/Basic.lean`, built with zero `sorry` and checked via `leanchecker` and `lean-challenge-check` against the standalone statement-audit template `lean/Challenge.lean`), while the ODE identification, winding-number restriction, and instantiation of `unique_bracket` on $F(v) = 3\pi/4 - T(-1, v)$ are proved analytically above. Table 1 summarizes the six audited Lean declarations.

```{=latex}
\needspace{12\baselineskip}
```

| Declaration (`DiracKinkWell`) | Role in Theorem 1.3 | Axioms |
|:--|:--|:--|
| `majorant_step` | Inductive step $n \ge 6$, $v \in [3/2, 2]$ | Standard$^*$ |
| `majorant_all` | All-$n$ bounds at $v \in \{v_L, v_R\}$ | Standard$^*$ |
| `tail_geom` | Infinite tail bound $\le 8(2/3)^{55}$ at $v_L, v_R$ | Standard$^*$ |
| `left_pos_right_neg` | $S_{55}(v_L) > 10^{-6}$, $S_{55}(v_R) < -10^{-5}$ | Standard$^*$ |
| `certified_series_signs` | Exact $S_\infty(v_L) > 0$ and $S_\infty(v_R) < 0$ | Standard$^*$ |
| `unique_bracket` | Unique crossing for continuous `StrictAntiOn` $F$ with opposite endpoint signs | Standard$^*$ |

: Summary of the six Lean 4 declarations supporting Theorem 1.3.

*Note to Table 1.* All six declarations live in `lean/DiracKinkWell/Basic.lean` (zero `sorry`, zero `native_decide`, zero custom axioms) and depend only on standard axioms `[propext, Classical.choice, Quot.sound]`; `lean/Challenge.lean` is a standalone statement-audit template matched against `DiracKinkWell` by `lean-challenge-check`.

Figure 2 displays the universal analytic enclosure across $m \in [0.15, 2.6]$ together with the exponential decay of the rational Taylor coefficients beneath the $r = 2/3$ majorants at $m = 1$.

![Analytic diving enclosure and degree-55 rational Taylor certificate. Panel (a) plots the universal lower bound $\frac{\pi}{4} + m\log 2$ (dashed blue), upper bound $\frac{\pi}{4} + m$ (dashed red), shaded enclosure band, and numerical RK4 phase-lift root $v_{\mathrm{crit}}(m)$ (solid black), highlighting $m = 1$ ($v_{\mathrm{crit}}(1) \approx 1.649851$, orange circle). Panel (b) plots the rational Taylor coefficient magnitudes $|f_n|$, $|g_n|$, and $|z_n|$ at $v_L = 164985/100000$ on a logarithmic scale beneath the geometric majorant envelopes $2(2/3)^n$ and $4(2/3)^n$, crossing well below the degree-55 omitted-tail ceiling $8(2/3)^{55} < 1.66 \times 10^{-9}$ (dot-dashed red line).](figures/fig2_dive_threshold_and_cert.pdf)

<!-- audio-description
Two-panel figure. Panel (a) plots critical well coupling v_crit(m) against kink mass m from 0.15 to 2.6, showing the numerical curve enclosed cleanly inside the shaded teal band bounded below by pi/4 + m log 2 and above by pi/4 + m, with an orange dot marking m = 1 at v_crit = 1.649851. Panel (b) uses a logarithmic vertical scale against Taylor degree n from 0 to 55 to show the rapid decay of |f_n|, |g_n|, and |z_n| below the geometric majorants 2(2/3)^n and 4(2/3)^n and crossing well below the degree-55 tail bound 8(2/3)^55 near 1.65e-9.
-->

Notice in Figure 2(a) that $v_{\mathrm{crit}}(m)$ approaches the lower bound $\frac{\pi}{4} + m\log 2$ tightly at small $m$ and sits cleanly inside the strip at $m = 1$. Section 4 cross-checks both Theorem 1.2 and Theorem 1.3 independently with C99 interval arithmetic and high-precision Python solvers.

# Independent numerical and interval cross-checks {#sec.verify}

To cross-check both the analytical derivations and the Lean 4 certificate, we execute three independent verification suites (`results/c99_cert.txt`, `results/verify_dirac.txt`, `results/dirac_data.json`):

1. **Zero-libm IEEE-754 C99 interval certifier (`code/dirac_cert.c`).** Compiled on two independent x86_64 toolchains (GCC 15.2.0 and GCC 13.3.0) with `-std=c99`, `-Wall`, `-Wextra`, `-Werror`, `-ffp-contract=off`, `-mno-fma`, and `-fno-builtin` across `-O0`, `-O2`, and `-O2` with undefined-behavior sanitization (`-fsanitize=undefined` and `-fno-sanitize-recover=all`), with zero `libm.so` linkage and zero FMA instructions verified by `readelf` and `objdump` on the `-O0` and `-O2` binaries (`libm_linked=0`, `FMA=0`), the certifier produces byte-identical output across all three optimization/sanitizer builds. Using rigorous binary64 enclosures of $\pi/4$ and $\log 2$, it certifies $S_{55}(v_L) \ge 1.91842510 \times 10^{-6}$, $S_\infty(v_L) \ge 1.91677287 \times 10^{-6} > 0$, $S_{55}(v_R) \le -1.60016709 \times 10^{-5}$, $S_\infty(v_R) \le -1.60000186 \times 10^{-5} < 0$, tail $\le 1.652231 \times 10^{-9}$, max majorant ratio $\le 0.862396$, strict convexity ($d^2/du^2 > 0$) on the first $1023$ grid cells covering $[0, 1023/1024]$, and interior subsolution inequalities across $992$ centered-form cells covering $[1/64, 63/64]$, while rejecting 6/6 adversarial sabotage mutants (`v_L` past threshold, `v_R` below threshold, degree truncated to 10, corrupted $z_0 = 1/3$, and both ordered same-side brackets $[1.64986, 1.64987]$ and $[1.64984, 1.64985]$).
2. **High-precision `mpmath` and RK4 phase-lift suite (`code/verify_dirac.py`).** Using `mpmath` (`dps = 50`), direct adaptive integration (`mp.odefun`) of (5) from $u = 10^{-12}$ to $u = 1$ agrees with the degree-90 power series at $v_L$ and $v_R$ to $4.43 \times 10^{-25}$. Across $m \in \{0.25, 0.50, 1.00, 1.50, 2.50\}$, split-grid classical RK4 phase-lift bisection (`4000` steps at $\varepsilon = 10^{-7}$ vs `8000` steps at $\varepsilon = 10^{-8}$, max diff $< 10^{-10}$) and 40-digit series roots confirm the analytic enclosure of Theorem 1.2 (Table 2), and exact equality endpoint branches confirm $T(-1, 0) = \pi/4$, $T(1, 0) = 5\pi/4$, and adjacent interior floats $E = \mathrm{nextafter}(\pm 1, 0)$ within $10^{-10}$.
3. **Pure-NumPy spectral Galerkin diagonalization.** Using an orthonormal sine/cosine basis on $[-L, L]$ with $L = 36.0$ ($N = 260$ vs $N = 300$, max eigenvalue shift $2.134 \times 10^{-8} < 10^{-5}$, filtered to $|E| < m - 5 \times 10^{-4}$), every retained eigenvalue count and parity expectation sign $\mathrm{sgn}\langle \psi, P\psi \rangle = (-1)^j$ in both bases at $m = 1$ across $v \in \{0.0, 0.5, 1.0, 1.5, 1.7, 2.5\}$ matches the open phase-lattice interval $(T(-1, v) + 10^{-6}, T(1, v) - 10^{-6})$ of Theorem 1.1 across $-2 \le j \le 11$ (Table 3).

Table 2 compares the universal analytic bounds of Theorem 1.2 against 40-digit Taylor roots across all five tested mass values.

| $m$ | Lower bound $\frac{\pi}{4} + m\log 2$ | 40-digit $v_{\mathrm{crit}}(m)$ | Upper bound $\frac{\pi}{4} + m$ |
|---:|---:|---:|---:|
| $0.25$ | $0.958685$ | $0.99400406$ | $1.035398$ |
| $0.50$ | $1.131972$ | $1.20773438$ | $1.285398$ |
| $1.00$ | $1.478545$ | $1.64985107$ | $1.785398$ |
| $1.50$ | $1.825119$ | $2.10903251$ | $2.285398$ |
| $2.50$ | $2.518266$ | $3.06282120$ | $3.285398$ |

: Universal analytic bounds and 40-digit Taylor roots $v_{\mathrm{crit}}(m)$ (agreeing with RK4 phase-lift bisection to $< 10^{-10}$).

Turning to full-line bound-state enumeration at $m = 1$, Table 3 juxtaposes the open phase-lattice predictions against the spectral Galerkin eigenpairs across $v \in [0, 2.5]$.

```{=latex}
\needspace{14\baselineskip}
```

| $v$ | $T(-1, v)/\pi$ | $T(1, v)/\pi$ | Lattice $j$ | Galerkin estimates $E_j$ | Parity $\langle \psi, P\psi \rangle$ |
|---:|---:|---:|:---|:--|:--|
| $0.0$ | $0.25000$ | $1.25000$ | $[1]$ | $[0.0000]$ | $[-1.0000]$ |
| $0.5$ | $0.43784$ | $1.48339$ | $[1, 2]$ | $[-0.3321, 0.8783]$ | $[-1.0000, +1.0000]$ |
| $1.0$ | $0.58713$ | $1.72582$ | $[1, 2]$ | $[-0.6551, 0.6517]$ | $[-1.0000, +1.0000]$ |
| $1.5$ | $0.71435$ | $1.93721$ | $[1, 2, 3]$ | $[-0.9455, 0.3827, 0.9494]$ | $[-1.0000, +1.0000, -1.0000]$ |
| $1.7$ | $0.76176$ | $2.01343$ | $[2, 3]$ | $[0.2680, 0.9021]$ | $[+1.0000, -1.0000]$ |
| $2.5$ | $0.94343$ | $2.29925$ | $[2, 3, 4]$ | $[-0.2151, 0.6220, 0.9954]$ | $[+1.0000, -1.0000, +0.9975]$ |

: Agreement between the filtered parity lattice count in $(T(-1, v), T(1, v))$ and full spectral Galerkin diagonalization ($L = 36, N = 260$) at $m = 1$.

Notice in Table 3 that crossing from $v = 1.5$ to $v = 1.7$ drops $j = 1$ (odd parity) from the open interval $(T(-1, v), T(1, v))$ precisely as the Jackiw-Rebbi mode dives below $E = -1$.

# Concluding remarks {#sec.concluding}

We have established an endpoint-regularized lifted phase bijection that counts and parity-classifies every discrete bound state of the rescaled 1D massive Dirac kink-well operator $HL = -i\sigma_y \partial_\xi + m\tanh(\xi)\sigma_z - v\,\mathrm{sech}^2(\xi) I$ ($m = m_0 L > 0$, $v = V_0 L \ge 0$) in the spectral gap $(-m, m)$, proves the universal analytic enclosure $\frac{\pi}{4} + m\log 2 \le v_{\mathrm{crit}}(m) \le \frac{\pi}{4} + m$ for the supercritical diving threshold of the Jackiw-Rebbi zero mode, and certifies the tight rational bracket $164985/100000 < v_{\mathrm{crit}}(1) < 164986/100000$ at $m = 1$ in Lean 4 and zero-libm C99 interval arithmetic.

Three scope boundaries apply to these results. First, the operator is one-dimensional with parity-symmetric $\tanh(x/L)$ mass kink and attractive $\mathrm{sech}^2(x/L)$ electrostatic potential ($m_0 L > 0$, $V_0 L \ge 0$); asymmetric couplings or higher-dimensional geometries are outside the present scope. Second, Theorem 1.2 tracks specifically the $j = 1$ Jackiw-Rebbi branch to $E = -m$, while higher branches $j \ge 2$ and supercritical continuum resonances for $v > v_{\mathrm{crit}}(m)$ are not analyzed. Third, the Lean 4 development (`lean/DiracKinkWell/Basic.lean`, with statement-audit template `lean/Challenge.lean`) formally verifies the degree-55 rational Taylor majorant, tail bound, partial-sum signs, and abstract monotone bracket lemma, whereas the ODE Frobenius expansion, phase comparison, parity count, and instantiation of the monotone residual are proved analytically in the text and cross-checked in SymPy, `mpmath`, and C99 interval arithmetic.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/dirac-kink-well-phase-count-diving-threshold (DOI: 10.5281/zenodo.25822527).

The Lean 4 proof module (`lean/DiracKinkWell/Basic.lean`) and standalone statement-audit template (`lean/Challenge.lean`), the zero-libm C99 interval certifier (`code/dirac_cert.c`, `code/verify_c99.sh`), the pure-Python SymPy/`mpmath`/NumPy verification script (`code/verify_dirac.py`), the figure script (`code/make_figures.py`), and all archived outputs (`results/`) are included with SHA-256 digests in `results/SHA256SUMS`.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Roman Jackiw and Claudio Rebbi, whose zero-mode construction in *Solitons with fermion number 1/2* [JR76], is the starting point of the kink-well phase-lift analysis here.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, figures, literature search and drafting.

# References {#sec.refs .unnumbered}

**[CdC15]** W. M. Castilho and A. S. de Castro, *Fermions embedded in a scalar-vector kink-like smooth potential*, J. Phys. Conf. Ser. **630** (2015), 012029, doi:10.1088/1742-6596/630/1/012029, arXiv:1511.03455.

**[CG14]** F. Charmchi and S. S. Gousheh, *A Complete Spectral Analysis of the Jackiw-Rebbi Model, Including its Zero Mode*, Phys. Rev. D **89** (2014), 025002, doi:10.1103/PhysRevD.89.025002, arXiv:1402.2444.

**[DKC00]** N. Dombey, P. Kennedy, and A. Calogeracos, *Supercriticality and Transmission Resonances in the Dirac equation*, Phys. Rev. Lett. **85** (2000), 1787-1790, doi:10.1103/PhysRevLett.85.1787, arXiv:hep-th/0007132.

**[HP17]** R. R. Hartmann and M. E. Portnoi, *Two-dimensional Dirac particles in a Pöschl-Teller waveguide*, Sci. Rep. **7** (2017), 11599, doi:10.1038/s41598-017-11411-w, arXiv:1709.07147.

**[JR76]** R. Jackiw and C. Rebbi, *Solitons with fermion number 1/2*, Phys. Rev. D **13** (1976), 3398-3409, doi:10.1103/PhysRevD.13.3398.

**[MDW06]** Z.-Q. Ma, S.-H. Dong, and L.-Y. Wang, *Levinson theorem for the Dirac equation in one dimension*, Phys. Rev. A **74** (2006), 012712, doi:10.1103/PhysRevA.74.012712.

**[Mis14]** D. S. Miserev, *Analytical study of bound states in graphene nano-ribbons and carbon nanotubes: The variable phase method and the relativistic Levinson theorem*, arXiv:1408.5611 (2014).

**[Tes98]** G. Teschl, *Renormalized oscillation theory for Dirac operators*, Proc. Amer. Math. Soc. **126** (1998), 1685-1695, doi:10.1090/S0002-9939-98-04310-X.

**[Tes09]** G. Teschl, *Mathematical Methods in Quantum Mechanics*, Graduate Studies in Mathematics **99**, American Mathematical Society, 2009, doi:10.1090/gsm/099.

**[Tha92]** B. Thaller, *The Dirac Equation*, Texts and Monographs in Physics, Springer, 1992, doi:10.1007/978-3-662-02753-0.
