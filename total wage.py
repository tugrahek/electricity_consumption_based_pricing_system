
HOURLY_WAGE = 53.45
WEEKLY_NORMAL_WORKING_TIME = 40
OVERTIME_WAGE_RATE = 1.5

weekly_working_time = int(input("Enter how many hours you worked in this week?"))

if weekly_working_time <= WEEKLY_NORMAL_WORKING_TIME :
    total_wage = WEEKLY_NORMAL_WORKING_TIME * HOURLY_WAGE
else:
    total_wage = (HOURLY_WAGE * WEEKLY_NORMAL_WORKING_TIME) +(weekly_working_time-WEEKLY_NORMAL_WORKING_TIME)*(HOURLY_WAGE *OVERTIME_WAGE_RATE)
#8
#print(f"Total wage you will receive in this week{total_wage:.2f}")

print("Total wage: " +  str(round(total_wage, 2)))

