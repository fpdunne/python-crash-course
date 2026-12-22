dimensions = (200, 50)
print(dimensions[0])
print(dimensions[1])

print()
dimensions_list = [(9200, 50), (13, 15), (20, -3)]
print(dimensions_list[0][1])
# Tuples cannot be altered
# It is necessary to create a whole new assignment

print()
dimensions = (200, 50)
for dimension in dimensions:
    print(dimension)

print()
print("Original dimensions:")
for dimension in dimensions:
    print(dimension)

dimensions = (400, 100)
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)
