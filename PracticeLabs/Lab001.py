
##Immutable (int, float, str, tuple)
x = 1         ## py creates int object (stored in heap memory) 1 referenced by label x (stored in stack memory)
print(type(x))
print(id(x))  ##x references to int type object 1 , memory id = 140733854479272
x = 2
print(id(x))  ## x now references to int type object 2 no longer 1 , memory id = 140733854479304

numbers = {1, 2, 3, 3, 4}
print(numbers)      # {1, 2, 3, 4} → duplicates automatically removed
print(type(numbers))  # <class 'set'>

my_set = set([1, 2, 3, 3])
my_set = set([1,2,3,4,4])
print(my_set)  # {1, 2, 3}

##Mutable (list, dict)

list1 = [1,2,3]
print(id(list1))
print(list1)
list1.append(4)
print(id(list1))
print(list1)     ###object list [1,2,3] remains same for [1,2,3,4]



















