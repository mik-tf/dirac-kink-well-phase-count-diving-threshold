import Mathlib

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

private lemma coeff_zero (v : ℚ) : coeff v 0 = (0, 1, 1 / 2) := rfl

private lemma coeff_succ (v : ℚ) (n : ℕ) : coeff v (n + 1) = step v (coeff v n) n := rfl

theorem majorant_step (v : ℚ) (hv : 3 / 2 ≤ v ∧ v ≤ 2) (n : ℕ) (hn : 6 ≤ n)
    (f g z : ℚ) (hf : |f| ≤ 2 * (2 / 3 : ℚ) ^ n)
    (hg : |g| ≤ 2 * (2 / 3 : ℚ) ^ n) (hz : |z| ≤ 4 * (2 / 3 : ℚ) ^ n) :
    |(step v (f, g, z) n).1| ≤ 2 * (2 / 3 : ℚ) ^ (n + 1) ∧
    |(step v (f, g, z) n).2.1| ≤ 2 * (2 / 3 : ℚ) ^ (n + 1) ∧
    |(step v (f, g, z) n).2.2| ≤ 4 * (2 / 3 : ℚ) ^ (n + 1) := by
  have hv0 : 0 ≤ v := by linarith
  have hv_abs : |v| ≤ 2 := abs_le.mpr ⟨by linarith, hv.2⟩
  have hn_pos : (0 : ℚ) < (n + 1 : ℚ) := by positivity
  have hn_ge : (7 : ℚ) ≤ (n + 1 : ℚ) := by
    have : (6 : ℚ) ≤ (n : ℚ) := Nat.cast_le.mpr hn
    linarith
  have hr_nonneg : 0 ≤ (2 / 3 : ℚ) ^ n := by positivity
  set f' := (z - v * g) / (n + 1 : ℚ)
  set g' := (v * f - f') / (n + 1 : ℚ)
  set z' := (z + g') / 2
  have hf'_bound : |f'| ≤ 2 * (2 / 3 : ℚ) ^ (n + 1) := by
    rw [show f' = (z - v * g) / (n + 1 : ℚ) from rfl, abs_div, abs_of_pos hn_pos,
      div_le_iff₀ hn_pos]
    have hnum : |z - v * g| ≤ 8 * (2 / 3 : ℚ) ^ n := by
      calc |z - v * g| ≤ |z| + |v * g| := abs_sub z (v * g)
        _ = |z| + |v| * |g| := by rw [abs_mul]
        _ ≤ 4 * (2 / 3 : ℚ) ^ n + 2 * (2 * (2 / 3 : ℚ) ^ n) := by gcongr
        _ = 8 * (2 / 3 : ℚ) ^ n := by ring
    have hmul : 8 * (2 / 3 : ℚ) ^ n ≤ 2 * (2 / 3 : ℚ) ^ (n + 1) * (n + 1 : ℚ) := by
      rw [pow_succ]
      nlinarith
    exact le_trans hnum hmul
  have hg'_bound : |g'| ≤ 2 * (2 / 3 : ℚ) ^ (n + 1) := by
    rw [show g' = (v * f - f') / (n + 1 : ℚ) from rfl, abs_div, abs_of_pos hn_pos,
      div_le_iff₀ hn_pos]
    have hnum : |v * f - f'| ≤ (16 / 3 : ℚ) * (2 / 3 : ℚ) ^ n := by
      calc |v * f - f'| ≤ |v * f| + |f'| := abs_sub (v * f) f'
        _ = |v| * |f| + |f'| := by rw [abs_mul]
        _ ≤ 2 * (2 * (2 / 3 : ℚ) ^ n) + 2 * (2 / 3 : ℚ) ^ (n + 1) := by gcongr
        _ = (16 / 3 : ℚ) * (2 / 3 : ℚ) ^ n := by rw [pow_succ]; ring
    have hmul : (16 / 3 : ℚ) * (2 / 3 : ℚ) ^ n ≤ 2 * (2 / 3 : ℚ) ^ (n + 1) * (n + 1 : ℚ) := by
      rw [pow_succ]
      nlinarith
    exact le_trans hnum hmul
  have hz'_bound : |z'| ≤ 4 * (2 / 3 : ℚ) ^ (n + 1) := by
    rw [show z' = (z + g') / 2 from rfl, abs_div,
      show |(2 : ℚ)| = 2 by norm_num, div_le_iff₀ (by norm_num : (0 : ℚ) < 2)]
    calc |z + g'| ≤ |z| + |g'| := abs_add_le z g'
      _ ≤ 4 * (2 / 3 : ℚ) ^ n + 2 * (2 / 3 : ℚ) ^ (n + 1) := add_le_add hz hg'_bound
      _ = 4 * (2 / 3 : ℚ) ^ (n + 1) * 2 := by rw [pow_succ]; ring
  exact ⟨hf'_bound, hg'_bound, hz'_bound⟩

private lemma majorant_from_six (v : ℚ) (hv : 3 / 2 ≤ v ∧ v ≤ 2)
    (h6 : |(coeff v 6).1| ≤ 2 * (2 / 3 : ℚ) ^ 6 ∧
          |(coeff v 6).2.1| ≤ 2 * (2 / 3 : ℚ) ^ 6 ∧
          |(coeff v 6).2.2| ≤ 4 * (2 / 3 : ℚ) ^ 6) :
    ∀ k : ℕ,
      |(coeff v (k + 6)).1| ≤ 2 * (2 / 3 : ℚ) ^ (k + 6) ∧
      |(coeff v (k + 6)).2.1| ≤ 2 * (2 / 3 : ℚ) ^ (k + 6) ∧
      |(coeff v (k + 6)).2.2| ≤ 4 * (2 / 3 : ℚ) ^ (k + 6) := by
  intro k
  induction k with
  | zero => exact h6
  | succ k ih =>
    rcases ih with ⟨hf, hg, hz⟩
    change |(step v (coeff v (k + 6)) (k + 6)).1| ≤ 2 * (2 / 3 : ℚ) ^ (k + 6 + 1) ∧
      |(step v (coeff v (k + 6)) (k + 6)).2.1| ≤ 2 * (2 / 3 : ℚ) ^ (k + 6 + 1) ∧
      |(step v (coeff v (k + 6)) (k + 6)).2.2| ≤ 4 * (2 / 3 : ℚ) ^ (k + 6 + 1)
    exact majorant_step v hv (k + 6) (by omega) _ _ _ hf hg hz

private lemma majorant_small_L :
    ∀ m : Fin 7,
      |(coeff (164985 / 100000) m.1).1| ≤ 2 * (2 / 3 : ℚ) ^ m.1 ∧
      |(coeff (164985 / 100000) m.1).2.1| ≤ 2 * (2 / 3 : ℚ) ^ m.1 ∧
      |(coeff (164985 / 100000) m.1).2.2| ≤ 4 * (2 / 3 : ℚ) ^ m.1 := by
  intro m
  fin_cases m <;> norm_num [coeff_zero, coeff_succ, step]

private lemma majorant_small_R :
    ∀ m : Fin 7,
      |(coeff (164986 / 100000) m.1).1| ≤ 2 * (2 / 3 : ℚ) ^ m.1 ∧
      |(coeff (164986 / 100000) m.1).2.1| ≤ 2 * (2 / 3 : ℚ) ^ m.1 ∧
      |(coeff (164986 / 100000) m.1).2.2| ≤ 4 * (2 / 3 : ℚ) ^ m.1 := by
  intro m
  fin_cases m <;> norm_num [coeff_zero, coeff_succ, step]

theorem majorant_all (v : ℚ) (hv : v = 164985 / 100000 ∨ v = 164986 / 100000) (n : ℕ) :
    |(coeff v n).1| ≤ 2 * (2 / 3 : ℚ) ^ n ∧
    |(coeff v n).2.1| ≤ 2 * (2 / 3 : ℚ) ^ n ∧
    |(coeff v n).2.2| ≤ 4 * (2 / 3 : ℚ) ^ n := by
  rcases hv with rfl | rfl
  · rcases Nat.lt_or_ge n 6 with hn | hn
    · exact majorant_small_L ⟨n, by omega⟩
    · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hn
      exact majorant_from_six _ (by norm_num) (majorant_small_L ⟨6, by omega⟩) k
  · rcases Nat.lt_or_ge n 6 with hn | hn
    · exact majorant_small_R ⟨n, by omega⟩
    · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hn
      exact majorant_from_six _ (by norm_num) (majorant_small_R ⟨6, by omega⟩) k

theorem tail_geom (v : ℚ) (hv : v = 164985 / 100000 ∨ v = 164986 / 100000) :
    ∑' k : ℕ, |((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ)| ≤
      8 * ((2 / 3 : ℝ) ^ 55) := by
  have h_term : ∀ k : ℕ,
      |((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ)| ≤
        (4 * ((2 / 3 : ℝ) ^ 56)) * ((2 / 3 : ℝ) ^ k) := by
    intro k
    have hq := majorant_all v hv (k + 56)
    have hf : |((coeff v (k + 56)).1 : ℝ)| ≤ 2 * (2 / 3 : ℝ) ^ (k + 56) := by
      simpa [Rat.cast_abs] using (Rat.cast_le (K := ℝ)).mpr hq.1
    have hg : |((coeff v (k + 56)).2.1 : ℝ)| ≤ 2 * (2 / 3 : ℝ) ^ (k + 56) := by
      simpa [Rat.cast_abs] using (Rat.cast_le (K := ℝ)).mpr hq.2.1
    calc |((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ)|
        ≤ |((coeff v (k + 56)).1 : ℝ)| + |((coeff v (k + 56)).2.1 : ℝ)| := abs_add_le _ _
      _ ≤ 2 * (2 / 3 : ℝ) ^ (k + 56) + 2 * (2 / 3 : ℝ) ^ (k + 56) := add_le_add hf hg
      _ = (4 * ((2 / 3 : ℝ) ^ 56)) * ((2 / 3 : ℝ) ^ k) := by
        rw [add_comm k 56, pow_add]
        ring
  have h_geom_sum : Summable (fun k : ℕ => (4 * ((2 / 3 : ℝ) ^ 56)) * ((2 / 3 : ℝ) ^ k)) :=
    (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _
  have h_lhs_sum : Summable (fun k : ℕ => |((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ)|) :=
    Summable.of_nonneg_of_le (fun _ => abs_nonneg _) h_term h_geom_sum
  calc ∑' k : ℕ, |((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ)|
      ≤ ∑' k : ℕ, (4 * ((2 / 3 : ℝ) ^ 56)) * ((2 / 3 : ℝ) ^ k) :=
        h_lhs_sum.tsum_le_tsum h_term h_geom_sum
    _ = (4 * ((2 / 3 : ℝ) ^ 56)) * ∑' k : ℕ, ((2 / 3 : ℝ) ^ k) := tsum_mul_left
    _ = (4 * ((2 / 3 : ℝ) ^ 56)) * (1 - (2 / 3 : ℝ))⁻¹ := by
        rw [tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
    _ = 8 * ((2 / 3 : ℝ) ^ 55) := by
        rw [show (56 : ℕ) = 55 + 1 from rfl, pow_succ]
        norm_num

theorem left_pos_right_neg :
    (1 / 1000000 : ℚ) < partialSum (164985 / 100000) 55 ∧
    partialSum (164986 / 100000) 55 < -(1 / 100000 : ℚ) := by
  constructor <;> norm_num [partialSum, coeff_zero, coeff_succ, step, Finset.sum_range_succ]

private lemma tail_bound_num : (8 : ℝ) * ((2 / 3 : ℝ) ^ 55) < 1 / 1000000 := by
  norm_num

theorem certified_series_signs :
    0 < (partialSum (164985 / 100000) 55 : ℝ) +
      ∑' k : ℕ, (((coeff (164985 / 100000) (k + 56)).1 : ℝ) +
        ((coeff (164985 / 100000) (k + 56)).2.1 : ℝ)) ∧
    (partialSum (164986 / 100000) 55 : ℝ) +
      ∑' k : ℕ, (((coeff (164986 / 100000) (k + 56)).1 : ℝ) +
        ((coeff (164986 / 100000) (k + 56)).2.1 : ℝ)) < 0 := by
  have hLR := left_pos_right_neg
  have hL_real : (1 / 1000000 : ℝ) < (partialSum (164985 / 100000) 55 : ℝ) := by
    simpa using (Rat.cast_lt (K := ℝ)).mpr hLR.1
  have hR_real : (partialSum (164986 / 100000) 55 : ℝ) < -(1 / 100000 : ℝ) := by
    simpa using (Rat.cast_lt (K := ℝ)).mpr hLR.2
  have h_summ : ∀ v : ℚ, (v = 164985 / 100000 ∨ v = 164986 / 100000) →
      Summable (fun k : ℕ => (((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ))) := by
    intro v hv
    have h_abs : Summable (fun k : ℕ => |((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ)|) := by
      have h_geom_sum : Summable (fun k : ℕ => (4 * ((2 / 3 : ℝ) ^ 56)) * ((2 / 3 : ℝ) ^ k)) :=
        (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _
      refine Summable.of_nonneg_of_le (fun _ => abs_nonneg _) (fun k => ?_) h_geom_sum
      have hq := majorant_all v hv (k + 56)
      have hf : |((coeff v (k + 56)).1 : ℝ)| ≤ 2 * (2 / 3 : ℝ) ^ (k + 56) := by
        simpa [Rat.cast_abs] using (Rat.cast_le (K := ℝ)).mpr hq.1
      have hg : |((coeff v (k + 56)).2.1 : ℝ)| ≤ 2 * (2 / 3 : ℝ) ^ (k + 56) := by
        simpa [Rat.cast_abs] using (Rat.cast_le (K := ℝ)).mpr hq.2.1
      calc |((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ)|
          ≤ |((coeff v (k + 56)).1 : ℝ)| + |((coeff v (k + 56)).2.1 : ℝ)| := abs_add_le _ _
        _ ≤ 2 * (2 / 3 : ℝ) ^ (k + 56) + 2 * (2 / 3 : ℝ) ^ (k + 56) := add_le_add hf hg
        _ = (4 * ((2 / 3 : ℝ) ^ 56)) * ((2 / 3 : ℝ) ^ k) := by rw [add_comm k 56, pow_add]; ring
    exact h_abs.of_abs
  have h_abs_tsum_le : ∀ v : ℚ, (hv : v = 164985 / 100000 ∨ v = 164986 / 100000) →
      |∑' k : ℕ, (((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ))| ≤ 8 * ((2 / 3 : ℝ) ^ 55) := by
    intro v hv
    calc |∑' k : ℕ, (((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ))|
        = ‖∑' k : ℕ, (((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ))‖ := (Real.norm_eq_abs _).symm
      _ ≤ ∑' k : ℕ, ‖(((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ))‖ :=
          norm_tsum_le_tsum_norm (h_summ v hv).norm
      _ = ∑' k : ℕ, |((coeff v (k + 56)).1 : ℝ) + ((coeff v (k + 56)).2.1 : ℝ)| := by
          simp_rw [Real.norm_eq_abs]
      _ ≤ 8 * ((2 / 3 : ℝ) ^ 55) := tail_geom v hv
  have hL_tail := abs_le.mp (le_trans (h_abs_tsum_le (164985 / 100000) (Or.inl rfl)) tail_bound_num.le)
  have hR_tail := abs_le.mp (le_trans (h_abs_tsum_le (164986 / 100000) (Or.inr rfl)) tail_bound_num.le)
  constructor
  · linarith [hL_tail.1]
  · linarith [hR_tail.2]

theorem unique_bracket (T : ℝ → ℝ)
    (hanti : StrictAntiOn T (Set.Icc (164985 / 100000 : ℝ) (164986 / 100000)))
    (hcont : ContinuousOn T (Set.Icc (164985 / 100000 : ℝ) (164986 / 100000)))
    (hL : 0 < T (164985 / 100000)) (hR : T (164986 / 100000) < 0) :
    ∃! v ∈ Set.Ioo (164985 / 100000 : ℝ) (164986 / 100000), T v = 0 := by
  have hab : (164985 / 100000 : ℝ) ≤ 164986 / 100000 := by norm_num
  have h_mem : (0 : ℝ) ∈ Set.Icc (T (164986 / 100000)) (T (164985 / 100000)) :=
    ⟨hR.le, hL.le⟩
  obtain ⟨v, hv_icc, hv_eq⟩ := intermediate_value_Icc' hab hcont h_mem
  have hv_ne_L : v ≠ 164985 / 100000 := by
    intro h
    rw [h] at hv_eq
    linarith
  have hv_ne_R : v ≠ 164986 / 100000 := by
    intro h
    rw [h] at hv_eq
    linarith
  have hv_ioo : v ∈ Set.Ioo (164985 / 100000 : ℝ) (164986 / 100000) :=
    ⟨lt_of_le_of_ne hv_icc.1 hv_ne_L.symm, lt_of_le_of_ne hv_icc.2 hv_ne_R⟩
  refine ⟨v, ⟨hv_ioo, hv_eq⟩, ?_⟩
  rintro w ⟨hw_ioo, hw_eq⟩
  have hw_icc : w ∈ Set.Icc (164985 / 100000 : ℝ) (164986 / 100000) :=
    ⟨hw_ioo.1.le, hw_ioo.2.le⟩
  rcases lt_trichotomy w v with hlt | rfl | hgt
  · exact absurd (hanti hw_icc hv_icc hlt) (by linarith)
  · rfl
  · exact absurd (hanti hv_icc hw_icc hgt) (by linarith)

end DiracKinkWell
