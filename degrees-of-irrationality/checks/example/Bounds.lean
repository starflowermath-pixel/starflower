import Mathlib.Data.Nat.Sqrt
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Arithmetic of the offsets in BCFS, arXiv:1707.07252v2, (1.3).
   The inequalities for geometric covering gonality are input from the paper. -/
namespace Bounds

/-- Integer square root and division compute the offset exactly for positive m. -/
def offset (m : ℕ) : ℕ := (m.sqrt - 1) / 2

theorem threshold {m k : ℕ} (hm : 0 < m) :
    k ≤ offset m ↔ (2 * k + 1)^2 ≤ m := by
  rw [← Nat.le_sqrt']
  have := Nat.sqrt_pos.mpr hm
  unfold offset
  omega

theorem width (n : ℕ) :
    offset (16*n + 1) ≤ offset (16*n + 9) ∧
    offset (16*n + 9) ≤ offset (16*n + 1) + 1 := by
  let b := offset (16*n + 1)
  have low := (threshold (k := b) (m := 16*n + 1) (by omega)).mp le_rfl
  have next : ¬b + 1 ≤ offset (16*n + 1) := by omega
  rw [threshold (by omega)] at next
  have step : (2*(b + 2) + 1)^2 = (2*(b + 1) + 1)^2 + 8*(b + 2) := by ring
  constructor
  · apply (threshold (by omega)).mpr
    change (2*b + 1)^2 ≤ _
    omega
  · have tooFar : ¬b + 2 ≤ offset (16*n + 9) := by
      rw [threshold (by omega)]
      omega
    omega

private theorem odd_square (k : ℕ) : ∃ j : ℕ, (2*k + 1)^2 = 8*j + 1 := by
  obtain ⟨q, rfl | rfl⟩ : ∃ q, k = 2*q ∨ k = 2*q + 1 := ⟨k/2, by omega⟩
  · exact ⟨2*q^2 + q, by ring⟩
  · exact ⟨2*q^2 + 3*q + 1, by ring⟩

theorem gap_iff (n : ℕ) :
    offset (16*n + 1) < offset (16*n + 9) ↔
    ∃ k : ℕ, (2*k + 1)^2 = 16*n + 9 := by
  constructor
  · intro h
    let k := offset (16*n + 9)
    have high := (threshold (k := k) (m := 16*n + 9) (by omega)).mp le_rfl
    have low : ¬k ≤ offset (16*n + 1) := by omega
    rw [threshold (by omega)] at low
    obtain ⟨j, hj⟩ := odd_square k
    exact ⟨k, by omega⟩
  · rintro ⟨k, hk⟩
    have low : ¬k ≤ offset (16*n + 1) := by rw [threshold (by omega)]; omega
    have high : k ≤ offset (16*n + 9) := (threshold (by omega)).mpr hk.le
    omega

/-- Restricting to n ≥ 2 excludes t = 0 in both families. -/
theorem families (n : ℕ) :
    offset (16*n + 1) < offset (16*n + 9) ↔
    ∃ t : ℕ, n = 4*t^2 + 3*t ∨ n = 4*t^2 + 5*t + 1 := by
  rw [gap_iff]
  constructor
  · rintro ⟨k, hk⟩
    obtain ⟨t, ht⟩ : ∃ t, k = 4*t ∨ k = 4*t+1 ∨ k = 4*t+2 ∨ k = 4*t+3 :=
      ⟨k/4, by omega⟩
    use t
    rcases ht with rfl | rfl | rfl | rfl <;> ring_nf at hk ⊢ <;> omega
  · rintro ⟨t, rfl | rfl⟩
    · exact ⟨4*t + 1, by ring⟩
    · exact ⟨4*t + 2, by ring⟩

/-- The real expression in (1.3), taking values in the natural numbers for m ≥ 1. -/
noncomputable def F (m : ℕ) : ℕ := ⌊(Real.sqrt m - 1) / 2⌋₊

theorem floor_eq_offset {m : ℕ} (hm : 0 < m) : F m = offset m := by
  have h₁ : (1 : ℝ) ≤ m := by exact_mod_cast (show 1 ≤ m by omega)
  have hs : 1 ≤ Real.sqrt m := by simpa using Real.sqrt_le_sqrt h₁
  have hp : 0 ≤ (Real.sqrt m - 1) / 2 := div_nonneg (sub_nonneg.mpr hs) (by norm_num)
  apply eq_of_forall_le_iff
  intro k
  rw [F, Nat.le_floor_iff hp, threshold hm, le_div_iff₀ (by norm_num : (0:ℝ) < 2),
      le_sub_iff_add_le, mul_comm (k : ℝ), Real.le_sqrt' (by positivity)]
  norm_cast

/-- Exact width of the interval in (1.3) for n ≥ 2, including the positivity of t. -/
theorem exceptional_dimensions {n : ℕ} (hn : 2 ≤ n) :
    F (16*n + 9) = F (16*n + 1) + 1 ↔
    ∃ t : ℕ, 0 < t ∧ (n = 4*t^2 + 3*t ∨ n = 4*t^2 + 5*t + 1) := by
  rw [floor_eq_offset (by omega), floor_eq_offset (by omega)]
  have hw := width n
  constructor
  · intro h
    obtain ⟨t, ht⟩ := (families n).mp (by omega)
    refine ⟨t, ?_, ht⟩
    by_contra! hz
    have : t = 0 := by omega
    subst t
    simp at ht
    omega
  · rintro ⟨t, _, ht⟩
    have := (families n).mpr ⟨t, ht⟩
    omega

end Bounds
