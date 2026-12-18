# 1. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება მართკუთხა სამკუთხედის კათეტების სიგრძეს(მთელი დადებითი რიცხვი) და გამოითვლის 
# ამ სამკუთხედის ჰიპოთენუზის სიგრძეს და ფართობს.
print("Right triangle")
a = int(input("Enter the length of the first leg (a): "))
b = int(input("Enter the length of the second leg (b): "))

# Calculate the hypotenuse using the Pythagorean theorem
c = (a**2 + b**2)**0.5

# Calculate the area of the right triangle
area = 0.5 * a * b

print(f"The length of the hypotenuse is: {c}")
print(f"The area of the right triangle is: {area}")

# 2. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება წამების რაოდენობას და გამოიტანეთ საათების, წუთების და წამების
# რაოდენობა (მაგ. 20000 წამი არის  5 საათი, 33 წუთი, 20 წამი)
print("\nConvert seconds to hours, minutes, and seconds")
total_seconds = int(input("Enter the number of seconds: "))

hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

print(f"{total_seconds} seconds is equal to {hours} hours, {minutes} minutes, and {seconds} seconds.")