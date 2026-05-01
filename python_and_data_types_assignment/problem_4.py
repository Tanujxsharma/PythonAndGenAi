def calculate_final_price(name, price, discount_rate):
    final_price = price - (price * discount_rate / 100)
    print(f"{name} final price: {round(final_price, 2)}")
    return final_price

