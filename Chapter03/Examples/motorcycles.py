motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)

print()
motorcycles[0] = 'ducati'
print(motorcycles)

print()
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
motorcycles.append('ducati')
print(motorcycles)

print()
motorcycles = []

print(motorcycles)
motorcycles.append('honda')
print(motorcycles)
motorcycles.append('yamaha')
print(motorcycles)
motorcycles.append('suzuki')
print(motorcycles)

print()
motorcycles.insert(0, 'ducati')
print(motorcycles)


print()
del motorcycles[1]
print(motorcycles)

print('---------------------')
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)

popped_motorcycle = motorcycles.pop()
print(motorcycles)
print(popped_motorcycle)
# This removes an element from motorcycles

print()
motorcycles = ['honda', 'yamaha', 'suzuki']

first_owned = motorcycles.pop(0)
print('The first motorcycle I owned was a ' + first_owned.title() + '.')

print()
motorcycles = ['honda', 'yamaha', 'suzuki']

motorcycles.remove('yamaha')
print(motorcycles)

print()
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)

too_expensive = 'ducati'
print(motorcycles)
motorcycles.remove(too_expensive)
print(motorcycles)
print("\nA " + too_expensive.title() + ' is too expensive for me.')
