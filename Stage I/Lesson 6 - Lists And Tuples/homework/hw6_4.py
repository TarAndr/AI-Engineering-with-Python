# მოცემულია სია:

# (სახელი, გვარი, ასაკი)

persons = [
    ['Kelly', 'Simpson', 26],
    ['Erika', 'Stephens', 24],
    ['Cheryl', 'Dunn', 30],
    ['Amy', 'Larsen', 49],
    ['Christine', 'Gordon', 23],
    ['Monica', 'Huff', 38],
    ['David', 'Nixon', 36],
    ['Cindy', 'Escobar', 41],
    ['Cindy', 'White', 33],
    ['Joel', 'Hall', 43],
    ['Steven', 'Winters', 28],
    ['Alex', 'Cole', 68],
    ['Alex', 'Smith', 32],
    ['Alex', 'White', 42],
    ['Brittany', 'Thompson', 18],
    ['Ernest', 'Young', 43],
    ['Traci', 'Wells', 38],
    ['Andrew', 'Flores', 61],
    ['Christopher', 'Lewis', 29],
    ['Kevin', 'Willis', 57],
    ['Kayla', 'Lucas', 28],
    ['Michelle', 'Rush', 43],
    ['Thomas', 'Mason', 37]
]

# დაწერეთ უსასრულო ციკლი, რომელშიც მომხმარებელს ჰკითხავთ სახელს, 
# თუ სახელი იქნება მოცემულ სიაში, შემდეგ ჰკითხეთ გვარი და გვარიც თუ იქნება,
# დაბეჭდეთ მისი ასაკი, ხოლო თუ არ იქნება სახელი დაბეჭდეთ რომ არ არის მოცემული სახელი, 
# შესაბამისად გვარი აღარ ჰკითხოთ, ანალოგიურად მოიქეცით გვარის კითხვის შემთხვევაშიც. 
# ციკლი უნდა გაჩერდეს იმ შემთხვევაში თუ მომხმარებელი შემოიყვანს სიტყვას "stop".

STOP_WORD = "stop"
NAME_INDEX = 0
SURNAME_INDEX = 1
AGE_INDEX = 2

while True:
    has_name = False
    has_surname = False
    
    name = input("Enter person name: ")
    if name == STOP_WORD:
        break
    
    for person in persons:
        if name.lower() == person[NAME_INDEX].lower():
            has_name = True
            break
        
    if has_name:
        surname = input("Enter person surname: ")
        if surname == STOP_WORD:
            break
        
        for person in persons:
            if name.lower() == person[NAME_INDEX].lower() and surname.lower() == person[SURNAME_INDEX].lower():
                has_surname = True
                print(f"Person: {person[NAME_INDEX]} {person[SURNAME_INDEX]}\nAge: {person[AGE_INDEX]}")
        
        if not has_surname:
            print(f"Person {name} {surname} not in the list")
    else:
        print(f"Person with name {name} not in the list")
