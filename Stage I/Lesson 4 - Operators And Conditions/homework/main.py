# 1. დაწერეთ პროგრამა რომელიც მომხმარებელს ჰკითხავს წონას(კგ) და სიმაღლეს(მ), 
# შეყვანილი მონაცემების საფუძველზე გამოითვლის BMI-ს(Body Mass Index). 
# ფორმულა: წონა გაყოფილი სიმაღლის კვადრატზე
# თუ BMI ნაკლებია 19-ზე, გამოიტანეთ ინფო რომ ის არის underweight
# თუ BMI არის 19 და 25 შორის, გამოიტანეთ ინფო რომ ის არის normalweight
# თუ BMI მეტია 25-ზე, გამოიტანეთ ინფო რომ ის არის overweight
# BMI Calculation
print()
print("Calculate BMI".center(44, "|"))
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

underweight_threshold = 19
overweight_threshold = 25

bmi = weight / (height ** 2)

if bmi < underweight_threshold:
    category = "underweight"
elif underweight_threshold <= bmi <= overweight_threshold:
    category = "normalweight"
else:
    category = "overweight"

print(f"Your BMI is {bmi:.2f}, which is considered {category}.")


# 2. დაწერეთ კალკულატორის პროგრამა, რომელიც მომხმარებელს შეეკითხება ორ რიცხვს 
# და არითმეტიკულ ოპერატორს,
# შესაბამისი ოპერატორის საფუძველზე გამოითვლის ამ ორი რიცხვის შედეგს.
# Calculator
print()
print("Calculator".center(44, "="))

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
operator = input("Enter an operator (+, -, *, /): ")

if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
elif operator == "*":
    result = a * b
elif operator == "/":
    if b != 0:
        result = a / b
    else:
        result = "Error - Division by zero"
else:
    result = "Error - Invalid operator"

print(f"The result of {a} {operator} {b} is: {result}")


# 3. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება 3 რიცხვს, 
# ჯერ შეამოწმეთ ეს რიცხვები არ უდრიდეს ერთმანეთს,
# თუ რომელიმე ორი ერთმანეთს უდრის, დაპრინტეთ რომ შეიყვანოს განსხვავებული 
# რიცხვები. თუ რიცხვები განსხვავებულია, 
# იპოვეთ ყველაზე დიდი რიცხვი. არ გამოიყენოთ max ფუნქცია!
# Largest Number
print()
print("Find Largest Number".center(44, ">"))

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
c = float(input("Enter the third number: "))

if a == b or a == c or b == c:
    print("Please enter distinct numbers.")
else:
    if a > b and a > c:
        largest = a
    elif b > a and b > c:
        largest = b
    elif c > a and c > b:
        largest = c
    
    print(f"The largest number is: {largest}")
