cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)
print(cars.sort())
print(cars)
cars.sort()
print(cars)

print()

cars.sort(reverse=True)
print(cars)

print()

cars = ['bmw', 'audi', 'toyota', 'subaru']

print("Here is the original list:")
print(cars)

print("\nHere is the sorted list:")
print(sorted(cars))     # Temporary sort (nas as-is)

print("\nHere is the original list again:")
print(cars)

print()
cars.reverse()
print(cars)
print(len(cars))
