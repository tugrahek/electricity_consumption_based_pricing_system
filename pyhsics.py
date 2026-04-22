"""
In this program, calculations are made regarding the force applied for a certain period of time.
Friction force is neglected.
"""
mass = int(input("What is the mass of the item?"))
displacement = int(input("How long has the item been moved?"))
work = int(input("How much work has been done?"))

force= work/displacement
acceleration= force/mass

print(f"Force is {force} N")
print(f"Acceleration is {acceleration} m/s^2")
