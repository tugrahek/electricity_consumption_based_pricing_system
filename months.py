month_no= int(input("enter month as a number"))
if month_no < 1 or month_no > 12 :
    print("incorrect entry")
else:
    if month_no == 2:
       print("28 days")
    elif (month_no == 4)or (month_no==6)or (month_no== 9)or (month_no==11):
        print("30 days")
    else:
        print("31 days")
        # ayların mevsimini de belirtcek şekiklde düzenle

if month_no == 12 or month_no <= 2:
    print("Kış")
elif month_no <= 5:
    print("Bahar")
elif month_no <= 8:
    print("Yaz")
else:
    print("Sonbahar")