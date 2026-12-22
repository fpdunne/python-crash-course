
car = 'subaru'
age = 25
languages = ['Python', 'C', 'Bash']

# Tests that evaluate to True
print("Is car == 'subaru'? I predict True.")
print(car == 'subaru')

print("\nIs car != 'audi'? I predict True.")
print(car != 'audi')

print("\nIs age == 25? I predict True.")
print(age == 25)

print("\nIs age >= 18? I predict True.")
print(age >= 18)

print("\nIs 'Python' in languages? I predict True.")
print('Python' in languages)

# Tests that evaluate to False
print("\nIs car == 'audi'? I predict False.")
print(car == 'audi')

print("\nIs car != 'subaru'? I predict False.")
print(car != 'subaru')

print("\nIs age < 18? I predict False.")
print(age < 18)

print("\nIs age == 30? I predict False.")
print(age == 30)

print("\nIs 'Java' in languages? I predict False.")
print('Java' in languages)
