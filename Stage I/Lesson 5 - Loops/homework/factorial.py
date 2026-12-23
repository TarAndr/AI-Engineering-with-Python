# დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება რიცხვს და გამოითვლის 
# ამ რიცხვის ფაქტორიალს, შეგახსენებთ რომ ფაქტორიალი არის ამ რიცხვის 
# ნამრავლი ყველა მთელ რიცხვზე 1-მდე, ანუ 5-ის ფაქტორიალი არის 5 X 4 X 3 X 2 X 1 
# (დაწერეთ for ლუპის გამოყენებით)

print("Factorial Calculator n!".center(50, "-"))

num = input("Enter a non-negative number n: ")

while not num.isdigit():
    num = input("Please enter a non-negative number: ")

num = int(num)

print(f"n = {num}")

factorial = 1
for i in range(2, num + 1):
    factorial *= i

print(f"The factorial of {num}! is {factorial}.")
