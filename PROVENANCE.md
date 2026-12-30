# Provenance

Paper: "Parity-Classified Phase-Lift Bound-State Count and Certified Supercritical Diving Threshold for the 1D Dirac Kink-Well System", author Michaël Perreault. Dates are local time (UTC-5). Commits are those of the research repository.

## Timeline

| Date | Step | Commit |
|---|---|---|
| 2026-12-30 | Milestone 1+2 submission: manuscript (`paper.md`), companion (`intro/intro.md`), Lean 4 formalization (`lean/DiracKinkWell/Basic.lean`, `lean/Challenge.lean`), zero-libm C99 interval certifier (`code/dirac_cert.c`), Python verification (`code/verify_dirac.py`), figures, and literature/bib records. | `7f4aa9c43` |
| 2026-12-30 | Round 1 cross-family adversarial audit by ChatGPT (OpenAI) (`CONDITIONAL`, identifying Theorem 1.3 `[3/2, 2]` base-case failure for $v > 11/6$, RK4 edge-start bias, `box_spectral_diagonalization` parity/box refinements, C99 grid claim alignment, `StrictAntiOn` Lean interface, and missing phase-counting references) and MT-45 Round 1 audit by Qwen (Alibaba) (`9/9 PASS`). | `7f4aa9c43` |
| 2026-12-30 | Round 2 remediation: narrowed Theorem 1.3 all-$n$ quantifier to $\{v_L, v_R\}$, refined Lean `unique_bracket` to `StrictAntiOn`, recorded `leanchecker_exit=0`, updated C99 grid reporting (`convex_cells=1023`, `interior_cells=992`), repaired RK4 edge starts and `L=36` Galerkin parity expectations, added `D^2` essential-spectrum proof, branch-tracking proof, and `[Tes98, MDW06, Mis14]` references, and regenerated PDFs/figures/checksums. | `406af826d` |
| 2026-12-30 | Round 3 remediation: eliminated near-edge RK4 cutoff bias (`nextafter` checks added), corrected Figure 1 endpoint sampling to `[-1, 1]` and `N=260`, added ordered same-side C99 sabotage controls (`6/6`), pinned Round 2 commit, and normalized `lean_challenge_check.json`. | `848986e2a` |
| 2026-12-30 | Round 4 remediation: corrected factored Jackiw-Rebbi spinor normalization `[u(1-u/2)]^{m/2}(-1,1)^T/\sqrt{2}`, symmetric lower-edge `nextafter` assertion, MT-416/MT-365/MT-411 figure/table layout prose and captions, MT-35/MT-11/MT-9/MT-15/MT-431/MT-433 metadata alignment. | `1a4cedd8c` |
| 2026-12-30 | Part A gate preparation: completed independent MT-45 writing review, publication gate assessment, and Astra Round 4 ACCEPT sign-off (`1a4cedd8c`). | current commit |

## Cross-Family Adversarial Priority Audit

- Priority Auditor Model Family: ChatGPT (OpenAI)
- Referee model family: ChatGPT (OpenAI)
- Author / Drafting Model Family: Gemini (Google)
- Scope: Inspected proof bodies and intermediate estimates of adjacent literature rather than relying on titles or abstracts alone, including Charmchi and Gousheh (2014, bare Jackiw-Rebbi kink spectrum and $(1-\tanh)/2$ compactification), Castilho and de Castro (2015, linked scalar-vector kink mixing), Hartmann and Portnoi (2017, constant-mass spheroidal $\mathrm{sech}^2$ well and Eq. (27) limiting $\pi/4$ condition), Dombey, Kennedy, and Calogeracos (2000, constant-mass finite-range threshold matching), Teschl (1998, renormalized oscillation theory), and Miserev (2014, variable-phase Dirac bound-state counting), together with the published abstract of Ma, Dong, and Wang (2006, parity-resolved 1D Dirac Levinson theorem), database searches, and live Lean Zulip searches.
- Outcome: OVERLAP (no collision). General phase-counting methods, the bare $V_0 = 0$ kink spectrum, and the $m = 0$ limiting half-line $\pi/4$ condition are prior; no prior proof was found for the coupled $(\tanh, \mathrm{sech}^2)$ endpoint-regularized bijection, universal positive-mass enclosure $\frac{\pi}{4} + m\log 2 \le v_{\mathrm{crit}}(m) \le \frac{\pi}{4} + m$, or certified degree-55 rational threshold bracket at $m = 1$.

Working records (literature, news, Zulip, bibliography, and referee logs) are kept in the research repository outside any public release file list. The certified program outputs and SHA-256 checksums are in `results/` and `results/SHA256SUMS`.

## Unformalized-Prose Lemma Inventory

Six core combinatorial and real-analytic threshold declarations live formally in `lean/DiracKinkWell/Basic.lean` (`majorant_step`, `majorant_all`, `tail_geom`, `left_pos_right_neg`, `certified_series_signs`, `unique_bracket`). The remaining analytic framework is proved in prose in `paper.md` and independently cross-checked by SymPy, `mpmath`, RK4 phase-lift bisection, spectral Galerkin diagonalization, and IEEE-754 C99 interval grids (`results/`):

1. Self-adjointness of $H$ on $H^1(\mathbb{R}, \mathbb{C}^2)$ and $\sigma_{\mathrm{ess}}(HL) = (-\infty, -m] \cup [m, \infty)$ via $D^2$ compact perturbation on the bare kink operator $D$ plus relative compactness of the electrostatic well (`paper.md` Section 2.1): **cited** standard perturbation framework [Tha92, Tes09] with a **new** explicit $D^2$ cross-term calculation for $m_0 \tanh(x/L)\sigma_z$; verified by independent referee family ChatGPT (OpenAI).
2. Parity commutation $[HL, P] = 0$ and compactified half-line ODE transformation (2)-(6) (`paper.md` Section 2.1): **new** coupled phase-lift reduction combining the $(1-\tanh)/2$ coordinate map (**cited** [CG14]) with an independent $\mathrm{sech}^2$ well term; verified by independent referee family ChatGPT (OpenAI).
3. Lemma 2.1 (`lem-frob`): uniform Frobenius analyticity on $|u| < 2$ up to $E = \pm m$, nonvanishing unit lift $\theta \in C^1([0, 1])$, Wronskian non-$L^2$ edge exclusion, and eigenvalue simplicity (`paper.md` Section 2.2): **new** uniform-in-$(E, v)$ Frobenius proof extending down to the nilpotent threshold points $E = \pm m$; verified by independent referee family ChatGPT (OpenAI).
4. Theorem 1.1 (`thm-count`): strict monotonicity of $T(E, v)$ in $E$ and $v$ and exact parity lattice bijection (`paper.md` Section 2.3): **new** two-parameter phase-lift bijection (general phase-counting background **cited** [Tes98, MDW06, Mis14]); verified by independent referee family ChatGPT (OpenAI).
5. Theorem 1.2 (`thm-dive`): normalized zero-mode spinor $[u(1-u/2)]^{m/2}(-1, 1)^T/\sqrt{2}$ (bare zero mode **cited** [JR76]), linear subsolution $\underline{\alpha}(u) = \frac{\pi}{4} u$ comparison, branch monotonicity and continuity on $[0, v_{\mathrm{crit}}(m))$, and $\frac{1}{2-u}$ lower bound (`paper.md` Section 3.1): **new** universal positive-mass enclosure; verified by independent referee family ChatGPT (OpenAI).
6. ODE series identification, non-winding enclosure $0 < \alpha(1; v) < \pi$ on $[v_L, v_R]$, and instantiation of `unique_bracket` on $F(v) = 3\pi/4 - T(-1, v)$ (`paper.md` Section 3.2): **new** rational certification bridge connecting the analytical ODE to Lean 4; verified by independent referee family ChatGPT (OpenAI).

## Authorship

- Named author: Michaël Perreault, ORCID 0009-0003-0017-7658.
- AI tools were used under the author's direction, as described in the paper (`Gemini (Google)`, `ChatGPT (OpenAI)`, `Grok (xAI)`, and `Qwen (Alibaba)`). None of them is a named author.
- Prior work by others is cited in the paper.
