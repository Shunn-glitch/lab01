from math import gcd

class Fraction:
    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ValueError("Denominator cannot be zero.")
        g = gcd(numerator, denominator)
        self._numerator = numerator // g
        self._denominator = denominator // g

    def __str__(self):
        return f"{self._numerator}/{self._denominator}"
    
    def add(self, other):
        n = self._numerator *other._denominator + other._numerator * self._denominator
        d = self._denominator * other._denominator
        return Fraction(n, d)

    def multiply(self, other):
        n = self._numerator * other._numerator
        d = self._denominator * other._denominator
        return Fraction(n, d)

    def __eq__(self, other):
        return self._numerator == other._numerator and self._denominator == other._denominator

if __name__ == "__main__":
    f1 = Fraction(2, 3)
    f2 = Fraction(3, 4)

    print(f1)
    print(f2)
    print(f1.add(f2))
    print(f1.multiply(f2))