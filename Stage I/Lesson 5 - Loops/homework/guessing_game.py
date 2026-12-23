# დაწერეთ თამაში guessing game 

# თამაშის ლოგიკა მდგომარეობს შემდეგში:
# პროგრამა შემთხვევითობის პრინციპით ირჩევს რიცხვს 1-დან 100-მდე.
# მომხმარებელს აქვს 5 სიცოცხლე.

# შემდგომ მომხმარებელს ვეკითხებით რიცხვს და თუ დაემთხვევა შემთხვევითობის პრინციპით 
# არჩეულ რიცხვს, დავუწეროთ რომ მოიგო და დამთავრდეს თამაში,
# თუ არ დაემთხვევა, დავუწეროთ შემთხვევითი რიცხვი მეტია ან ნაკლებია მომხმარებლის მიერ 
# შემოყვანილ რიცხვზე და სიცოცხლეც გამოაკლდეს თითოეულ ცდაზე
# სიცოცხლეების ამოწურვის შემდეგ დავუწეროთ რომ წააგო და თამაში დამთავრდეს.

import random

START_NUM = 1
END_NUM = 100
LIVE_CNT = 5
GUESS_NUM = random.randint(START_NUM, END_NUM)

print("guessing game".upper().center(33, "-"))

for live in range(LIVE_CNT, 0, -1):
    print(f"\nLive left: {live}")
    
    user_answer = input(f"Enter number from {START_NUM} to {END_NUM}: ")
    while not user_answer.isdigit() or int(user_answer) < START_NUM or int(user_answer) > END_NUM:
        user_answer = input(f"Please enter number from {START_NUM} to {END_NUM}: ")
    
    print(f"Yor answer: {user_answer}")
    
    user_answer = int(user_answer)
    
    if user_answer == GUESS_NUM:
        print("You won".center(33, "!"))
        break
    elif user_answer < GUESS_NUM:
        print("Too low.")
    elif user_answer > GUESS_NUM:
        print("Too hight.")
else:
    print("\nYou lost, game over.")
