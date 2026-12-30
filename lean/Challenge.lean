import Mathlib

/-!
Compact statement-audit file (`Challenge.lean`) for:
  "Parity-Classified Phase-Lift Bound-State Count and Certified Supercritical
   Diving Threshold for the 1D Dirac Kink-Well System"
-/

namespace DiracKinkWell

def step (v : ℚ) (s : ℚ × ℚ × ℚ) (n : ℕ) : ℚ × ℚ × ℚ :=
  let (f, g, z) := s
  let f' := (z - v * g) / (n + 1 : ℚ)
  let g' := (v * f - f') / (n + 1 : ℚ)
  let z' := (z + g') / 2
  (f', g', z')

def coeff (v : ℚ) (n : ℕ) : ℚ × ℚ × ℚ :=
  Nat.rec (0, 1, 1 / 2) (fun k acc => step v acc k) n

def partialSum (v : ℚ) (N : ℕ) : ℚ :=
  ∑ n ∈ Finset.range (N + 1), ((coeff v n).1 + (coeff v n).2.1)

theorem majorant_step (v : ℚ) (hv : 3 / 2 ≤ v ∧ v ≤ 2) (n : ℕ) (hn : 6 ≤ n)
    (f g z : ℚ) (hf : |f| ≤ 2 * (2 / 3 : ℚ) ^ n)
    (hg : |g| ≤ 2 * (2 / 3 : ℚ) ^ n) (hz : |z| ≤ 4 * (2 / 3 : ℚ) ^ n) :
    |(step v (f, g, z) n).1| ≤ 2 * (2 / 3 : ℚ) ^ (n + 1) ∧
    |(step v (f, g, z) n).2.1| ≤ 2 * (2 / 3 : ℚ) ^ (n + 1) ∧
    |(step v (f, g, z) n).2.2| ≤ 4 * (2 / 3 : ℚ) ^ (n + 1) := by
  sorry

theorem majorant_all (v : ℚ) (hv : v = 164985 / 100000 ∨ v = 164986 / 100000) (n : ℕ) :
    |(coeff v n).1| ≤ 2 * (2 / 3 : ℚ) ^ n ∧
    |(coeff v n).2.1| ≤ 2 * (2 / 3 : ℚ) ^ n ∧
    |(coeff v n).2.2| ≤ 4 * (2 / 3 : ℚ) ^ n := by
  sorry

theorem tail_geom (v : ℚ) (hv : v = 164985 / 100000 ∨ v = 164986 / 100000) :
    ∑' k : ℕ, |((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ)| ≤
      8 * ((2 / 3 : ℝ) ^ 55) := by
  sorry

theorem left_pos_right_neg :
    (1 / 1000000 : ℚ) < partialSum (164985 / 100000) 55 ∧
    partialSum (164986 / 100000) 55 < -(1 / 100000 : ℚ) := by
  sorry

theorem certified_series_signs :
    0 < (partialSum (164985 / 100000) 55 : ℝ) +
      ∑' k : ℕ, (((coeff (164985 / 100000) (k + 56)).1 : ℝ) +
        ((coeff (164985 / 100000) (k + 56)).2.1 : ℝ)) ∧
    (partialSum (164986 / 100000) 55 : ℝ) +
      ∑' k : ℕ, (((coeff (164986 / 100000) (k + 56)).1 : ℝ) +
        ((coeff (164986 / 100000) (k + 56)).2.1 : ℝ)) < 0 := by
  sorry

theorem unique_bracket (T : ℝ → ℝ)
    (hanti : StrictAntiOn T (Set.Icc (164985 / 100000 : ℝ) (164986 / 100000)))
    (hcont : ContinuousOn T (Set.Icc (164985 / 100000 : ℝ) (164986 / 100000)))
    (hL : 0 < T (164985 / 100000)) (hR : T (164986 / 100000) < 0) :
    ∃! v ∈ Set.Ioo (164985 / 100000 : ℝ) (164986 / 100000), T v = 0 := by
  sorry

end DiracKinkWell
