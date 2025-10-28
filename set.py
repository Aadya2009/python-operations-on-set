my_set = {1,2,2,3,4,4,4}
print("Set:", my_set)

my_set.add(5)
print("Updated Set:",my_set)

set1 = my_set
set2 = {2,4,4,6}

print("\nSet1",set1)
print("Set 2",set2)

print("Difference")
#difference function will remove all of the common values from the first set
difference=set2.difference(set1)
print(difference)

print("Symmetric Difference")
symmetric = set1.symmetric_difference(set2)
print(symmetric)