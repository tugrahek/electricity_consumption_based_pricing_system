gender = input("enter your gender (m/M/f/F)")
height = float(input("enter your height"))
weight = float(input("enter your weight"))
if gender == "m "or gender == "M":
     if height >= 175 and weight <= 75:
         print ("you won the exam")
else:
    if height >= 165 and weight <= 65:
        print("you won the exam")    
    else:
        print("you failed")