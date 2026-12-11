bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles)
print(bicycles[0])  # Zero based
print(bicycles[0].title())

print()
lotary = [12, 5, 3, 29, 10]
print(lotary)
print(str(lotary[0]))   # Redundant
print('The winning number is: ' + str(lotary[0]) + '!')

print()
message = "My first bicycle was a " + bicycles[0].title() + "." 
print(message)
print("My most receent bicycle is a " + bicycles[-1].title() + ".")

print()
print(bicycles[0])
print(bicycles[1])
print(bicycles[-1])
