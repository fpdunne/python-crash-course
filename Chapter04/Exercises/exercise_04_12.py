my_foods = ['pizza', 'falafel', 'carrot cake', 'banana split', 'beef wellington']
friend_foods = my_foods[:]
print("My favorite foods are:")
for food in my_foods:
    print(food.title())

print("\nMy friend\'s favorite foods are:")
for food in friend_foods:
    print(food.title())
