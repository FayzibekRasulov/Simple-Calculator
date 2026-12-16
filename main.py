class Calculator:
    def __init__(self, a,b):
        self.a=a
        self.b=b

    def add_numbers(self):
            return self.a + self.b

    def subtruct_numbers(self):
            return self.a - self.b
    def multiply_numbers(self):
        return self.a * self.b
    def divede_nubers(self):
        return self.a/self.b
print("-------Welcome to calculator-------")

num1=float(input("first number => "))
num2=float(input("second number => "))

calculator1= Calculator(num1, num2)
print(calculator1.add_numbers())
print(calculator1.subtruct_numbers())
print(calculator1.multiply_numbers())
print(calculator1.divede_nubers())

