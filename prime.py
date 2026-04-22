number=int(input("enter number: "))
while number >1:
    for divider in range(2,int(number**0.5)+1):
        if number % divider==0:
            print("It is not a prime number: ")
            break
    else:
        print("It is a prime number")
    number=int(input("enter number"))
    