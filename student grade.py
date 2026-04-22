grade=int(input("Enter your grade:" ))
repeating=input("Are you repeating this course(y/n): ")
repeater=0
repeater_grade=0
total_grade=0
repeater_total_grade=0
less_grade=0
outsanding=0
student=input("are there any new students(y/n):")
while student=='y':
    if repeating =='y':
        repeater+=1
        repeater_grade=int(input("enter your last years grade: "))
        if repeater_grade>grade:
            repeater_total_grade+=1
            repeater_total_grade=repeater_total_grade+grade
    student=input("are there any new students(y/n):")
print(repeater_total_grade)