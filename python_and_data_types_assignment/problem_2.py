def convert_temperature(temp_str):
    celsius = float(temp_str)
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"Celsius: {celsius}, Fahrenheit: {fahrenheit}")
    return celsius, fahrenheit

