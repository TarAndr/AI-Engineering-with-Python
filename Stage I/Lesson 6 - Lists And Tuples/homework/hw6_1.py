# შექმენით მთელი რიცხვების მინიმუმ 5 ელემენტიანი სია, გამოთვალეთ ყველა რიცხვის ჯამი 
# და საშუალო, არ გამოიყენოთ ჩაშენებული ფუნქციები!

import random

int_lst = [random.randint(1, 999) for _ in range(99)]

total = 0
count = 0

for num in int_lst:
    total += num
    count += 1

average = total / count

print(f"List items sum is: {total}")
print(f"Average is: {average:.2f}")
