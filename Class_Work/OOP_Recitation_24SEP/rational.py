class Rational():

    def __init__(self, numerator, denominator):
        
        if denominator == 0:
            raise ZeroDivisionError("Denominator cannot be zero.")
        self.__numerator = numerator
        self.__denominator = denominator
        self.reduce()

    def __repr__(self):
        return f'Rational({self.__numerator},{self.__denominator})'

    def __str__(self):
        return f'{self.__numerator}/{self.__denominator}'
    
    def get_numerator(self):
        return self.__numerator
    
    def get_denominator(self):
        return self.__denominator
    
    def set_numerator(self, numerator):
        self.__numerator = numerator
        self.reduce()

    def set_denominator(self, denominator):
        if denominator == 0:
            raise ZeroDivisionError("Denominator cannot be zero.")
        self.__denominator = denominator
        self.reduce()

    def gcd(self, num1, num2):
        while num1 != num2:
            if num1 > num2:
                num1 = num1 - num2
            else:
                num2 = num2 - num1
        return num1

    def reduce(self):
        common_divisor = self.gcd(abs(self.__numerator), abs(self.__denominator))
        self.__numerator //= common_divisor
        self.__denominator //= common_divisor
        if self.__denominator < 0:
            self.__numerator *= -1
            self.__denominator *= -1

    def __add__(self, other):
        new_numerator = self.__numerator * other.get_numerator()
        new_denominator = self.__denominator * other.get_denominator()
        new_rational = Rational(new_numerator, new_denominator)
        return new_rational

    def reciprocal(self):
        return Rational(self.__denominator,    self.__numerator)