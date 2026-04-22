def display_menu():
    print("1. Find...")
    print("2. Replace all...")
    print("3. Replace one by one...")
    print("0. Exit...")

def get_number(lower_limit,upper_limit):
    number=input()
    while not (number.isdigit()and int(number)>=lower_limit and int(number)<=upper_limit):
        number=input("incorrect data entry, enter again")
    return int(number)

def find(text,search_text):
    occurence_count=0
    search_text_lenght=len(search_text)
    print("no location")
    print("-- --------")
    location_index=text.find(search_text)
    while location_index!=-1:
        occurence_count+=1
        print(f"7{occurence_count:2}{location_index+1:4}")
        location_index= text.find(search_text,\
                                  location_index+search_text_lenght)

def replace_all(text,search_text,new_text):
    return text.replace(search_text,new_text)

def get_yes_no():
    answer=input()
    while answer not in "YyNn":
        answer =input("incorrect data entry, try again")
    return answer
     

def replace_one(text,search_text,new_text):
    search_text_lenght=len(search_text)       
    search_index=0
    resulting_text=""
    location_index=text.find(search_text,search_index)
    while location_index!=-1:
        print(f"Do you want to replace in {location_index +1} (YyNn):",end="")
        replace =get_yes_no()
        resulting_text=resulting_text+ text[search_index:location_index]
        if replace.upper()=="Y":
            resulting_text=resulting_text +new_text
        else:
            resulting_text=resulting_text+search_text
        search_index=location_index+search_text_lenght
        location_index=text.find(search_text,search_index)
    resulting_text=resulting_text+text[search_index:]
    return resulting_text

def main():
    text=input("enter a piece of text")
    out="N"
    while  out.upper != "N":
        display_menu()
        menu_choice=get_number(0,3)
        if menu_choice==1:
            search_text=input("enter the text you want to search")
            find(text,search_text)
        elif menu_choice==2:
            search_text=input("enter the text you want to search")
            new_text=input("enter the text you want to replace")
            text= replace_all(text,search_text,new_text)
            print(text)
        elif menu_choice==3:
            search_text=input("enter the text you want to search")
            new_text=input("enter the text you want to replace")
            text= replace_one(text,search_text,new_text)
            print(text)
        else:
            print("Are you sure you want to exit (yYnN):",end="")
            out= get_yes_no()
main()


