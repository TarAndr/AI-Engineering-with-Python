# დააგენერირეთ 20 ელემენტიანი რიცხვების სია, რომელიც შევსებული იქნება -50 დან 50-მდე 
# შემთხვევითი რიცხვებით და შექმენით მეორე სია, რომელიც პირველი სიიდან იქნება შევსებული 
# მხოლოდ ლუწი რიცხვებით და დაბეჭდეთ ორივე სია.

import random

first_lst = [random.randint(-50, 50) for _ in range(20)]

second_list = [i for i in first_lst if i % 2 == 0]

print("Original list:", first_lst)

print("New list:", second_list)
