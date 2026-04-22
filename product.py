product_name = input()
previous_price =int(input())
current_price =int(input())
amount_of_change =int(current_price - previous_price)
percentage_of_change =amount_of_change*100 /previous_price
print(product_name)
print(amount_of_change, percentage_of_change)