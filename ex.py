class A:
    def __init__(self,num1,num2):
        self.num1 = int (num1)
        self.num2 = int (num2)
        
    def calculate(self):
        try:
            r = self.num1/self.num2
        except ZeroDivisionError as z:
            print("Divide by Zero")
        except ValueError as e:
            print("Some issue with values")

a = A(0,5)
a.calculate()