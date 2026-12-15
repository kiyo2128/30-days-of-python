there are 4 collection data types in python and they are list, tuples, set and dictionary

how to create list 

# syntax
lst = list()

or using square brackets

list = []

one list can have items of different data types

 lst = ['Asabeneh', 250, True, {'country':'Finland', 'city':'Helsinki'}] # list containing different data types


in list we use append to add to a list, but we use insert to add an item to a list in a particular index

# syntax
lst = ['item1', 'item2']
lst.insert(index, item)

we use remove to remove, note that unlike in strings we do not call the index, we call the item, when appending or removing

when removing with pop, we use index. if the index is not specified, pop removes the last item

# syntax
lst = ['item1', 'item2']
lst.pop()       # last item
lst.pop(index)

we can also use del

# syntax
lst = ['item1', 'item2']
del lst[index] # only a single item
del lst        # to delete the list completely


and clear method clears a list

# syntax
lst = ['item1', 'item2']
lst.clear()

to copy a list we use copy

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits_copy = fruits.copy()
print(fruits_copy)       # ['banana', 'orange', 'mango', 'lemon']

to join list, use the plus operator or the extend methond

# syntax
list1 = ['item1', 'item2']
list2 = ['item3', 'item4', 'item5']
list1.extend(list2) # ['item1', 'item2', 'item3', 'item4', 'item5']


to check the number of times an item appears in a string, we use the count method

fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.count('orange'))   # 1
ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.count(24))           # 3

to find the index of an item, use the index method

# syntax
lst = ['item1', 'item2']
lst.index(item)


to reverse the order of a list, use the reverse method 

# syntax
lst = ['item1', 'item2']
lst.reverse()


to sort the order of a list (ascending order), use the sort() method 

# syntax
lst = ['item1', 'item2']
lst.sort()                # ascending
lst.sort(reverse=True)    # descending


you can also use the sorted() method without modifying the original list


fruits = ['banana', 'orange', 'mango', 'lemon']
print(sorted(fruits))   # ['banana', 'lemon', 'mango', 'orange']
# Reverse order
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits = sorted(fruits,reverse=True)
print(fruits)     # ['orange', 'mango', 'lemon', 'banana']