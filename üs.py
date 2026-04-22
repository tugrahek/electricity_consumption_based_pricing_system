r1 = int(input("Rakam 1: "))
r2 = int(input("rakam 2: "))

#power = r1 ** r2

power = 1
i = 1
while i <= r2:
    power = power * r1
    i += 1

power2 = r1 ** r2

power3 = 1
for j in range(r2):
    power3 = power3 * r1
    j = j + 1

print(f"Power: {power}, Power2: {power2}, Power3: {power3}")

number = int(input())
power = int(input())
power_of_number = 1

for counter in range(power):
    power_of_number = power_of_number * number
    counter += 1

print(power_of_number)