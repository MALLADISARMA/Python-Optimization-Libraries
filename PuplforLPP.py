import pulp as p

# Define the LP Minimization problem
Lp_prob = p.LpProblem('Example_Problem', p.LpMinimize)

# Define the problem variables with lower bounds
x = p.LpVariable("x", lowBound=0)  # x >= 0
y = p.LpVariable("y", lowBound=0)  # y >= 0

# Define the objective function
Lp_prob += 3 * x + 5 * y

# Add constraints
Lp_prob += 2 * x + 3 * y >= 12
Lp_prob += -x + y <= 3
Lp_prob += x >= 4
Lp_prob += y <= 3

# Display the problem
print(Lp_prob)

# Solve the problem
status = Lp_prob.solve()
print(p.LpStatus[status])  # Displays the solution status

# Print the results
print("x =", p.value(x))
print("y =", p.value(y))
print("Minimum cost =", p.value(Lp_prob.objective))

#PuLP is a Python library used for modeling linear programming (LP) and integer linear programming (ILP) problems. It provides a simple, expressive way to define optimization problems and solve them with various solver

