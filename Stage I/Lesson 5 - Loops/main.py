# print("Hello World!")
#
# while True:
#     print("My name is Otar")
#
# print("Goodbye!")

# print("Hello World!")
#
# while True:
#     print("My name is Otar")
#     print("This is my first program")
#     print("Learning Python is fun!")
#     print("I love Python!")
#
# print("Goodbye!")

# a = 0
# b = 10
#
# while a < b:
#     a = 10
#     print(a)
#
# print("Goodbye!")



# a = 0
# b = 10
#
# while a < b:
#     print(a)
#     a += 1


# counter = 0
#
# while counter < 5:
#     print("Hello World!")
#     counter += 1

# counter = 5
#
# while counter:
#     print("Hello World!")
#     counter -= 1


# a = 0
# b = 10
#
# while a < b:
#     print(a)
#     a += 1
# else:
#     print("This is the else block")



# while True:
#     print("Hello World!")
#     break
# else:
#     print("This is the else block")
#
# print("Goodbye!")


# password = "python"
#
# while True:
#     user_password = input("Enter password: ").lower()
#
#     if user_password == password:
#         print("Login successful!")
#         break
#     else:
#         print("Invalid password")


# password = "python"
#
# tries = 3
#
# while tries > 0:
#     user_password = input("Enter password: ").lower().strip()
#
#     if user_password == password:
#         print("Login successful!")
#         break
#
#     tries -= 1
#     print(f"Invalid password. You have {tries} tries left.")
# else:
#     print("Too many attempts. Access denied.")



# password = "python"
#
# tries = 3
#
# while tries > 0:
#     user_password = input("Enter password: ").lower().strip()
#
#     if user_password == password:
#         print("Login successful!")
#         break
#
#     if user_password == "":
#         print(f"You cannot enter an empty password. You have {tries} tries left.")
#         continue
#
#     tries -= 1
#     print(f"Invalid password. You have {tries} tries left.")
# else:
#     print("Too many attempts. Access denied.")

# name = "otar"
#
# for char in name:
#     print(char)

# name = "otar"
#
# for _ in name:
#     print("Hello World!")


# name = "otar"

# for _ in name:
#     print("Hello World!")

# iterator = iter(name)
#
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))

# 0, 1, 2, 3, 4
# for i in range(5):
#     print(i)

# for i in range(5):
#     print(f"Iteation {i + 1}, i={i}")

# for _ in range(5):
#     print("Hello World!")

# 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
# for i in range(1, 11):
#     print(i)

# for i in range(1, 11, 2):
#     print(i)

# for i in range(10, 0, -1):
#     print(i)


# text = "Hello World!"
#
# for i in range(0, len(text), 2):
#     print(text[i])


# for i in range(1, 6):
#     for j in range(1, 6):
#         print(f"i={i}, j={j}")


import random

# print(random.randint(1, 10))
# print(random.randrange(1, 10))
# print(random.random())