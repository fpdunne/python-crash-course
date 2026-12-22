cars = ['audi', 'bmw', 'subaru', 'toyota']

for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())

print()
print(cars[0] == 'Audi')
print(cars[0].title() == 'Audi')
