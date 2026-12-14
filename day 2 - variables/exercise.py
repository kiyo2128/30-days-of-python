# day 2: 30 days of python

first_name = 'sammy'
last_name = 'aderibigbe'
full_name = 'aderibigbe sammy'
country = 'nigeria'
city = 'ibadan'
age = 21
year = 2026
is_married = False
is_true = True
is_light_on = False

first_name, last_name, age, gender = 'sammy', 'aderibigbe', 21, 'male'
print(first_name, last_name, age, gender)


print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

print(len(first_name))

print(len(first_name))
print(len(last_name))

num_one = 5
num_two = 4

total = num_one + num_two
print(total)

diff = num_one - num_two
print(diff)

product = num_one * num_two
print(product)

division = num_one / num_two
print(division)

remainder = num_one % num_two
print(remainder)

exp = num_one ** num_two
print(exp)

floor_division = num_one // num_two
print(floor_division)



radius = 30

area_of_circle = 3.14 * radius**2
circum_of_circle = 2 * 3.14 * radius
print(area_of_circle, circum_of_circle)

user_radius = int(input("enter radius here: "))

area_of_circle = area_of_circle = 3.14 * user_radius**2
print(area_of_circle)


first_name = input('what is your first name: ')
last_name = input('what is your last name: ')
country = input('what country are you from: ')
age = int(input('how old are you: '))

print(first_name, last_name, country, age)

help('keywords')