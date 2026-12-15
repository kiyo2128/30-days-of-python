set is an un-ordered and un-indexed data type

to create an empty set, use 

# syntax
st = set() 

empty curly brackets, will create an empty dictionary

creating set with items

# syntax
st = {'item1', 'item2', 'item3', 'item4'}

to access items in a set, we use for loop, we cant use index because set is un-indexed

to check an item in a set, we use in

fruits = {'banana', 'orange', 'mango', 'lemon'}
print('mango' in fruits ) # True

to add items to a set, we use add

# syntax
st = {'item1', 'item2', 'item3', 'item4'}
st.add('item5')

to add multiple items, we use update which takes a list argument

# syntax
st = {'item1', 'item2', 'item3', 'item4'}
st.update(['item5','item6','item7'])

fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = ('tomato', 'potato', 'cabbage','onion', 'carrot')
fruits.update(vegetables)

to remove an item from a set, we use remove() which can give errors if the item to be removed is not in the set but discard() doesnt give errors

# syntax
st = {'item1', 'item2', 'item3', 'item4'}
st.remove('item2')

we can also use the pop() method, but it removes a random item from the set, although the radom item that was removed can be returned

fruits = {'banana', 'orange', 'mango', 'lemon'}
removed_item = fruits.pop() 


to clear or empty a set, we use clear

# syntax
st = {'item1', 'item2', 'item3', 'item4'}
st.clear()

to join sets, use union()

# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st3 = st1.union(st2) #st3 = st1 | st2

to do intersection in set, use the intersection

# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item3', 'item2'}
st1.intersection(st2) # {'item3', 'item2'}
# or using thia : st1 & st2 

can check if a set is superset or subset using issubset or issuperset

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.issubset(even_numbers) # False, because it is a super set
whole_numbers.issuperset(even_numbers) # True

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.issubset(dragon)     # False


to check the difference in set, use differencr

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.difference(even_numbers) # {1, 3, 5, 7, 9}

python = {'p', 'y', 't', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.difference(dragon)     # {'p', 'y', 't'}  - the result is unordered (characteristic of sets)
# python - dragon
dragon.difference(python)     # {'d', 'r', 'a', 'g'}
# dragon - python