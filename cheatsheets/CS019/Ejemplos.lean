-- CS019: código original, Lean 4.
def cuadrado (n : Nat) : Nat :=
  n * n

#check cuadrado
#eval cuadrado 5
#eval cuadrado 12

theorem dos_mas_tres : 2 + 3 = 5 := by
  rfl

theorem suma_cero (n : Nat) :
    n + 0 = n := by
  exact Nat.add_zero n

theorem cero_suma (n : Nat) :
    0 + n = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Nat.add_succ, ih]

theorem reescritura (a b : Nat)
    (h : a = b) : a + 1 = b + 1 := by
  rw [h]

theorem conjuncion (P Q : Prop) :
    P ∧ Q → Q ∧ P := by
  intro h
  exact ⟨h.2, h.1⟩

theorem simplificar (n : Nat) : n + 0 = n := by
  simp

#print axioms dos_mas_tres
#print axioms suma_cero
#print axioms cero_suma
#print axioms reescritura
#print axioms conjuncion
#print axioms simplificar
