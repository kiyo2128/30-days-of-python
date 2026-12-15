python has built in functions that do not need to be imported 

examples include print(), len(), type(), int(), float(), str(), input(), list(), dict(), min(), max(), sum(), sorted(), open(), file(), help(), and dir(). 

to get the list of python keywords - help('keywords')

variables store data in computer memory, a variable is a memory address where data is stored.
a variable is a memory address where data is stored.

you can declare multiple variables in a line

first_name, last_name, country, age, is_married = 'Asabeneh', 'Yetayeh', 'Helsink', 250, True

print(first_name, last_name, country, age, is_married)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Married: ', is_married)

to convert one data type to another, we do what is called casting.. 

# float to int
gravity = 9.81
print(int(gravity))

# str to list
first_name = 'Asabeneh'
print(first_name)               # 'Asabeneh'
first_name_to_list = list(first_name)
print(first_name_to_list)       # ['A', 's', 'a', 'b', 'e', 'n', 'e', 'h']