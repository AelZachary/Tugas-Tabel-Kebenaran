import itertools

def truth_table(variables, expression):
    print(" | ".join(variables) + " | Hasil")
    print("-" * (len(variables) * 4 + 10))
    for values in itertools.product([False, True], repeat=len(variables)):
        env = dict(zip(variables, values))
        hasil = eval(expression, {}, env)
        baris = " | ".join(str(int(env[v])) for v in variables)
        print(baris + " | " + str(int(hasil)))

# Test Case 1: (A ∧ B) ∨ (C ∧ D)
print("\n1. (A ∧ B) ∨ (C ∧ D)")
truth_table(["A","B","C","D"], "(A and B) or (C and D)")

# Test Case 2: (A ∨ B) ∧ (C ∨ D)
print("\n2. (A ∨ B) ∧ (C ∨ D)")
truth_table(["A","B","C","D"], "(A or B) and (C or D)")

# Test Case 3: A → (B ∧ C)
print("\n3. A → (B ∧ C)")
truth_table(["A","B","C"], "(not A) or (B and C)")

# Test Case 4: (A ∧ C) ↔ ¬(B ∨ D)
print("\n4. (A ∧ C) ↔ ¬(B ∨ D)")
truth_table(["A","B","C","D"], "(A and C) == (not (B or D))")

# Test Case 5: ¬A ⊕ (B → C)
print("\n5. ¬A ⊕ (B → C)")
truth_table(["A","B","C"], "(not A) != ((not B) or C)")
