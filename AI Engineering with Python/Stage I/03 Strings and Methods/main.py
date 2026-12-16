# 1. მოცემულია ტექსტი:
sentence = "Python is an interesting programming language"

# შეასრულეთ შემდეგი მოქმედებები:
# 1. დაბეჭდეთ სტრინგის სრული სიგრძე.
print("Length of sentence is:", len(sentence))

# 2. დაბეჭდეთ პირველი 10 სიმბოლო.
print("\nFirst ten symbol of sentence is:", sentence[:10])

# 3. დაბეჭდეთ ბოლო 10 სიმბოლო.
print("\nLast ten symbol of sentence is:", sentence[-10:])

# 4. შეცვალეთ interesting სიტყვით powerful.
print("\nOriginal sentence is:", sentence, sep = "\n\t")
print("\nSentence with replaced word is:", sentence.replace("interesting", "powerful"), sep = "\n\t")

# 5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
print("\nUppercase sentence is:", sentence.upper(), sep = "\n\t")

# 6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.
print("\nLowercase sentence is:", sentence.lower(), sep = "\n\t")

# 2. შექმენით შემდეგი ცვლადები(შემოაყვანინეთ მომხმარებელს):
# - name
name = input("\n\nEnter your name: ")

# - surname
surname = input("Enter your surname: ")

# - age
age = input("Enter your age: ")

# - city
city = input("Enter your city: ")

# - favorite_language
favorite_language = input("Enter your favorite programming language: ")

# - hobby
hobby = input("Enter your hobby: ")

# თქვენი ცვლადების გამოყენებით დაბეჭდეთ ქვემოთ მოცემული ფორმატის მსგავსი ტექსტი:
# ========== MY PROFILE ==========

# Name: Giorgi Beridze
# Age: 22
# City: Tbilisi
# Favorite programming language: Python
# Hobby: Reading books

# ================================

print("\n============ MY PROFILE ============\n")
print("Name:", name, surname)
print("Age:", age)
print("City:", city)
print("Favorite programming language:", favorite_language)
print("Hobby:", hobby)
print("\n====================================\n")
