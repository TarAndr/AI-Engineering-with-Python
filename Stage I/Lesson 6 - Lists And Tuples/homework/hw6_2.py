# მოცემულია სია ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1], 
# დაწერეთ ლოგიკა, როემლიც ამ ლისტში დატოვებს უნიკალურ ელემენტებს, 
# ანუ არ განმეორდება ელემენტები. არ გამოიყენოთ set!

lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

print("Original list:", lst)

for i in range(len(lst) - 1, -1, -1):
    if lst.count(lst[i]) > 1:
        lst.pop(i)
        
print("Procesed list:", lst)
