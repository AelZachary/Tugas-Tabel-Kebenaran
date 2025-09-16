import itertools

def truth_table(variables, expression):
    print("\nTabel Kebenaran untuk:", expression)
    print(" | ".join(variables) + " | Hasil")
    print("-" * (len(variables) * 4 + 10))
    for values in itertools.product([False, True], repeat=len(variables)):
        env = dict(zip(variables, values))
        hasil = eval(expression, {}, env)
        baris = " | ".join(str(int(env[v])) for v in variables)
        print(baris + " | " + str(int(hasil)))

vars_input = input("Masukkan variabel (pisahkan dengan spasi, contoh: A B C D): ").split()
expr_input = input("Masukkan ekspresi logika (gunakan not, and, or, ==, !=): ")
truth_table(vars_input, expr_input)
