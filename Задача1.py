# Рекурсивна функція для знаходження n-го члена геометричної прогресії
def geometric_term(a1, q, n):
    if n == 1:
        return a1
    else:
        return geometric_term(a1, q, n - 1) * q


# Рекурсивна функція для знаходження суми перших n членів
def geometric_sum(a1, q, n):
    if n == 1:
        return a1
    else:
        return geometric_sum(a1, q, n - 1) + geometric_term(a1, q, n)


# Основна програма
a1 = float(input("Введіть перший член прогресії a1: "))
q = float(input("Введіть знаменник прогресії q: "))
n = int(input("Введіть номер члена n: "))

an = geometric_term(a1, q, n)
sn = geometric_sum(a1, q, n)

print(f"{n}-й член геометричної прогресії: {an}")
print(f"Сума перших {n} членів прогресії: {sn}")