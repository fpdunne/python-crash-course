my_list = ['water', 'vodka', 'gin', 'vermouth', 'absynth']
print(my_list)

print()
my_list.append('rum')
print(my_list)

print()
my_list.insert(3, 'tequila')
print(my_list)

print()
my_list.pop()
print(my_list)

print()
my_list.remove('tequila')
print(my_list)

print()
my_list.sort()
print(my_list)

print()
my_list.reverse()
print(my_list)

print()
print(sorted(my_list))

print()
print(len(my_list))

print()
del(my_list)
# print(my_list)    # NameError: name 'my_list' is not defined
# The list no longer exists
