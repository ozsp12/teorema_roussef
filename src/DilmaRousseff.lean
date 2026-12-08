import Mathlib

namespace DilmaRousseff

inductive Outcome where
  | win
  | draw
  | lose

noncomputable def utility (a c : ℝ) : Outcome → ℝ
  | .win  => a - c
  | .draw => -c
  | .lose => -a - c

theorem literal_contradiction {X : Type} (x : X)
    (G P : X → Prop)
    (h₁ : ∀ y, ¬ (G y ∨ P y))
    (h₂ : ∀ y, P y) : False := by
  exact h₁ x (Or.inr (h₂ x))

theorem all_lose_iff (a c : ℝ) (ha : 0 ≤ a) :
    (∀ r : Outcome, utility a c r < 0) ↔ a < c := by
  constructor
  · intro h
    have hw := h Outcome.win
    change a - c < 0 at hw
    linarith
  · intro hc r
    cases r <;> simp only [utility] <;> linarith

theorem no_winner_iff (a c : ℝ) (ha : 0 ≤ a) :
    (∀ r : Outcome, utility a c r ≤ 0) ↔ a ≤ c := by
  constructor
  · intro h
    have hw := h Outcome.win
    change a - c ≤ 0 at hw
    linarith
  · intro hc r
    cases r <;> simp only [utility] <;> linarith

theorem bounded_loss {I S : Type}
    (b k : I → S → ℝ) (B : I → ℝ)
    (hb : ∀ i s, b i s ≤ B i)
    (hk : ∀ i s, B i < k i s) :
    ∀ i s, b i s - k i s < 0 := by
  intro i s
  exact sub_neg.mpr (lt_of_le_of_lt (hb i s) (hk i s))

theorem negative_sum_counterexample :
    ∃ x y : ℝ, x + y < 0 ∧ 0 < x := by
  refine ⟨1, -2, ?_, ?_⟩ <;> norm_num

theorem best_response_inequalities (a c : ℝ)
    (ha : 0 < a) (hc : a < c) :
    a - c < 0 ∧ -a - c < -c := by
  constructor <;> linarith

theorem risk_dominance_threshold (a c : ℝ) :
    (a < c - a ↔ 2 * a < c) ∧
    (c - a < a ↔ c < 2 * a) := by
  constructor <;> constructor <;> intro h <;> linarith

#print axioms literal_contradiction
#print axioms all_lose_iff
#print axioms no_winner_iff
#print axioms bounded_loss
#print axioms negative_sum_counterexample
#print axioms best_response_inequalities
#print axioms risk_dominance_threshold

end DilmaRousseff
