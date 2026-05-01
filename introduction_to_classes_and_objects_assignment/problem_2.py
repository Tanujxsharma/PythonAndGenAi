class Temperature:
    def to_celsius(self, f):
        return (f - 32) * 5 / 9

    def to_fahrenheit(self, c):
        return (c * 9 / 5) + 32

