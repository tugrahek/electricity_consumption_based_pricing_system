title = input("enter your title(t,s,l,m):")
working_year = int(input("enter working year:"))
employee_of_the_month = input("is employee of the month (y/n):")
numbers_of_days_off = int(input ("enter days off:"))

if numbers_of_days_off>0 or employee_of_the_month =="n":
   print("you did not win any gift")
else:
    match title:
        
        case "t":
            holiday_location ="Turkey"
        case "s":
            holiday_location="Europe"
        case "l":
            holiday_location ="Far East"
        case "m":
            holiday_location ="America"
    if working_year < 2:
        holiday_days = 3
    elif working_year < 5:
        holiday_days = 4
    elif working_year < 10:
        holiday_days = 5
    else:
        holiday_days = 7

print(f"You receive {holiday_days} holiday gift at {holiday_location}")
        

