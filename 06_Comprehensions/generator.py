daily_sales = [5,20,12,15,7,8,23,34,9,19]

total_cups = sum(sale for sale in daily_sales if sale > 5)
print(total_cups)