#!/usr/bin/env python3
"""Generate publication figures (zero scipy) for:
  "Parity-Classified Phase-Lift Bound-State Count and Certified Supercritical
   Diving Threshold for the 1D Dirac Kink-Well System"
"""

from fractions import Fraction
import json
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from verify_dirac import rk4_phase_lift, bisect_root, box_spectral_diagonalization


def setup_style():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.labelsize": 10,
        "axes.titlesize": 10.5,
        "legend.fontsize": 8.5,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "axes.linewidth": 0.8,
        "figure.dpi": 300,
    })


def make_fig1(out_dir: Path):
    m = 1.0
    Es = np.linspace(-1.0, 1.0, 81)
    v_vals = [0.0, 0.5, 1.0, 1.5, 1.7, 2.5]
    colors = ["#1f4e79", "#2e7d32", "#7b1fa2", "#ef6c00", "#c62828", "#4e342e"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4))

    # Panel (a): Phase-lift curves T(E, v) / pi
    for v_val, col in zip(v_vals, colors):
        Ts = [rk4_phase_lift(float(E), m, v_val, 1500) / math.pi for E in Es]
        ax1.plot(Es, Ts, color=col, lw=1.7, label=f"$v = {v_val:.1f}$")
        # Mark Galerkin eigenvalue estimates
        evals, _, _ = box_spectral_diagonalization(m, v_val, L=36.0, N=260, Nq=1300)
        for ev in evals:
            t_ev = rk4_phase_lift(ev, m, v_val, 1500) / math.pi
            ax1.plot(ev, t_ev, "o", color=col, ms=4.5, zorder=5)

    for j in range(1, 5):
        y_lat = 0.25 + 0.5 * j
        ls = "--" if (j % 2 == 1) else ":"
        col_lat = "#888888" if (j % 2 == 1) else "#00796b"
        lbl = f"$j={j}$ ({'odd' if j % 2 else 'even'})" if j <= 2 else None
        ax1.axhline(y_lat, color=col_lat, ls=ls, lw=1.0, alpha=0.8)
        ax1.text(0.55 if j == 1 else (0.15 if j == 4 else -0.97),
                 y_lat + (0.04 if j != 4 else -0.09),
                 f"$j={j}$ ({'odd' if j % 2 else 'even'})",
                 fontsize=7.8, color=col_lat, va="bottom")

    ax1.plot(0.0, 0.75, "s", color="#000000", ms=5.5, zorder=6)
    ax1.annotate("Jackiw-Rebbi\n$(v=0, E=0)$", xy=(0.0, 0.75), xytext=(0.24, 0.52),
                 arrowprops=dict(arrowstyle="->", lw=0.8, color="#222222"),
                 fontsize=8.0, ha="left")
    ax1.set_xlim(-1.0, 1.0)
    ax1.set_ylim(0.15, 2.85)
    ax1.set_xlabel(r"Rescaled energy $E$ ($m = 1$)")
    ax1.set_ylabel(r"Lifted phase $T(E, v) / \pi$")
    ax1.set_title("(a) Phase lift $T(E, v)/\\pi$ and parity lattice")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, ncol=2)
    ax1.grid(True, alpha=0.22, lw=0.5)

    # Panel (b): Bound-state branches E_n(v) vs v (classify each eigenvalue by its exact phase index j)
    v_grid = np.linspace(0.0, 2.6, 53)
    branches = {1: [], 2: [], 3: [], 4: []}
    for vv in v_grid:
        evals, _, _ = box_spectral_diagonalization(m, float(vv), L=36.0, N=240, Nq=1100)
        for ev in evals:
            t_ev = rk4_phase_lift(ev, m, float(vv), 1500)
            j_val = round((t_ev / math.pi - 0.25) * 2.0)
            if j_val in branches:
                branches[j_val].append((float(vv), ev))

    branch_styles = {
        1: ("#c62828", "-", "$j=1$ (odd, JR dive)"),
        2: ("#00796b", "--", "$j=2$ (even)"),
        3: ("#1f4e79", "-", "$j=3$ (odd)"),
        4: ("#ef6c00", "--", "$j=4$ (even)"),
    }
    for j_val, pts in branches.items():
        if pts:
            xs, ys = zip(*pts)
            col, ls, lbl = branch_styles[j_val]
            ax2.plot(xs, ys, color=col, ls=ls, lw=1.9, label=lbl)

    vc_approx = bisect_root(lambda vv: rk4_phase_lift(-1.0, 1.0, vv, 4000, 1e-7) - 0.75 * math.pi, 1.6, 1.7)
    ax2.axvline(vc_approx, color="#111111", ls=":", lw=1.2)
    ax2.plot(vc_approx, -1.0, "D", color="#c62828", ms=5.5, zorder=6)
    ax2.annotate(r"$v_{\mathrm{crit}}(1) \in (1.64985, 1.64986)$",
                 xy=(vc_approx, -1.0), xytext=(1.70, -0.64),
                 arrowprops=dict(arrowstyle="->", lw=0.8, color="#111111"),
                 fontsize=8.0)
    ax2.axhspan(-1.22, -1.0, color="#d32f2f", alpha=0.10)
    ax2.axhspan(1.0, 1.22, color="#1976d2", alpha=0.10)
    ax2.axhline(-1.0, color="#333333", lw=0.8)
    ax2.axhline(1.0, color="#333333", lw=0.8)
    ax2.text(0.08, -1.11, "Lower continuum ($E \\leq -m$)", fontsize=8.0, color="#8e0000")
    ax2.text(0.08, 1.07, "Upper continuum ($E \\geq m$)", fontsize=8.0, color="#0d47a1")
    ax2.set_xlim(0.0, 2.6)
    ax2.set_ylim(-1.22, 1.22)
    ax2.set_xlabel(r"Well strength $v = V_0 L$ ($m = 1$)")
    ax2.set_ylabel(r"Bound-state energy $E$")
    ax2.set_title("(b) Parity-labeled discrete spectrum vs $v$")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.92,
               bbox_to_anchor=(0.02, 0.51), fontsize=7.6, labelspacing=0.28, borderpad=0.35)
    ax2.grid(True, alpha=0.22, lw=0.5)

    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(out_dir / f"fig1_phase_lift_and_parity.{ext}", bbox_inches="tight")
    plt.close(fig)


def make_fig2(out_dir: Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4))

    # Panel (a): Analytic enclosure pi/4 + m*log(2) <= v_crit(m) <= pi/4 + m
    ms = np.linspace(0.15, 2.6, 26)
    lbs = 0.25 * math.pi + ms * math.log(2.0)
    ubs = 0.25 * math.pi + ms
    vcs = [
        bisect_root(lambda vv: rk4_phase_lift(-float(mv), float(mv), vv, 2000) - 0.75 * math.pi,
                    float(lb) - 0.05, float(ub) + 0.05)
        for mv, lb, ub in zip(ms, lbs, ubs)
    ]

    ax1.fill_between(ms, lbs, ubs, color="#00796b", alpha=0.14,
                     label=r"Analytic enclosure $[\frac{\pi}{4}+m\log 2,\; \frac{\pi}{4}+m]$")
    ax1.plot(ms, ubs, color="#c62828", ls="--", lw=1.4, label=r"Upper bound $\frac{\pi}{4} + m$")
    ax1.plot(ms, lbs, color="#1f4e79", ls="--", lw=1.4, label=r"Lower bound $\frac{\pi}{4} + m\log 2$")
    ax1.plot(ms, vcs, color="#111111", lw=1.9, label=r"Diving threshold $v_{\mathrm{crit}}(m)$")
    vc_m1 = bisect_root(lambda vv: rk4_phase_lift(-1.0, 1.0, vv, 4000, 1e-7) - 0.75 * math.pi, 1.6, 1.7)
    ax1.plot(1.0, vc_m1, "o", color="#d84315", ms=6.0, zorder=6)
    ax1.annotate(f"$m=1:\\; v_{{\\mathrm{{crit}}}} \\approx {vc_m1:.6f}$",
                 xy=(1.0, vc_m1), xytext=(1.15, 1.25),
                 arrowprops=dict(arrowstyle="->", lw=0.8, color="#222222"),
                 fontsize=8.3)
    ax1.set_xlim(0.1, 2.65)
    ax1.set_ylim(0.75, 3.55)
    ax1.set_xlabel(r"Dimensionless kink mass $m = m_0 L$")
    ax1.set_ylabel(r"Critical well coupling $v_{\mathrm{crit}}(m)$")
    ax1.set_title("(a) Universal analytic enclosure of $v_{\\mathrm{crit}}(m)$")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax1.grid(True, alpha=0.22, lw=0.5)

    # Panel (b): Degree-55 majorant decay and endpoint sign certificate
    def coeff_history(v_frac):
        f = [Fraction(0)] * 56
        g = [Fraction(0)] * 56
        z = [Fraction(0)] * 56
        g[0] = Fraction(1)
        z[0] = Fraction(1, 2)
        for n in range(55):
            f[n + 1] = (z[n] - v_frac * g[n]) / (n + 1)
            g[n + 1] = (v_frac * f[n] - f[n + 1]) / (n + 1)
            z[n + 1] = (z[n] + g[n + 1]) / 2
        return [float(abs(x)) for x in f], [float(abs(x)) for x in g], [float(abs(x)) for x in z]

    vL = Fraction(164985, 100000)
    fL, gL, zL = coeff_history(vL)
    ns = np.arange(56)
    maj2 = 2.0 * (2.0 / 3.0) ** ns
    maj4 = 4.0 * (2.0 / 3.0) ** ns

    ax2.semilogy(ns, maj4, "k--", lw=1.3, label=r"Majorant $4(2/3)^n$")
    ax2.semilogy(ns, maj2, "k:", lw=1.3, label=r"Majorant $2(2/3)^n$")
    ax2.semilogy(ns[1:], fL[1:], "o-", color="#1f4e79", ms=2.5, lw=1.1, label=r"$|f_n|$ ($v_L$)")
    ax2.semilogy(ns, gL, "s-", color="#00796b", ms=2.5, lw=1.1, label=r"$|g_n|$ ($v_L$)")
    ax2.semilogy(ns, zL, "^-", color="#ef6c00", ms=2.5, lw=1.0, alpha=0.85, label=r"$|z_n|$ ($v_L$)")
    ax2.axhline(8.0 * (2.0 / 3.0) ** 55, color="#c62828", ls="-.", lw=1.1,
                label=r"Tail $\leq 8(2/3)^{55} < 1.66\times 10^{-9}$")
    ax2.set_xlim(0, 56)
    ax2.set_ylim(1e-14, 1e2)
    ax2.set_xlabel(r"Taylor degree $n$")
    ax2.set_ylabel(r"Coefficient magnitude $|c_n|$")
    ax2.set_title("(b) Degree-55 rational Taylor bounds ($m=1$)")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, ncol=1, fontsize=7.6)
    ax2.grid(True, which="both", alpha=0.18, lw=0.5)

    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(out_dir / f"fig2_dive_threshold_and_cert.{ext}", bbox_inches="tight")
    plt.close(fig)


def make_intro_fig(intro_fig_dir: Path):
    intro_fig_dir.mkdir(parents=True, exist_ok=True)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    x = np.linspace(-5.0, 5.0, 400)
    ax1.plot(x, np.tanh(x), color="#1f4e79", lw=2.0, label=r"Mass kink $m\tanh(x)$")
    ax1.plot(x, -1.65 / (np.cosh(x) ** 2), color="#c62828", lw=2.0,
             label=r"Electrostatic well $-v\,\mathrm{sech}^2(x)$")
    ax1.axhline(0.0, color="#666666", lw=0.7, ls=":")
    ax1.set_xlim(-5.0, 5.0)
    ax1.set_ylim(-1.85, 1.25)
    ax1.set_xlabel(r"Dimensionless coordinate $\xi = x / L$")
    ax1.set_ylabel(r"Potential amplitude ($m = 1$)")
    ax1.set_title("(a) Kink mass and electrostatic well profiles")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax1.grid(True, alpha=0.22, lw=0.5)

    v_grid = np.linspace(0.0, 2.5, 51)
    jr_pts = []
    ev_pts = []
    for vv in v_grid:
        evals, _, _ = box_spectral_diagonalization(1.0, float(vv), L=36.0, N=240, Nq=1100)
        for ev in evals:
            t_ev = rk4_phase_lift(ev, 1.0, float(vv), 1200)
            j_val = round((t_ev / math.pi - 0.25) * 2.0)
            if j_val == 1:
                jr_pts.append((float(vv), ev))
            elif j_val == 2:
                ev_pts.append((float(vv), ev))
    vc_m1 = bisect_root(lambda vv: rk4_phase_lift(-1.0, 1.0, vv, 4000, 1e-7) - 0.75 * math.pi, 1.6, 1.7)
    jr_pts.append((vc_m1, -1.0))

    if jr_pts:
        xs, ys = zip(*jr_pts)
        ax2.plot(xs, ys, color="#c62828", lw=2.2, label="Jackiw-Rebbi (odd)")
    if ev_pts:
        xs, ys = zip(*ev_pts)
        ax2.plot(xs, ys, color="#00796b", lw=2.0, ls="--", label="Excited mode (even)")

    ax2.axvline(vc_m1, color="#111111", ls=":", lw=1.2)
    ax2.plot(vc_m1, -1.0, "o", color="#c62828", ms=6.0, zorder=6)
    ax2.axhspan(-1.2, -1.0, color="#d32f2f", alpha=0.10)
    ax2.axhspan(1.0, 1.2, color="#1976d2", alpha=0.10)
    ax2.axhline(-1.0, color="#333333", lw=0.8)
    ax2.axhline(1.0, color="#333333", lw=0.8)
    ax2.annotate("Supercritical dive\nat $v_{\\mathrm{crit}} \\approx 1.65$",
                 xy=(vc_m1, -1.0), xytext=(1.73, -0.72),
                 arrowprops=dict(arrowstyle="->", lw=0.8, color="#111111"),
                 fontsize=8.3)
    ax2.set_xlim(0.0, 2.5)
    ax2.set_ylim(-1.2, 1.2)
    ax2.set_xlabel(r"Well depth $v = V_0 L$")
    ax2.set_ylabel(r"Bound-state energy $E$")
    ax2.set_title("(b) Supercritical diving of the zero mode")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, bbox_to_anchor=(0.99, 0.88), fontsize=8.0)
    ax2.grid(True, alpha=0.22, lw=0.5)

    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(intro_fig_dir / f"fig1_intro_dive.{ext}", bbox_inches="tight")
    plt.close(fig)


def main():
    setup_style()
    root = Path(__file__).resolve().parent.parent
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir)
    make_fig2(fig_dir)
    make_intro_fig(root / "intro" / "figures")
    print("FIGURES GENERATED SUCCESSFULLY")


if __name__ == "__main__":
    main()
