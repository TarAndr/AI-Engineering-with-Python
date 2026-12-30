# paybox.py

# ჩავთვალოთ რომ გვაქვს აპარატი, რომელშიც უნდა გადავიხადოთ რაღაც სერვისის გადასახადი, 
# რომლის ღირებულებაც არის 50 ლარი, ხოლო აპარატი იღებს მხოლოდ 5, 10 და 20 ლარიან 
# კუპიურებს და გვიბრუნებს ასევე ხურდას.

# დაწერეთ პროგრამა, რომელიც ბეჭდავს გადასახადი თანხის ოდენობას, შემდეგ მომხმარებელს 
# სთხოვს მოათავსოს კუპიურა, თუ კუპიურა არ არის ვალიდური, დაბეჭდოს რომ შეიტანოს 
# ვალიდური კუპიურა. თუ კუპიურა ვალიდურია, დაბეჭდოს რაც დარჩა გადასახდელი თანხა 
# და კვლავ სთხოვოს მომხმარებელს კუპიურის მოთავსება, მანამ სანამ, გადასახდელი თანხა 
# არ განულდება. ბოლოს კი დაუწეროს რამდენი ეკუთვნის ხურდა. ანუ ბოლო იტერაციაზე 
# თუ დარჩენილია მაგალითად გადასახდელი თანხა 10 ლარი და მომხმარებელი შეიტანს 
# 20 ლარიანს, დაუწეროს რომ ეკუთვნის 10 ლარი ხურდა.

PAYABLE_AMOUNT = 50
BANKNOTE_DENOMINATIONS = "|5|, |10|, |20|"

print("paybox".upper().center(33, "₾"))

paid = 0

while paid < PAYABLE_AMOUNT:
    print(f"\nPayable amount: {PAYABLE_AMOUNT - paid} GEL")

    banknote = input("Enter banknote: ")
    while not (banknote.isascii() and banknote.isdigit() and f"|{banknote}|" in BANKNOTE_DENOMINATIONS):
        banknote = input(f"Please enter valid banknote ({BANKNOTE_DENOMINATIONS.replace('|', '')}): ")
    
    paid += int(banknote)

print(f"\nAmount paid: {paid} GEL. Thank you!")

if paid > PAYABLE_AMOUNT:
    print(f"Change: {paid - PAYABLE_AMOUNT} GEL.")
