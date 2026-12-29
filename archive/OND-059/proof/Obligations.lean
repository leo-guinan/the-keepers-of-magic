-- Isolated finite examples. Face indices start at zero.
import Std
def evenFace (i : Fin 6) : Prop := (i.val + 1) % 2 = 0
def oddFace (i : Fin 6) : Prop := (i.val + 1) % 2 = 1
def small (i : Fin 6) : Prop := i.val + 1 < 4
def noCommon {α : Type} (a b : α → Prop) : Prop := ∀ i, ¬ (a i ∧ b i)

theorem additionWithSideCondition (a b : Nat) (ha : a ≤ 1) (hb : b ≤ 1)
    (separate : a = 0 ∨ b = 0) : max a b = a+b := by omega
theorem omittedAssumption : max (1:Nat) 1 ≠ 1+1 := by decide
theorem disjointDie : noCommon evenFace oddFace := by
  unfold noCommon evenFace oddFace
  decide
theorem overlapDie : evenFace 1 ∧ small 1 := by unfold evenFace small; decide
theorem manuscript : ¬ noCommon evenFace small := fun h => h 1 overlapDie
-- A restricted formalization omits the second face
theorem restricted : ∀ i : Fin 6, i.val ≠ 1 → ¬ (evenFace i ∧ small i) := by
  unfold evenFace small
  decide
theorem narrow : ∀ i : Fin 6, evenFace i ∧ small i → i.val = 1 := by
  unfold evenFace small
  decide
theorem coins : ∀ h : Fin 5, (h.val ≥ 2 ↔ 4 - h.val < 3) := by
  decide
theorem coinWitness : (2:Nat) ≥ 2 ∧ 4-2<3 := by decide
#print axioms disjointDie
#print axioms manuscript
#print axioms restricted
#print axioms narrow
#print axioms coins
