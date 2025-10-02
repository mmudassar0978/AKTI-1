# Map and Filter functions, higher order functions, both internally use C language. Faster then loops.
# Lambda functions
'''
a = [1, 2, 3]
b = [4, 5, 6]

result = list(map(lambda a,b: a+b,a,b))
print(result)
result1 = list(filter(lambda a: a > 5, result))
print(result1)

'''
# Concept of comprehension, four types -> list, set, dictionary comprehensions and generator expression

#l1 = ["alpha", "bravo", "charli"]


'''
              OOP's -> Object Oriented Programming
              1. Inheritance, Encapsulation, Polymorphism

'''

class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b
      
    def add(self):
        return self.a + self.b
    def mul(self):
        return self.a*self.b
    def divide(self):
        return self.a / self.b
    def sub(self):
        return self.a - self.b


cal = Calculator(8,4)
print("Addition : ",cal.add())
print("Subtraction : ",cal.sub())
print("Multiplication : ",cal.mul())
print("Division : ",cal.divide())



