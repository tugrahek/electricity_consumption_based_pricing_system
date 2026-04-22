short_side1 = int(input("enter one of the shortesht side: "))
short_side2 = int(input("enter one of the shortesht side: "))

longest_side = int(input("enter the lenght of the longest side: "))
while longest_side < short_side1 or  longest_side< short_side2:
    print("Girdiğiniz uzun kenar diğerlerinden uzun değil. Tekrar giriniz")
    longest_side = int(input("enter the lenght of the longest side: "))

# uzun sayıyı kendi bulcak şekilde yukarıyı düzenle
if longest_side >= short_side1 + short_side2 :
   print("not a triangle")
else:
    square_of_longest_side = longest_side ** 2
    sum_of_squares_of_short_sides = (short_side1**2 + short_side2**2)
if square_of_longest_side == sum_of_squares_of_short_sides :
   print ("right triangle")
elif square_of_longest_side > sum_of_squares_of_short_sides :
    print("obtuse triangle")
else:
    print("acute triangle")