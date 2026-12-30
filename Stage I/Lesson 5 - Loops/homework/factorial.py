# factorial.py

# დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება რიცხვს და გამოითვლის 
# ამ რიცხვის ფაქტორიალს, შეგახსენებთ რომ ფაქტორიალი არის ამ რიცხვის 
# ნამრავლი ყველა მთელ რიცხვზე 1-მდე, ანუ 5-ის ფაქტორიალი არის 5 X 4 X 3 X 2 X 1 
# (დაწერეთ for ლუპის გამოყენებით)

print("Factorial Calculator n!".center(50, "!"))

user_input = input("Enter a non-negative number n: ")

while not (user_input.isascii() and user_input.isdigit()):
    user_input = input("Invalid input. Please enter a non-negative integer: ")

num = int(user_input)

factorial = 1

for i in range(2, num + 1):
    factorial *= i

print(f"The factorial of {num} is {factorial}.")
