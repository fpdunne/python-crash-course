fav_pizzas = ['pepperoni', 'margherita', 'hawaiian']

for pizza in fav_pizzas:
    # print(pizza.title())
    print("Man, I love me some " + pizza.title() + " pizza!")

print("Have I ever told you I love pizza?\nI love most pizzas but some have a special place in my heart.\nI really love pizza!")

print()
friends_pizzas = fav_pizzas[:]
fav_pizzas.append('four cheese')

friends_pizzas.append('bbq chicken')

print()
print("my favorite pizzas are:")
for pizza in fav_pizzas:
    print(pizza.title())

print()
print("My friend\'s favorite pizzas are:")
for pizza in friends_pizzas:
    print(pizza.title())
