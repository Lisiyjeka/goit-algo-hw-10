from pulp import LpMaximize, LpProblem, LpVariable, LpStatus, value

# Створення моделі
model = LpProblem(name="Maximize_Production", sense=LpMaximize)

# Змінні рішення
x1 = LpVariable(name="Lemonade", lowBound=0, cat="Integer")
x2 = LpVariable(name="Fruit_Juice", lowBound=0, cat="Integer")

# Цільова функція (максимізація загальної кількості продуктів)
model += x1 + x2, "Total_Production"

# Обмеження ресурсів
# 2 од. води для лимонаду + 1 од. води для соку ≤ 100
model += 2 * x1 + x2 <= 100, "Water_Constraint"

# 1 од. цукру для лимонаду ≤ 50
model += x1 <= 50, "Sugar_Constraint"

# 1 од. лимонного соку для лимонаду ≤ 30
model += x1 <= 30, "Lemon_Juice_Constraint"

# 2 од. фруктового пюре для соку ≤ 40
model += 2 * x2 <= 40, "Fruit_Puree_Constraint"

# Розв'язання 
model.solve()

# Виведення результатів
print("=" * 50)
print("РЕЗУЛЬТАТИ ОПТИМІЗАЦІЇ ВИРОБНИЦТВА")
print("=" * 50)

print(f"\nСтатус розв'язку: {LpStatus[model.status]}")
print(f"Максимальна кількість продуктів: {value(model.objective)}")

print(f"\nОптимальний план виробництва:")
print(f"  Лимонад: {int(x1.value())} од.")
print(f"  Фруктовий сік: {int(x2.value())} од.")



