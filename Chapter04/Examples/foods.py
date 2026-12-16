my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods
# Both variables point to the same list -> There is no real copy

print("My favorite foods are:")
print(my_foods)

print("\nMy friend\'s favorite foods are:")
print(friend_foods)

print()
friend_foods[2] = 'ice cream'
print(my_foods)
# Changing the list with one varible will change for both

print()
# To prevent this use list slicing
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]
print("My favorite foods are:")
print(my_foods)

print("\nMy friend\'s favorite foods are:")
print(friend_foods)

print()
friend_foods[2] = 'ice cream'
print("My foods:")
print(my_foods)
print("My friend\'s foods:")
print(friend_foods)
