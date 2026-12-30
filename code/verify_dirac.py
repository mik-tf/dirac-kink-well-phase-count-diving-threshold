#!/usr/bin/env python3
"""Independent verification suite (zero scipy) for:
  "Parity-Classified Phase-Lift Bound-State Count and Certified Supercritical
   Diving Threshold for the 1D Dirac Kink-Well System"

Covers:
  1. SymPy exact symbolic checks (coordinate Jacobian, phase-lift ODE, E = -m
     reduction, polynomial extraction of the general Taylor recurrence up to
     degree 8, v = 0 m = 1 edge resonances, Jackiw-Rebbi zero mode, subsolution
     convexity identity, and parity/chiral operator algebra).
  2. Exact fractions.Fraction degree-55 rational recurrence at m = 1, r = 2/3,
     proving S_inf(164985/100000) > 0 and S_inf(164986/100000) < 0 with
     tail < 2e-9, plus Blocker B1 regression verifying v = 2 fails at n = 1.
  3. High-precision mpmath (dps = 50) ODE and Taylor series cross-check
     for v_L, v_R, and independent 40-digit series roots v_crit(m).
  4. Pure-NumPy split-grid classical RK4 phase-lift solver (with exact edge
     Taylor starts, eps in {1e-7, 1e-8}, N in {4000, 8000}) verifying the
     analytic enclosure pi/4 + m*log(2) <= v_crit(m) <= pi/4 + m and exact
     m = 1, v = 0 threshold angles T(-1, 0) = pi/4, T(+1, 0) = 5*pi/4.
  5. Pure-NumPy spectral Galerkin diagonalization (numpy.linalg.eigh on
     [-L, L] with L = 36.0, N = 260 vs N = 300) matching filtered gap counts
     and parity expectations across v in {0.0, 0.5, 1.0, 1.5, 1.7, 2.5}.
"""

from fractions import Fraction
import json
import math
from pathlib import Path
import mpmath as mp
import numpy as np
import sympy as sp


def run_sympy_checks():
    xi, u, m, v, E, h = sp.symbols("xi u m v E h", real=True, positive=True)
    # 1. Coordinate Jacobian u = 1 - tanh(xi)
    u_expr = 1 - sp.tanh(xi)
    du_dxi = sp.simplify(sp.diff(u_expr, xi))
    sech2 = sp.simplify(1 / sp.cosh(xi) ** 2)
    u2u = sp.simplify(u_expr * (2 - u_expr))
    assert sp.simplify(du_dxi + u2u) == 0
    assert sp.simplify(sech2 - u2u) == 0

    # 2. Spinor ODE to phase ODE: theta'(u) = v + [E - m(1-u)cos(2theta)] / [u(2-u)]
    th_fn = sp.Function("theta")(u)
    r_fn = sp.Function("r")(u)
    f_sub = r_fn * sp.cos(th_fn)
    g_sub = r_fn * sp.sin(th_fn)
    rhs_f = (-v - (E + m * (1 - u)) / (u * (2 - u))) * g_sub
    rhs_g = (v + (E - m * (1 - u)) / (u * (2 - u))) * f_sub
    dth_expr = sp.simplify((f_sub * rhs_g - g_sub * rhs_f) / (r_fn**2))
    target_dth = v + (E - m * (1 - u) * sp.cos(2 * th_fn)) / (u * (2 - u))
    assert sp.simplify(sp.trigsimp(dth_expr - target_dth)) == 0

    # 3. E = -m substitution alpha = theta - pi/2
    al = sp.Symbol("alpha", real=True)
    alpha_rhs = sp.simplify(
        sp.trigsimp(target_dth.subs({E: -m, th_fn: al + sp.pi / 2}))
    )
    target_alpha = v - m * sp.cos(al) ** 2 / (2 - u) - m * sp.sin(al) ** 2 / u
    assert sp.simplify(sp.trigsimp(alpha_rhs - target_alpha)) == 0

    # 4. Symbolic coefficient extraction of the m = 1, E = -1 Taylor recurrence
    deg_sym = 8
    f_sym = [sp.Integer(0)] + [sp.Symbol(f"f{k}") for k in range(1, deg_sym + 1)]
    g_sym = [sp.Integer(1)] + [sp.Symbol(f"g{k}") for k in range(1, deg_sym + 1)]
    z_sym = [sp.Rational(1, 2)] + [sp.Symbol(f"z{k}") for k in range(1, deg_sym + 1)]
    f_poly = sum(f_sym[k] * u**k for k in range(deg_sym + 1))
    g_poly = sum(g_sym[k] * u**k for k in range(deg_sym + 1))
    z_poly = sum(z_sym[k] * u**k for k in range(deg_sym + 1))
    eq1 = sp.Poly(sp.expand(sp.diff(f_poly, u) - (z_poly - v * g_poly)), u)
    eq2 = sp.Poly(sp.expand(u * sp.diff(g_poly, u) - (u * v * f_poly - f_poly)), u)
    eq3 = sp.Poly(sp.expand((2 - u) * z_poly - g_poly), u)
    for n in range(deg_sym):
        assert sp.simplify(eq1.nth(n) - ((n + 1) * f_sym[n + 1] - (z_sym[n] - v * g_sym[n]))) == 0
        assert sp.simplify(eq2.nth(n + 1) - ((n + 1) * g_sym[n + 1] - (v * f_sym[n] - f_sym[n + 1]))) == 0
        assert sp.simplify(eq3.nth(n + 1) - (2 * z_sym[n + 1] - z_sym[n] - g_sym[n + 1])) == 0

    # 5. Exact m = 1, v = 0 edge resonances: E = -1 (u/2, 1-u/2) and E = +1 (u/2-1, -u/2)
    assert sp.simplify(sp.diff(u / 2, u) - (1 / (2 - u)) * (1 - u / 2)) == 0
    assert sp.simplify(sp.diff(1 - u / 2, u) + (1 / u) * (u / 2)) == 0
    assert sp.simplify(sp.diff(u / 2 - 1, u) + (1 / u) * (-u / 2)) == 0
    assert sp.simplify(sp.diff(-u / 2, u) - (1 / (2 - u)) * (u / 2 - 1)) == 0

    # 6. Bare Jackiw-Rebbi zero mode (v = 0, E = 0): normalized factored spinor [u(1-u/2)]^(m/2) (-1, 1)^T / sqrt(2)
    jr_amp = sp.cosh(xi) ** (-m)
    f_jr, g_jr = jr_amp, -jr_amp
    assert sp.simplify(-sp.diff(g_jr, xi) + m * sp.tanh(xi) * f_jr) == 0
    assert sp.simplify(sp.diff(f_jr, xi) - m * sp.tanh(xi) * g_jr) == 0
    fac_u = ((1 - u / 2) ** (m / 2)) / sp.sqrt(2)
    assert sp.limit(-fac_u, u, 0) == -1 / sp.sqrt(2)
    assert sp.limit(fac_u, u, 0) == 1 / sp.sqrt(2)

    # 7. Subsolution identity: cos^2(h u)/(2-u) + sin^2(h u)/u = 1/(2-u) + 2(1-u)/(u(2-u))*sin^2(h u)
    lhs_sub = sp.cos(h * u) ** 2 / (2 - u) + sp.sin(h * u) ** 2 / u
    rhs_sub = 1 / (2 - u) + 2 * (1 - u) / (u * (2 - u)) * sp.sin(h * u) ** 2
    assert sp.simplify(sp.trigsimp(lhs_sub - rhs_sub)) == 0

    # 8. Parity commutation P = Pi * sigma_x and v=0 chiral anticommutation
    sx = sp.Matrix([[0, 1], [1, 0]])
    sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    sz = sp.Matrix([[1, 0], [0, -1]])
    I2 = sp.eye(2)
    assert sp.simplify(sx * (-(-sp.I * sy)) * sx - (-sp.I * sy)) == sp.zeros(2, 2)
    assert sp.simplify(sx * (-sz) * sx - sz) == sp.zeros(2, 2)
    assert sp.simplify(sx * I2 * sx - I2) == sp.zeros(2, 2)
    assert sp.simplify(sx * (-sp.I * sy) * sx + (-sp.I * sy)) == sp.zeros(2, 2)
    assert sp.simplify(sx * sz * sx + sz) == sp.zeros(2, 2)

    return {
        "jacobian_residual": 0,
        "theta_ode_residual": 0,
        "alpha_ode_residual": 0,
        "recurrence_extraction_deg8_residual": 0,
        "edge_resonances_v0_m1_residual": 0,
        "jackiw_rebbi_residual": 0,
        "subsolution_identity_residual": 0,
        "parity_and_chiral_residuals": 0,
    }


def verify_rational_series(v_frac, deg=55):
    r = Fraction(2, 3)
    f = [Fraction(0)] * (deg + 1)
    g = [Fraction(0)] * (deg + 1)
    z = [Fraction(0)] * (deg + 1)
    f[0] = Fraction(0)
    g[0] = Fraction(1)
    z[0] = Fraction(1, 2)
    for n in range(deg):
        f[n + 1] = (z[n] - v_frac * g[n]) / (n + 1)
        g[n + 1] = (v_frac * f[n] - f[n + 1]) / (n + 1)
        z[n + 1] = (z[n] + g[n + 1]) / 2
    max_ratio = 0.0
    for n in range(deg + 1):
        rn = r**n
        assert abs(f[n]) <= 2 * rn
        assert abs(g[n]) <= 2 * rn
        assert abs(z[n]) <= 4 * rn
        max_ratio = max(
            max_ratio,
            float(abs(f[n]) / (2 * rn)),
            float(abs(g[n]) / (2 * rn)),
            float(abs(z[n]) / (4 * rn)),
        )
    S_deg = sum(f[n] + g[n] for n in range(deg + 1))
    tail_bound = 8 * (r**deg)
    assert tail_bound == 12 * (r ** (deg + 1))
    return S_deg, tail_bound, max_ratio


def mpmath_series_fg(m_mp, v_mp, deg=100):
    f = [mp.mpf(0)] * (deg + 1)
    g = [mp.mpf(0)] * (deg + 1)
    z = [mp.mpf(0)] * (deg + 1)
    g[0] = mp.mpf(1)
    z[0] = mp.mpf("0.5")
    for n in range(deg):
        f[n + 1] = (m_mp * z[n] - v_mp * g[n]) / (n + 1)
        g[n + 1] = (v_mp * f[n] - m_mp * f[n + 1]) / (n + 1)
        z[n + 1] = (z[n] + g[n + 1]) / 2
    return sum(f[n] + g[n] for n in range(deg + 1))


def mpmath_crosscheck(vL_frac, vR_frac):
    mp.mp.dps = 50
    sL = mpmath_series_fg(mp.mpf(1), mp.mpf(vL_frac.numerator) / vL_frac.denominator, 90)
    sR = mpmath_series_fg(mp.mpf(1), mp.mpf(vR_frac.numerator) / vR_frac.denominator, 90)
    assert sL > 0 and sR < 0

    def fg_diff(v_val):
        def rhs(u, y):
            f_u, g_u = y
            return [(1 / (2 - u) - v_val) * g_u, (v_val - 1 / u) * f_u]
        eps = mp.mpf("1e-12")
        f0 = (mp.mpf("0.5") - v_val) * eps
        g0 = mp.mpf(1) + (v_val - mp.mpf("0.5")) * eps
        sol = mp.odefun(rhs, eps, [f0, g0], tol=mp.mpf("1e-30"))
        f1, g1 = sol(mp.mpf(1))
        return f1 + g1

    odeL = fg_diff(mp.mpf(vL_frac.numerator) / vL_frac.denominator)
    odeR = fg_diff(mp.mpf(vR_frac.numerator) / vR_frac.denominator)
    diffL = abs(sL - odeL)
    diffR = abs(sR - odeR)
    assert diffL < mp.mpf("5e-25") and diffR < mp.mpf("5e-25")
    return {
        "mpmath_S90_vL": mp.nstr(sL, 20),
        "mpmath_S90_vR": mp.nstr(sR, 20),
        "mpmath_ode_vL": mp.nstr(odeL, 20),
        "mpmath_ode_vR": mp.nstr(odeR, 20),
        "diff_vL": mp.nstr(diffL, 6),
        "diff_vR": mp.nstr(diffR, 6),
    }


def rk4_phase_lift(E, m, v, n_steps=4000, eps=1e-7):
    """Split-grid classical RK4 on [eps, 1] with exact endpoint Taylor starts."""
    if E == -m:
        th0 = 0.5 * math.pi
        c1 = v - 0.5 * m
        c2 = -0.5 * (0.25 * m + m * c1 * c1)
        th = th0 + c1 * eps + c2 * eps * eps
    elif E == m:
        th0 = math.pi
        c1 = v + 0.5 * m
        c2 = 0.5 * (0.25 * m + m * c1 * c1)
        th = th0 + c1 * eps + c2 * eps * eps
    else:
        dm = m - E
        dp = m + E
        s = 0.5 * math.sqrt(dm * dp)
        y0_f = -math.sqrt(dp / (2.0 * m))
        y0_g = math.sqrt(dm / (2.0 * m))
        th0 = math.atan2(y0_g, y0_f)
        dth0 = (v + 0.5 * E) / (1.0 + 2.0 * s)
        th = th0 + dth0 * eps

    def f_rhs(u, y):
        return v + (E - m * (1.0 - u) * math.cos(2.0 * y)) / (u * (2.0 - u))

    u_break = 0.05
    n1 = n_steps // 2
    n2 = n_steps - n1
    s_grid = np.linspace(math.log(eps), math.log(u_break), n1 + 1)
    for i in range(n1):
        ds = s_grid[i + 1] - s_grid[i]
        s0 = s_grid[i]
        u0 = math.exp(s0)
        um = math.exp(s0 + 0.5 * ds)
        u1 = math.exp(s0 + ds)
        k1 = u0 * f_rhs(u0, th)
        k2 = um * f_rhs(um, th + 0.5 * ds * k1)
        k3 = um * f_rhs(um, th + 0.5 * ds * k2)
        k4 = u1 * f_rhs(u1, th + ds * k3)
        th += (ds / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)

    du = (1.0 - u_break) / n2
    u = u_break
    for _ in range(n2):
        k1 = f_rhs(u, th)
        k2 = f_rhs(u + 0.5 * du, th + 0.5 * du * k1)
        k3 = f_rhs(u + 0.5 * du, th + 0.5 * du * k2)
        k4 = f_rhs(u + du, th + du * k3)
        th += (du / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        u += du
    return th


def bisect_root(fn, a, b, tol=1e-13):
    fa = fn(a)
    fb = fn(b)
    assert fa * fb <= 0.0
    for _ in range(90):
        mid = 0.5 * (a + b)
        if b - a < tol:
            return mid
        fm = fn(mid)
        if fa * fm <= 0.0:
            b, fb = mid, fm
        else:
            a, fa = mid, fm
    return 0.5 * (a + b)


def box_spectral_diagonalization(m, v, L=36.0, N=260, Nq=1300):
    """Pure-NumPy Galerkin matrix for H on [-L, L] with f(+-L) = 0, g free."""
    dx = (2.0 * L) / Nq
    x = -L + (np.arange(Nq) + 0.5) * dx
    k_idx = np.arange(1, N + 1)[:, None]
    j_idx = np.arange(0, N + 1)[:, None]

    phi = math.sqrt(1.0 / L) * np.sin(k_idx * math.pi * (x[None, :] + L) / (2.0 * L))
    psi = math.sqrt(1.0 / L) * np.cos(j_idx * math.pi * (x[None, :] + L) / (2.0 * L))
    psi[0, :] = math.sqrt(1.0 / (2.0 * L))

    mtanh = m * np.tanh(x)
    vsech = v / (np.cosh(x) ** 2)
    V1 = mtanh - vsech
    V2 = -mtanh - vsech

    M11 = (phi * V1[None, :]) @ phi.T * dx
    M22 = (psi * V2[None, :]) @ psi.T * dx

    M12 = np.zeros((N, N + 1))
    for k in range(1, N + 1):
        M12[k - 1, k] = (k * math.pi) / (2.0 * L)

    H = np.zeros((2 * N + 1, 2 * N + 1))
    H[:N, :N] = M11
    H[:N, N:] = M12
    H[N:, :N] = M12.T
    H[N:, N:] = M22

    evals, evecs = np.linalg.eigh(H)
    gap_mask = (evals > -m + 5e-4) & (evals < m - 5e-4)
    gap_evals = evals[gap_mask]
    gap_vecs = evecs[:, gap_mask]

    par_exp = []
    par_signs = []
    for col in range(gap_vecs.shape[1]):
        c_f = gap_vecs[:N, col]
        c_g = gap_vecs[N:, col]
        f_val = c_f @ phi
        g_val = c_g @ psi
        p_exp = float(np.sum(f_val * g_val[::-1] + g_val * f_val[::-1]) * dx)
        par_exp.append(p_exp)
        par_signs.append(1 if p_exp >= 0 else -1)
    return gap_evals.tolist(), par_signs, par_exp


def main():
    sym_res = run_sympy_checks()

    vL = Fraction(164985, 100000)
    vR = Fraction(164986, 100000)
    SL, tailL, mrL = verify_rational_series(vL, 55)
    SR, tailR, mrR = verify_rational_series(vR, 55)
    assert SL > Fraction(1, 10**6)
    assert SR < Fraction(-1, 10**5)
    assert tailL < Fraction(2, 10**9)
    assert SL - tailL > 0 and SR + tailR < 0

    # Blocker B1 regression: v = 2 violates the n = 1 bound |f_1| <= 2*(2/3)
    f1_at_2 = Fraction(1, 2) - Fraction(2, 1)
    assert abs(f1_at_2) == Fraction(3, 2) > Fraction(4, 3)

    mp_res = mpmath_crosscheck(vL, vR)

    # Exact m = 1, v = 0 endpoint phase check and adjacent interior floats
    T_m1_0 = rk4_phase_lift(-1.0, 1.0, 0.0, 4000, eps=1e-7)
    T_p1_0 = rk4_phase_lift(1.0, 1.0, 0.0, 4000, eps=1e-7)
    assert abs(T_m1_0 / math.pi - 0.25) < 1e-11
    assert abs(T_p1_0 / math.pi - 1.25) < 1e-11
    E_adj_hi = math.nextafter(1.0, 0.0)
    E_adj_lo = math.nextafter(-1.0, 0.0)
    T_adj_hi = rk4_phase_lift(E_adj_hi, 1.0, 0.0, 4000, eps=1e-7)
    T_adj_lo = rk4_phase_lift(E_adj_lo, 1.0, 0.0, 4000, eps=1e-7)
    exact_adj_hi = math.atan(math.sqrt((1.0 - E_adj_hi) * (1.0 + E_adj_hi)) / E_adj_hi)
    exact_adj_lo = math.atan(math.sqrt((1.0 - E_adj_lo) * (1.0 + E_adj_lo)) / abs(E_adj_lo))
    assert T_adj_hi < 1.25 * math.pi and abs(T_adj_hi - (1.25 * math.pi - exact_adj_hi)) < 1e-10
    assert T_adj_lo > 0.25 * math.pi and abs(T_adj_lo - (0.25 * math.pi + exact_adj_lo)) < 1e-10

    # Analytic enclosure & ODE phase-lift root across m, cross-checked against 40-digit series
    mp.mp.dps = 40
    m_list = [0.25, 0.5, 1.0, 1.5, 2.5]
    vcrit_rows = []
    for m_val in m_list:
        lb = 0.25 * math.pi + m_val * math.log(2.0)
        ub = 0.25 * math.pi + m_val
        vc_4k = bisect_root(lambda vv: rk4_phase_lift(-m_val, m_val, vv, 4000, 1e-7) - 0.75 * math.pi,
                            lb - 0.05, ub + 0.05)
        vc_8k = bisect_root(lambda vv: rk4_phase_lift(-m_val, m_val, vv, 8000, 1e-8) - 0.75 * math.pi,
                            lb - 0.05, ub + 0.05)
        m_mp = mp.mpf(str(m_val))
        vc_mp = mp.findroot(
            lambda vv: mpmath_series_fg(m_mp, vv, 100),
            (mp.mpf(str(lb - 0.02)), mp.mpf(str(ub + 0.02))),
            solver="anderson",
        )
        assert lb <= vc_8k <= ub
        assert abs(vc_4k - vc_8k) < 1e-10
        assert abs(vc_8k - float(vc_mp)) < 1e-10
        vcrit_rows.append({
            "m": m_val,
            "lb": lb,
            "v_crit_rk4": vc_8k,
            "v_crit_mp40": mp.nstr(vc_mp, 16),
            "rk4_grid_eps_diff": abs(vc_4k - vc_8k),
            "rk4_vs_mp40_diff": abs(vc_8k - float(vc_mp)),
            "ub": ub,
        })

    # Parity lattice vs Box spectral diagonalization at m = 1 (exact E = -1 and E = +1 endpoints)
    v_list = [0.0, 0.5, 1.0, 1.5, 1.7, 2.5]
    spectral_rows = []
    for v_val in v_list:
        T_low = rk4_phase_lift(-1.0, 1.0, v_val, 4000, eps=1e-7)
        T_high = rk4_phase_lift(1.0, 1.0, v_val, 4000, eps=1e-7)
        j_indices = [j for j in range(-2, 12)
                     if T_low + 1e-6 < (0.25 + 0.5 * j) * math.pi < T_high - 1e-6]
        expected_parities = [1 if j % 2 == 0 else -1 for j in j_indices]
        evals_260, par_260, pexp_260 = box_spectral_diagonalization(1.0, v_val, L=36.0, N=260, Nq=1300)
        evals_300, par_300, pexp_300 = box_spectral_diagonalization(1.0, v_val, L=36.0, N=300, Nq=1300)
        assert len(evals_260) == len(j_indices) and len(evals_300) == len(j_indices)
        assert par_260 == expected_parities and par_300 == expected_parities
        for pe in pexp_260 + pexp_300:
            assert abs(abs(pe) - 1.0) < 5e-3
        max_gal_diff = max(abs(a - b) for a, b in zip(evals_260, evals_300)) if evals_260 else 0.0
        assert max_gal_diff < 1e-5
        spectral_rows.append({
            "v": v_val,
            "T_low_over_pi": T_low / math.pi,
            "T_high_over_pi": T_high / math.pi,
            "lattice_j": j_indices,
            "count": len(j_indices),
            "evals": evals_260,
            "parities": par_260,
            "raw_parity_exp": pexp_260,
            "galerkin_max_eval_shift": max_gal_diff,
        })

    out_dir = Path(__file__).resolve().parent.parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "sympy": sym_res,
        "rational_series": {
            "vL": "164985/100000",
            "S55_vL": float(SL),
            "vR": "164986/100000",
            "S55_vR": float(SR),
            "tail_bound": float(tailL),
            "max_maj_ratio": max(mrL, mrR),
            "b1_regression_v2_f1_abs": str(abs(f1_at_2)),
        },
        "mpmath": mp_res,
        "m1_v0_edge_phases_over_pi": {
            "T_minus_1": round(T_m1_0 / math.pi, 12),
            "T_plus_1": round(T_p1_0 / math.pi, 12),
        },
        "vcrit_curve": vcrit_rows,
        "spectral_parity_match": spectral_rows,
    }
    (out_dir / "dirac_data.json").write_text(json.dumps(payload, indent=2) + "\n")

    print("=== SYMPY IDENTITIES ===")
    for k, val in sym_res.items():
        print(f"  {k}: residual={val}")
    print("=== EXACT RATIONAL CERTIFICATE (m=1, deg=55, r=2/3) ===")
    print(f"  vL = {vL}: S_55 = {float(SL):+.12e}, S_inf >= {float(SL - tailL):+.12e} > 0")
    print(f"  vR = {vR}: S_55 = {float(SR):+.12e}, S_inf <= {float(SR + tailR):+.12e} < 0")
    print(f"  tail <= 8*(2/3)^55 = {float(tailL):.6e} < 2e-9, max_maj_ratio = {max(mrL, mrR):.6f}")
    print(f"  B1 regression at v=2: |f_1(2)| = {abs(f1_at_2)} > 4/3 (counterexample confirmed)")
    print("=== MPMATH DPS=50 CROSS-CHECK ===")
    for k, val in mp_res.items():
        print(f"  {k}: {val}")
    print("=== V_CRIT(m) ANALYTIC ENCLOSURE, RK4 & 40-DIGIT SERIES ===")
    for row in vcrit_rows:
        print(f"  m={row['m']:4.2f}: lb={row['lb']:.6f} <= v_crit={row['v_crit_mp40']} <= ub={row['ub']:.6f} (rk4_ok)")
    print("=== PARITY LATTICE VS BOX GALERKIN DIAGONALIZATION (m=1, L=36, N=260 vs 300) ===")
    for row in spectral_rows:
        print(f"  v={row['v']:4.2f}: T(-1)={row['T_low_over_pi']:.5f}pi, T(1)={row['T_high_over_pi']:.5f}pi, "
              f"j={row['lattice_j']}, par={row['parities']}, pexp={[round(x, 6) for x in row['raw_parity_exp']]}, "
              f"evals={[round(x, 6) for x in row['evals']]}")
    print("ALL PYTHON CHECKS PASSED")


if __name__ == "__main__":
    main()
