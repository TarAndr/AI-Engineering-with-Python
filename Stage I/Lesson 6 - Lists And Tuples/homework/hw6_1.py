# შექმენით მთელი რიცხვების მინიმუმ 5 ელემენტიანი სია, გამოთვალეთ ყველა რიცხვის ჯამი 
# და საშუალო, არ გამოიყენოთ ჩაშენებული ფუნქციები!

import random

int_lst = [random.randint(1, 999) for _ in range(99)]

sum = 0
for i in int_lst:
    sum += i

print("List items summ is:", sum)
print("Average is:", sum // len(int_lst))
