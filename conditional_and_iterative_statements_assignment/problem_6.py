def print_odd_numbers_with_skip():
    values = []
    for number in range(1, 31):
        if number % 2 == 0 or number % 5 == 0:
            continue
        print(number, end=" ")
        values.append(number)
    print()
    return values

