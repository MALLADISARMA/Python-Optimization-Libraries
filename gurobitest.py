from gurobipy import Model, GRB

# Create a new model
model = Model("example_milp")

# Create variables x and y as integer and non-negative
x = model.addVar(vtype=GRB.INTEGER, name="x", lb=0)
y = model.addVar(vtype=GRB.INTEGER, name="y", lb=0)

# Set the objective: maximize 3x + 4y
model.setObjective(3*x + 4*y, GRB.MAXIMIZE)

# Add constraints
model.addConstr(x + 2*y <= 14, "c0")
model.addConstr(3*x - y >= 0, "c1")
model.addConstr(x - y <= 2, "c2")

# Optimize model
model.optimize()

# Print the solution
if model.status == GRB.OPTIMAL:
    print(f"Optimal objective value: {model.objVal}")
    print(f"Optimal values: x = {x.x}, y = {y.x}")
else:
    print("No optimal solution found")
