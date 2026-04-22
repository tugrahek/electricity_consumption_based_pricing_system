import circle
import power

circumference = circle.circumference()
print(f"circle.circumference ()= {circumference}")

circumference = circle.circumference(5)
print(f"circle.circumference (5)= {circumference}")

circumference = circle.circumference(5,3)
print(f"circle.circumference (5,3)= {circumference}")

circumference = circle.circumference(pi_number= 3)
print(f"circle.circumference (pi_number= 3)= {circumference}")

radius = float(input("enter radius: "))
circumference = circle.circumference(radius)
print(f"circle.circumference (radius)= {circumference}")

#ircumference = circle.circumference(radius, math.pi)
#rint(f"circle.circumference (radius , {math_pi})= {circumference}")


print (f" 16. power of 2 {power.power(2,16)}")
print(f"0. power of 111{power.power(111,0)} ")
print(f"10. power of 2 {power.power(exponent=10,base=2)} ")
base = int(input("enter base"))
exponent = int(input("enter exponent"))
print(f"{exponent}. power of {base} {power.power(base,exponent)}")













power.power(2,4)
circle.circumference(2, 3.14)
