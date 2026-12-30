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

while True:
    name = input(f"\nEnter person name (or '{STOP_WORD}' to exit): ").strip()
    if name.lower() == STOP_WORD.lower():
        break

    for p_name, _, _ in persons:
        if name.lower() == p_name.lower():
            surname = input("Enter person surname: ").strip()
            if surname.lower() == STOP_WORD.lower():
                break

            for f_name, f_surname, f_age in persons:
                if name.lower() == f_name.lower() and surname.lower() == f_surname.lower():
                    print(f"Person: {f_name} {f_surname}\nAge: {f_age}")
                    break
            else:
                print(f"Person {name} {surname} not in the list.")
            break
    else:
        print(f"Person with name {name} not in the list.")
        continue

    if surname.lower() == STOP_WORD.lower():
        break
