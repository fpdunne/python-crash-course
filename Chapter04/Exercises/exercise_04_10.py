my_foods = ['pizza', 'falafel', 'carrot cake', 'banana split', 'beef wellington']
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

print()
print("Th first three items of the list are:")
print(my_foods[:3])

print()
print("The items in the middle of the list are:")
mid = len(my_foods) // 2
print(my_foods[mid - 1 : mid + 2])

print()
print("The last three items in the list are:")
print(my_foods[-3:])
