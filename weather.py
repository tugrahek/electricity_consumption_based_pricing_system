day_count=int(input("enter todays number: "))

rainy_day_count=0
total_rain_amount=0

for day_no in range (1,day_count+1):
    print(day_no)
    daily_rain_amount=float(input("enter daily rain amount: "))
    
    total_rain_amount+= daily_rain_amount

    if daily_rain_amount>0:
        rainy_day_count +=1

print(rainy_day_count,rainy_day_count*100/day_count)
print(total_rain_amount/day_count)