empty_tuple = ()

brother = ('salim', 'damola')
sister = ("lina", "abike")

siblings = brother + sister
print(len(siblings))


parents = ('dad', 'mum')
family_members = siblings + parents

print(family_members)


unpack = family_members
a, b, c, d, e,f = unpack

print(a)
print(b)
print(c)
print(d)
print(e)
print(f)



fruits = ('mango', 'banana', 'orange', 'grapes')

vegetables = ('cucumber', 'spinach', 'cabbage', 'carrot')

animal_products = ('egg', 'milk', 'meat', 'cheese')

food_stuff_tp = fruits + vegetables + animal_products

print(food_stuff_tp)

food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt)

first_item = food_stuff_tp[0]
print(first_item)

first_three_items = food_stuff_lt[0:3]
print(first_three_items)

last_three_items = food_stuff_lt[-3:]
print(last_three_items)

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

print('estonia' in nordic_countries)
print('iceland' in nordic_countries)