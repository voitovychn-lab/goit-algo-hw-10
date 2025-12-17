import pulp

# Створення моделі
model = pulp.LpProblem("Production_Optimization", pulp.LpMaximize)

# Змінні
L = pulp.LpVariable('L', lowBound=0, cat='Integer')
F = pulp.LpVariable('F', lowBound=0, cat='Integer')

# Цільова функція
model += L + F, "Total_Products"

# Обмеження
model += 2 * L + F <= 100, "Water_Constraint"
model += L <= 50, "Sugar_Constraint"
model += L <= 30, "Lemon_Juice_Constraint"
model += 2 * F <= 40, "Fruit_Puree_Constraint"

# Розв’язання
model.solve()

# Результати
print("Статус:", pulp.LpStatus[model.status])
print("Лимонад:", L.varValue)
print("Фруктовий сік:", F.varValue)
print("Загальна кількість:", pulp.value(model.objective))
