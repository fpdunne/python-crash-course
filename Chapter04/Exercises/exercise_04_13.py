menu = ("chicken", "rice", "pasta", "salad", "fish")

for dish in menu:
    print(dish)

print()
# Error
# TypeError: 'tuple' object does not support item assignment
# menu[2] = "banana"

print()
menu = (menu[0], "potato", menu[2], "red meat", menu[4])
for dish in menu:
    print(dish) 
