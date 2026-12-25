def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b



num1 = float(input("Enter 1st Number: "))
operator = input("Enter Operator(+,-,*,/): ")
num2 = float(input("Enter 2nd Number: "))

if operator == '+':
    print('Num1+Num2= ',add(num1,num2))
elif operator == '-':
    print('Num1-Num2= ',subtract(num1,num2))
elif operator == '*':
    print('Num1*Num2= ',multiply(num1,num2))
elif operator == '/':
    if num2 == 0:
        print('Not divisible with 0')
    else:
        print('Num1/Num2= ',divide(num1,num2))
else:
    print('Please enter Valid Operator')