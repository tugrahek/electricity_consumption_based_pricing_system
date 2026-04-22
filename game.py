import random
MIN_NUM=1
MAX_NUM=100
number=random.randint(MIN_NUM,MAX_NUM)

guess=int(input("Select a number between 1-100: "))
guess_count=1

while(number!=guess):   
    if guess<number:
        print("UP")
    else:
        print("DOWN")
    guess=int(input("Select a number between 1-100: "))
    guess_count+=1

print("CONGRATULATIONS")
print(f"you found the number randomly chosen by the computer in {guess_count}")
