MONTHLY_SCHOLARSHIP = 250
ADDITIONAL_SCHOLARSHIP = 150
name_surname = input("enter your name and surname")
students_GPA = float(input("kkkoh"))
students_gender = input("jjjh")
students_family_income= int(input("kkkjk"))
if students_gender == "f" and students_family_income <= 2400 :
   total_scholarship = MONTHLY_SCHOLARSHIP + ADDITIONAL_SCHOLARSHIP
else:
   total_scholarship = MONTHLY_SCHOLARSHIP
if students_GPA >= 2 : 
   total_scholarship = MONTHLY_SCHOLARSHIP +(students_GPA*35)

print(f" İsim: {name_surname}, GPA: {students_GPA}, Cinsiyet: {students_gender}, Gelir: {students_family_income}")
print("{}".format(total_scholarship))