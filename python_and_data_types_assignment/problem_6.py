def average_sales(sales_amounts):
    average = sum(sales_amounts) / len(sales_amounts)
    rounded = round(average, 2)
    print(rounded)
    return rounded

