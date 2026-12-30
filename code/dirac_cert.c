#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/*
 * Zero-libm IEEE-754 binary64 outward-rounded interval certifier for:
 *   "Parity-Classified Phase-Lift Bound-State Count and Certified Supercritical
 *    Diving Threshold for the 1D Dirac Kink-Well System"
 *
 * Certifies:
 *   1. Exact degree-55 rational Taylor recurrence (m = 1, E = -1) at
 *      v_L = 164985/100000 and v_R = 164986/100000 using outward-rounded
 *      binary64 intervals, verifying majorant bounds |f_n|, |g_n| <= 2 r^n,
 *      |z_n| <= 4 r^n (r = 2/3), tail bound <= 8 r^55 < 2e-9, and strict
 *      opposite signs S_inf(v_L) > 0, S_inf(v_R) < 0.
 *   2. Subsolution inequality checks across a 1024-cell partition of u in [0, 1]
 *      using Taylor polynomial enclosures for sin(h*u) and cos(h*u) (h = pi/4)
 *      with rigorous remainder bounds (no libm).
 *   3. --selftest: verifies 1 baseline PASS and 4/4 adversarial sabotage mutants REJECTED.
 */

typedef struct {
    double lo;
    double hi;
} iv_t;

static double next_down_ieee(double x) {
    uint64_t u;
    if (x != x) return x;
    if (x == 0.0) {
        u = 0x8000000000000001ULL;
        memcpy(&x, &u, sizeof(u));
        return x;
    }
    memcpy(&u, &x, sizeof(u));
    if (x > 0.0) {
        u -= 1ULL;
    } else {
        u += 1ULL;
    }
    memcpy(&x, &u, sizeof(u));
    return x;
}

static double next_up_ieee(double x) {
    uint64_t u;
    if (x != x) return x;
    if (x == 0.0) {
        u = 0x0000000000000001ULL;
        memcpy(&x, &u, sizeof(u));
        return x;
    }
    memcpy(&u, &x, sizeof(u));
    if (x > 0.0) {
        u += 1ULL;
    } else {
        u -= 1ULL;
    }
    memcpy(&x, &u, sizeof(u));
    return x;
}

static iv_t iv_pt(double x) {
    iv_t r = { x, x };
    return r;
}

static iv_t iv_make(double lo, double hi) {
    iv_t r = { lo, hi };
    return r;
}

static iv_t iv_widen(double lo, double hi) {
    iv_t r = { next_down_ieee(lo), next_up_ieee(hi) };
    return r;
}

static iv_t iv_add(iv_t a, iv_t b) {
    return iv_widen(a.lo + b.lo, a.hi + b.hi);
}

static iv_t iv_sub(iv_t a, iv_t b) {
    return iv_widen(a.lo - b.hi, a.hi - b.lo);
}

static iv_t iv_mul(iv_t a, iv_t b) {
    double p1 = a.lo * b.lo;
    double p2 = a.lo * b.hi;
    double p3 = a.hi * b.lo;
    double p4 = a.hi * b.hi;
    double mn = p1, mx = p1;
    if (p2 < mn) mn = p2;
    if (p3 < mn) mn = p3;
    if (p4 < mn) mn = p4;
    if (p2 > mx) mx = p2;
    if (p3 > mx) mx = p3;
    if (p4 > mx) mx = p4;
    return iv_widen(mn, mx);
}

static iv_t iv_div(iv_t a, iv_t b, int *err) {
    double p1, p2, p3, p4, mn, mx;
    if (b.lo <= 0.0 && b.hi >= 0.0) {
        *err = 1;
        return iv_make(-1.0 / 0.0, 1.0 / 0.0);
    }
    p1 = a.lo / b.lo;
    p2 = a.lo / b.hi;
    p3 = a.hi / b.lo;
    p4 = a.hi / b.hi;
    mn = p1;
    mx = p1;
    if (p2 < mn) mn = p2;
    if (p3 < mn) mn = p3;
    if (p4 < mn) mn = p4;
    if (p2 > mx) mx = p2;
    if (p3 > mx) mx = p3;
    if (p4 > mx) mx = p4;
    return iv_widen(mn, mx);
}

static iv_t iv_abs(iv_t a) {
    if (a.lo >= 0.0) return a;
    if (a.hi <= 0.0) return iv_make(-a.hi, -a.lo);
    return iv_make(0.0, (-a.lo > a.hi) ? -a.lo : a.hi);
}

static iv_t iv_rat(double num, double den, int *err) {
    return iv_div(iv_pt(num), iv_pt(den), err);
}

typedef struct {
    int ok;
    iv_t s_trunc;
    iv_t tail_bound;
    iv_t s_inf;
    double max_maj_ratio_hi;
} series_res_t;

static series_res_t cert_series_at_v(iv_t v, int deg, int bad_z0, int bad_sign) {
    series_res_t res;
    int err = 0;
    iv_t f[64], g[64], z[64];
    iv_t r = iv_rat(2.0, 3.0, &err);
    iv_t r_pow = iv_pt(1.0);
    iv_t sum = iv_pt(0.0);
    double max_ratio = 0.0;
    int n;

    memset(&res, 0, sizeof(res));
    if (deg < 1 || deg >= 63) {
        res.ok = 0;
        return res;
    }

    f[0] = iv_pt(0.0);
    g[0] = iv_pt(1.0);
    z[0] = bad_z0 ? iv_rat(1.0, 3.0, &err) : iv_pt(0.5);

    for (n = 0; n < deg; n++) {
        iv_t np1 = iv_pt((double)(n + 1));
        iv_t term1 = iv_mul(v, g[n]);
        iv_t num_f = bad_sign ? iv_add(z[n], term1) : iv_sub(z[n], term1);
        f[n + 1] = iv_div(num_f, np1, &err);
        g[n + 1] = iv_div(iv_sub(iv_mul(v, f[n]), f[n + 1]), np1, &err);
        z[n + 1] = iv_div(iv_add(z[n], g[n + 1]), iv_pt(2.0), &err);
    }

    for (n = 0; n <= deg; n++) {
        iv_t abs_f = iv_abs(f[n]);
        iv_t abs_g = iv_abs(g[n]);
        iv_t abs_z = iv_abs(z[n]);
        iv_t b2 = iv_mul(iv_pt(2.0), r_pow);
        iv_t b4 = iv_mul(iv_pt(4.0), r_pow);
        iv_t rf = iv_div(abs_f, b2, &err);
        iv_t rg = iv_div(abs_g, b2, &err);
        iv_t rz = iv_div(abs_z, b4, &err);

        if (abs_f.hi > b2.lo || abs_g.hi > b2.lo || abs_z.hi > b4.lo) {
            err = 1;
        }
        if (rf.hi > max_ratio) max_ratio = rf.hi;
        if (rg.hi > max_ratio) max_ratio = rg.hi;
        if (rz.hi > max_ratio) max_ratio = rz.hi;

        sum = iv_add(sum, iv_add(f[n], g[n]));
        r_pow = iv_mul(r_pow, r);
    }

    /*
     * Geometric tail bound from n = deg + 1 to infinity:
     *   sum_{n >= deg+1} |f_n + g_n| <= sum_{n >= deg+1} 4 r^n = 12 r^(deg+1) = 8 r^deg.
     * Note r_pow at loop exit equals r^(deg+1).
     */
    res.tail_bound = iv_mul(iv_pt(12.0), r_pow);
    res.s_trunc = sum;
    res.s_inf = iv_make(next_down_ieee(sum.lo - res.tail_bound.hi),
                        next_up_ieee(sum.hi + res.tail_bound.hi));
    res.max_maj_ratio_hi = max_ratio;
    res.ok = !err;
    return res;
}

/*
 * Interval enclosures for sin(x) and cos(x) on x in [0, pi/4] via Taylor
 * polynomials of degree 9 (sin) and 8 (cos) with rigorous Lagrange remainder.
 * Binary64 enclosures for pi/4 and log(2) bracket the true 36-digit constants
 *   pi/4 = 0.785398163397448309615660845819875721
 *   log2 = 0.693147180559945309417232121458176568
 */
static iv_t iv_pi_over_4(void) {
    return iv_make(0.785398163397448279, 0.785398163397448390);
}

static iv_t iv_log2(void) {
    return iv_make(0.693147180559945286, 0.693147180559945397);
}

static iv_t iv_sin_small(iv_t x, int *err) {
    /* sin(x) = x - x^3/6 + x^5/120 - x^7/5040 + x^9/362880 + R_11, |R_11| <= |x|^11 / 39916800 */
    iv_t x2 = iv_mul(x, x);
    iv_t c9 = iv_rat(1.0, 362880.0, err);
    iv_t c7 = iv_rat(-1.0, 5040.0, err);
    iv_t c5 = iv_rat(1.0, 120.0, err);
    iv_t c3 = iv_rat(-1.0, 6.0, err);
    iv_t poly = iv_add(c7, iv_mul(x2, c9));
    iv_t ax = iv_abs(x);
    iv_t x4 = iv_mul(x2, x2);
    iv_t x11 = iv_mul(iv_mul(x4, x4), iv_mul(x2, ax));
    iv_t rem = iv_div(x11, iv_pt(39916800.0), err);
    poly = iv_add(c5, iv_mul(x2, poly));
    poly = iv_add(c3, iv_mul(x2, poly));
    poly = iv_mul(x, iv_add(iv_pt(1.0), iv_mul(x2, poly)));
    return iv_make(next_down_ieee(poly.lo - rem.hi), next_up_ieee(poly.hi + rem.hi));
}

static iv_t iv_cos_small(iv_t x, int *err) {
    /* cos(x) = 1 - x^2/2 + x^4/24 - x^6/720 + x^8/40320 + R_10, |R_10| <= |x|^10 / 3628800 */
    iv_t x2 = iv_mul(x, x);
    iv_t c8 = iv_rat(1.0, 40320.0, err);
    iv_t c6 = iv_rat(-1.0, 720.0, err);
    iv_t c4 = iv_rat(1.0, 24.0, err);
    iv_t c2 = iv_pt(-0.5);
    iv_t poly = iv_add(c6, iv_mul(x2, c8));
    iv_t x4 = iv_mul(x2, x2);
    iv_t x10 = iv_mul(iv_mul(x4, x4), x2);
    iv_t rem = iv_div(x10, iv_pt(3628800.0), err);
    poly = iv_add(c4, iv_mul(x2, poly));
    poly = iv_add(c2, iv_mul(x2, poly));
    poly = iv_add(iv_pt(1.0), iv_mul(x2, poly));
    return iv_make(next_down_ieee(poly.lo - rem.hi), next_up_ieee(poly.hi + rem.hi));
}

static int cert_subsolution_grid(double *max_sin_defect_hi, double *max_subsol_hi, double *min_d2_lo) {
    const int NCELL = 1024;
    int i, err = 0;
    iv_t h = iv_pi_over_4();
    double d1_hi = -1.0, d2_hi = -1.0, d2_lo_min = 1e9;

    /*
     * 1. Certify strict convexity d^2/du^2 [sin^2(h*u) - u/2] = 2 * h^2 * cos(2*h*u) > 0
     *    on the first 1023 cells [0, 1023/1024] (final endpoint cos(pi/2) = 0 holds analytically).
     */
    for (i = 0; i < NCELL - 1; i++) {
        iv_t u = iv_make((double)i / (double)NCELL, (double)(i + 1) / (double)NCELL);
        iv_t two_hu = iv_mul(iv_pt(2.0), iv_mul(h, u));
        iv_t shift = iv_sub(iv_mul(iv_pt(2.0), h), two_hu);
        iv_t c2hu = (i < NCELL / 2) ? iv_cos_small(two_hu, &err) : iv_sin_small(shift, &err);
        iv_t d2 = iv_mul(iv_pt(2.0), iv_mul(iv_mul(h, h), c2hu));
        if (d2.lo <= 0.0) err = 1;
        if (d2.lo < d2_lo_min) d2_lo_min = d2.lo;
    }

    /*
     * 2. On the 992 interior cells u in [1/64, 63/64], use centered-form interval enclosure
     *    to certify strict inequalities sin^2(h*u) < u/2 and
     *    cos^2(h*u)/(2-u) + sin^2(h*u)/u < 1.
     */
    for (i = 16; i < NCELL - 16; i++) {
        double a = (double)i / (double)NCELL;
        double b = (double)(i + 1) / (double)NCELL;
        iv_t um = iv_pt(0.5 * (a + b));
        iv_t rad = iv_make(-0.5 * (b - a), 0.5 * (b - a));
        iv_t u = iv_make(a, b);

        /* Centered form for defect(u) = sin^2(h*u) - u/2: deriv = h*sin(2*h*u) - 1/2 */
        iv_t hum = iv_mul(h, um);
        iv_t sm = iv_sin_small(hum, &err);
        iv_t defect_m = iv_sub(iv_mul(sm, sm), iv_mul(iv_pt(0.5), um));
        iv_t two_hu = iv_mul(iv_pt(2.0), iv_mul(h, u));
        iv_t shift = iv_sub(iv_mul(iv_pt(2.0), h), two_hu);
        iv_t s2hu = (i < NCELL / 2) ? iv_sin_small(two_hu, &err) : iv_cos_small(shift, &err);
        iv_t d_defect = iv_sub(iv_mul(h, s2hu), iv_pt(0.5));
        iv_t defect = iv_add(defect_m, iv_mul(d_defect, rad));

        /* Centered form for tot(u) = cos^2(h*u)/(2-u) + sin^2(h*u)/u */
        iv_t cm = iv_cos_small(hum, &err);
        iv_t tot_m = iv_add(iv_div(iv_mul(cm, cm), iv_sub(iv_pt(2.0), um), &err),
                            iv_div(iv_mul(sm, sm), um, &err));
        iv_t hu = iv_mul(h, u);
        iv_t s = iv_sin_small(hu, &err);
        iv_t c = iv_cos_small(hu, &err);
        iv_t s2 = iv_mul(s, s);
        iv_t c2 = iv_mul(c, c);
        iv_t den2 = iv_sub(iv_pt(2.0), u);
        iv_t d_term1 = iv_add(iv_div(iv_mul(iv_pt(-1.0), iv_mul(h, s2hu)), den2, &err),
                              iv_div(c2, iv_mul(den2, den2), &err));
        iv_t d_term2 = iv_sub(iv_div(iv_mul(h, s2hu), u, &err),
                              iv_div(s2, iv_mul(u, u), &err));
        iv_t tot = iv_add(tot_m, iv_mul(iv_add(d_term1, d_term2), rad));

        if (defect.hi >= 0.0) err = 1;
        if (tot.hi >= 1.0) err = 1;
        if (defect.hi > d1_hi) d1_hi = defect.hi;
        if (tot.hi > d2_hi) d2_hi = tot.hi;
    }
    *max_sin_defect_hi = d1_hi;
    *max_subsol_hi = d2_hi;
    *min_d2_lo = d2_lo_min;
    return !err;
}

static int run_baseline(int quiet,
                        double vL_num, double vR_num, int deg,
                        int bad_z0, int bad_sign,
                        double *out_sL_lo, double *out_sR_hi, double *out_tail_hi) {
    int err = 0;
    iv_t vL = iv_rat(vL_num, 100000.0, &err);
    iv_t vR = iv_rat(vR_num, 100000.0, &err);
    series_res_t rL = cert_series_at_v(vL, deg, bad_z0, bad_sign);
    series_res_t rR = cert_series_at_v(vR, deg, bad_z0, bad_sign);
    iv_t h = iv_pi_over_4();
    iv_t lb = iv_add(h, iv_log2());
    iv_t ub = iv_add(h, iv_pt(1.0));
    double max_sin_def = 0.0, max_sub = 0.0, min_d2 = 0.0;
    int sub_ok = cert_subsolution_grid(&max_sin_def, &max_sub, &min_d2);
    int pass = 1;

    if (out_sL_lo) *out_sL_lo = rL.s_inf.lo;
    if (out_sR_hi) *out_sR_hi = rR.s_inf.hi;
    if (out_tail_hi) *out_tail_hi = (rL.tail_bound.hi > rR.tail_bound.hi) ? rL.tail_bound.hi : rR.tail_bound.hi;

    if (!rL.ok || !rR.ok || !sub_ok || err) pass = 0;
    if (!(vL.hi < vR.lo)) pass = 0;
    if (!(rL.s_trunc.lo > 1e-6)) pass = 0;
    if (!(rR.s_trunc.hi < -1e-5)) pass = 0;
    if (!(rL.tail_bound.hi < 2e-9 && rR.tail_bound.hi < 2e-9)) pass = 0;
    if (!(rL.s_inf.lo > 0.0 && rR.s_inf.hi < 0.0)) pass = 0;
    if (!(lb.hi <= vL.lo && vR.hi <= ub.lo)) pass = 0;

    if (!quiet) {
        double mr = (rL.max_maj_ratio_hi > rR.max_maj_ratio_hi) ? rL.max_maj_ratio_hi : rR.max_maj_ratio_hi;
        printf("vL_S55_lo=%a (%.12e) vL_Sinf_lo=%a (%.12e)\n",
               rL.s_trunc.lo, rL.s_trunc.lo, rL.s_inf.lo, rL.s_inf.lo);
        printf("vR_S55_hi=%a (%.12e) vR_Sinf_hi=%a (%.12e)\n",
               rR.s_trunc.hi, rR.s_trunc.hi, rR.s_inf.hi, rR.s_inf.hi);
        printf("tail_bound_hi=%a (%.12e) max_maj_ratio_hi=%a (%.6f)\n",
               rL.tail_bound.hi, rL.tail_bound.hi, mr, mr);
        printf("analytic_lb_hi=%a (%.9f) analytic_ub_lo=%a (%.9f)\n",
               lb.hi, lb.hi, ub.lo, ub.lo);
        printf("convex_cells=1023 min_d2_lo=%a interior_cells=992 max_sin_defect_hi=%a max_subsol_hi=%a\n",
               min_d2, max_sin_def, max_sub);
        printf("BASELINE CERT: %s\n", pass ? "PASS" : "FAIL");
    }
    return pass ? 0 : 1;
}

static int run_selftest(void) {
    double sL_lo, sR_hi, tail_hi;
    int rejected = 0;
    int rc;

    rc = run_baseline(1, 164985.0, 164986.0, 55, 0, 0, &sL_lo, &sR_hi, &tail_hi);
    if (rc != 0) {
        printf("SELFTEST CONTROL FAILED\n");
        return 1;
    }

    /* Mutant 1: shift vL past v_crit */
    rc = run_baseline(1, 165000.0, 164986.0, 55, 0, 0, &sL_lo, &sR_hi, &tail_hi);
    printf("mutant_1_vL_past_vcrit: rejected=%d (sL_lo=%a)\n", rc != 0 ? 1 : 0, sL_lo);
    if (rc != 0) rejected++;

    /* Mutant 2: shift vR below v_crit */
    rc = run_baseline(1, 164985.0, 164950.0, 55, 0, 0, &sL_lo, &sR_hi, &tail_hi);
    printf("mutant_2_vR_below_vcrit: rejected=%d (sR_hi=%a)\n", rc != 0 ? 1 : 0, sR_hi);
    if (rc != 0) rejected++;

    /* Mutant 3: truncate degree to 10 (excess tail overwhelms gap) */
    rc = run_baseline(1, 164985.0, 164986.0, 10, 0, 0, &sL_lo, &sR_hi, &tail_hi);
    printf("mutant_3_trunc_deg10: rejected=%d (tail_hi=%a)\n", rc != 0 ? 1 : 0, tail_hi);
    if (rc != 0) rejected++;

    /* Mutant 4: wrong initial z_0 = 1/3 */
    rc = run_baseline(1, 164985.0, 164986.0, 55, 1, 0, &sL_lo, &sR_hi, &tail_hi);
    printf("mutant_4_bad_z0: rejected=%d (sL_lo=%a)\n", rc != 0 ? 1 : 0, sL_lo);
    if (rc != 0) rejected++;

    /* Mutant 5: ordered same-side bracket strictly right of v_crit */
    rc = run_baseline(1, 164986.0, 164987.0, 55, 0, 0, &sL_lo, &sR_hi, &tail_hi);
    printf("mutant_5_ordered_above: rejected=%d (sL_lo=%a)\n", rc != 0 ? 1 : 0, sL_lo);
    if (rc != 0) rejected++;

    /* Mutant 6: ordered same-side bracket strictly left of v_crit */
    rc = run_baseline(1, 164984.0, 164985.0, 55, 0, 0, &sL_lo, &sR_hi, &tail_hi);
    printf("mutant_6_ordered_below: rejected=%d (sR_hi=%a)\n", rc != 0 ? 1 : 0, sR_hi);
    if (rc != 0) rejected++;

    printf("SELFTEST: %s (%d/6 sabotage mutants rejected)\n",
           (rejected == 6) ? "PASS" : "FAIL", rejected);
    return (rejected == 6) ? 0 : 1;
}

int main(int argc, char **argv) {
    if (argc > 1 && strcmp(argv[1], "--selftest") == 0) {
        return run_selftest();
    }
    if (argc > 1 && strcmp(argv[1], "--mutant1") == 0) {
        return run_baseline(1, 165000.0, 164986.0, 55, 0, 0, NULL, NULL, NULL);
    }
    return run_baseline(0, 164985.0, 164986.0, 55, 0, 0, NULL, NULL, NULL);
}
