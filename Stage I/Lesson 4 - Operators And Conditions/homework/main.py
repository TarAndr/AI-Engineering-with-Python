# 1. დაწერეთ პროგრამა რომელიც მომხმარებელს ჰკითხავს წონას(კგ) და სიმაღლეს(მ), 
# შეყვანილი მონაცემების საფუძველზე გამოითვლის BMI-ს(Body Mass Index). 
# ფორმულა: წონა გაყოფილი სიმაღლის კვადრატზე
# თუ BMI ნაკლებია 19-ზე, გამოიტანეთ ინფო რომ ის არის underweight
# თუ BMI არის 19 და 25 შორის, გამოიტანეთ ინფო რომ ის არის normalweight
# თუ BMI მეტია 25-ზე, გამოიტანეთ ინფო რომ ის არის overweight
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

underweight_threshold = 19
overweight_threshold = 25

def calculate_bmi_category(bmi):
    if bmi < underweight_threshold:
        return "underweight"
    elif underweight_threshold <= bmi <= overweight_threshold:
        return "normalweight"
    else:
        return "overweight"

# 2. დაწერეთ კალკულატორის პროგრამა, რომელიც მომხმარებელს შეეკითხება ორ რიცხვს 
# და არითმეტიკულ ოპერატორს,
# შესაბამისი ოპერატორის საფუძველზე გამოითვლის ამ ორი რიცხვის შედეგს.
def calculate_two_number(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operator"

# 3. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება 3 რიცხვს, 
# ჯერ შეამოწმეთ ეს რიცხვები არ უდრიდეს ერთმანეთს,
# თუ რომელიმე ორი ერთმანეთს უდრის, დაპრინტეთ რომ შეიყვანოს განსხვავებული 
# რიცხვები. თუ რიცხვები განსხვავებულია, 
# იპოვეთ ყველაზე დიდი რიცხვი. არ გამოიყენოთ max ფუნქცია!
def largest_number(a, b):
    return a if a > b else b

def find_largest_number(a, b, c):
    if a == b or a == c or b == c:
        return "Please enter distinct numbers."
    
    return largest_number(largest_number(a, b), c)

# Main function to run the program
def main():
    print("Choose an option:")
    print("1. Calculate BMI")
    print("2. Calculator")
    print("3. Find Largest Number")
    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        # BMI Calculation
        weight = float(input("Enter your weight in kg: "))
        height = float(input("Enter your height in meters: "))
        bmi = calculate_bmi(weight, height)
        category = calculate_bmi_category(bmi)
        print(f"Your BMI is {bmi:.2f}, which is considered {category}.")

    elif choice == "2":
        # Calculator
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))
        operator = input("Enter an operator (+, -, *, /): ")
        result = calculate_two_number(a, b, operator)
        print(f"The result of {a} {operator} {b} is: {result}")

    elif choice == "3":
        # Largest Number
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        num3 = float(input("Enter the third number: "))
        largest = find_largest_number(num1, num2, num3)
        print(f"The largest number is: {largest}")
        
    else:
        print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()