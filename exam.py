midterm1= int(input("enter your first midterm exam grade: "))
midterm2= int(input("enter your second midterm grade: "))
final= int(input("enter your final exam grade: "))
if midterm1 + midterm2 / 2 >= 75 :
    print("you passed")
elif midterm1 + midterm2 / 2 * 0.4 + final * 0.6 >= 50 :
    print("you passed")
else:
    print("you failed")