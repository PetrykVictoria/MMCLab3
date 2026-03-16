import numpy as np
import math
import sys

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

def calculate_mmo():

    lambda_0 = 10.0  
    mu = [10.0, 15.0, 12.0] 
    
    r_original = [1, 3, 2]

    P = np.array([
        [0.2, 0.8, 0.0],
        [0.0, 0.1, 0.9],
        [0.0, 0.3, 0.25]
    ])

    p0 = np.array([1.0, 0.0, 0.0])

    # Знаходження коефіцієнтів передачі e_i
    I = np.eye(3)
    A = I - P.T
    e = np.linalg.solve(A, p0)

    print("="*60)
    print(" ЕТАП 1: ДОСЛІДЖЕННЯ ОРИГІНАЛЬНОЇ СИСТЕМИ")
    print("="*60)
    print("\n[1] Коефіцієнти передачі:")
    for i in range(3):
        print(f"  e_{i+1} = {e[i]:.4f}")

    lambdas = e * lambda_0
    print("\n[2] Інтенсивності вхідних потоків (шт/год):")
    for i in range(3):
        print(f"  lambda_{i+1} = {lambdas[i]:.4f}")

    print("\n[3] Перевірка умови сталого режиму для оригінальної схеми:")
    stable = True
    for i in range(3):
        capacity = mu[i] * r_original[i]
        is_stable = lambdas[i] < capacity
        status = "Виконується" if is_stable else "НЕ ВИКОНУЄТЬСЯ (Перевантаження!)"
        print(f"  CMO_{i+1}: lambda = {lambdas[i]:.4f}, пропускна здатність = {capacity:.1f} -> {status}")
        if not is_stable:
            stable = False
        
    # Модернізуємо систему
    r_modified = [2, 3, 2]
    
    print("="*60)
    print(" ЕТАП 2: РОЗРАХУНОК МОДЕРНІЗОВАНОЇ СИСТЕМИ")
    print("="*60)
    
    print("\n[4] Перевірка умови сталого режиму для модернізованої схеми:")
    for i in range(3):
        capacity = mu[i] * r_modified[i]
        status = "Виконується" if lambdas[i] < capacity else "НЕ виконується"
        print(f"  CMO_{i+1}: {lambdas[i]:.4f} < {capacity:.1f} -> {status}")

    print("\n[5] Показники ефективності модернізованої ММО:")
    Total_T = 0.0

    for i in range(3):
        r_i = r_modified[i]
        alpha = lambdas[i] / mu[i]
        rho = alpha / r_i

        # Розрахунок нормуючого множника C_i
        sum_k = sum((alpha**k) / math.factorial(k) for k in range(r_i))
        term_r = (alpha**r_i) / (math.factorial(r_i) * (1.0 - rho))
        C_i = 1.0 / (sum_k + term_r)

        # Розрахунок середньої кількості вимог у черзі (L_i)
        p_r = C_i * (alpha**r_i) / math.factorial(r_i)
        L_i = p_r * rho / ((1.0 - rho)**2)

        # Середня кількість зайнятих каналів (R_i)
        R_i = alpha

        # Середня кількість вимог у СМО (M_i)
        M_i = L_i + R_i

        # Середній час очікування в черзі (Q_i)
        Q_i = L_i / lambdas[i]

        # Середній час перебування в СМО (T_i)
        T_i = M_i / lambdas[i]

        Total_T += e[i] * T_i

        print(f"\n  --- CMO_{i+1} ---")
        print(f"  Кількість каналів (r)            = {r_i}")
        print(f"  Нормуючий множник (C_0)          = {C_i:.5f}")
        print(f"  Вимог у черзі (L_{i+1})          = {L_i:.4f} шт")
        print(f"  Зайнятих каналів (R_{i+1})       = {R_i:.4f} од")
        print(f"  Вимог у СМО (M_{i+1})            = {M_i:.4f} шт")
        print(f"  Час очікування в черзі (Q_{i+1}) = {Q_i:.4f} год")
        print(f"  Час перебування в СМО (T_{i+1})  = {T_i:.4f} год")

    print("\n" + "="*60)
    print(f" СЕРЕДНІЙ ЧАС ПЕРЕБУВАННЯ ВИМОГИ В ММО (T) = {Total_T:.4f} год")
    print("="*60)

if __name__ == "__main__":
    calculate_mmo()