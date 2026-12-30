# დააგენერირეთ 20 ელემენტიანი რიცხვების სია, რომელიც შევსებული იქნება -50 დან 50-მდე 
# შემთხვევითი რიცხვებით და შექმენით მეორე სია, რომელიც პირველი სიიდან იქნება შევსებული 
# მხოლოდ ლუწი რიცხვებით და დაბეჭდეთ ორივე სია.

import random

numbers = [random.randint(-50, 50) for _ in range(20)]

even_numbers = [i for i in numbers if i % 2 == 0]

print("Original list:", numbers)

print("New list:", even_numbers)
