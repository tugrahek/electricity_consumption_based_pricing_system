def get_number(lower_limit,upper_limit):
    number=int(input())
    while number < lower_limit or number>upper_limit:
        number=int(input("incorrect data,please try again: "))
    return number

def draw_rectangle(vertical_side,horizontal_side):
    for i in range(vertical_side):
        for i in range(horizontal_side):
            print("*", end="")
        print("")

def calculate_rectangle_info(side1,side2):
    return side1 *side2, 2*(side2+side1), side1==side2

def factorial(number):
    product=1
    for multiplier in range(number,1,-1):
        product=multiplier*product
    return product

def combination(n,k):
    return int(factorial(n)/(factorial(k)*factorial(n-k)))


def show_menu():
    print("1. Draw rectangle...")
    print("2. Calculate information of rectangle  ...")
    print("3.M Calculate factorial ...")
    print("4. Calculate combination(C(n,k))")
    print("0. Exit")

def main():
    exit="n"
    while exit =="n"or exit =="N":
        show_menu()
        print("enter your selection [0:4]: ", end="")
        selection= get_number(0,4)
        if selection ==1:
                print("enter vertical side lenght[1:20]: ",end = "")
                vertical_side =get_number(1,20)
                print("enter horizontal side lenght[1:20]: ",end = "")
                horizontal_side = get_number(1,75)    
                draw_rectangle(vertical_side,horizontal_side)
        elif selection==2:
                print("enter the lenght of the one side of the rectangle[1:1000]: ", end ="")
                side1 = get_number(1,1000)
                print("enter the lenght of the other side of the rectangle[1:1000]: ", end ="")
                side2 =get_number(1,1000)
                area,perimeter,square = calculate_rectangle_info(side1,side2)
                print(f"Area of the rectangle: {area} and perimeter of the rectangle: {perimeter}")
                if square == True:
                    print("This rectangle is square")
        if selection==3:
                print("enter the number for the calculate factorial[0:10]: ",end = "")
                n = get_number(0,10)
                print(f"{n}!={factorial(n)}")
        elif selection==4:
            print("enter the number n of the combination C(n,k):" ,end ="")
            k =get_number(1,n)
            print(f"C({n},{k})= {combination (n,k)}")
        else:
                exit= input("are you sure you want to exit (y/Y/n/N): ")
                while exit not in ['y','Y','n','N']:
                    exit =input("incorrect data , please try again...")
main()


 