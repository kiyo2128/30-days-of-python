# function as a parameter

from functools import reduce




def sum_number(num):

  return sum(num)


def higher_order_function(f, lst):

  summation = f(lst)
  return summation

result = higher_order_function(sum_number, [1, 2, 3, 4, 5])
print(result)



# function as a return value

def square(x):
  return x ** 2

def cube(x):
  return x ** 3


def higher_order_function(type):
  if type == 'square':
    return square
  elif type == 'cube':
    return cube

result = higher_order_function('square')
print(result(3))



# python closures

def add_ten():
  ten = 10
  def add(num):
    return num + ten
  return add 

result = add_ten()
print(result(5))


# python decorators

def greeting():
  return 'welcome to python'
def uppercase_decorator(function):
  def wrapper():
    func = function()
    make_uppercase = func.upper()
    return make_uppercase
  return wrapper

g = uppercase_decorator(greeting)
print(g())



# applying multiple decorators to a function

def uppercase_generator(function):
  def wrapper():
    func = function()
    make_upper = func.upper()
    return make_upper
  return wrapper

def split_string(function):
  def wrapper():
    func = function()
    splitt = func.split()
    return splitt
  return wrapper


@uppercase_generator
@split_string
def greetin():
  return 'welcome to python'

print(greeting())

# built in higher order function
#map()

numbers = [1, 2, 3, 4, 5]
def square(x):
  return x ** 2

numbers_squared = map(square, numbers)
print(list(numbers_squared))



def square(lst):
  new_lst = []
  for i in lst:
    sqr = i ** 2
    new_lst.append(sqr)
  
  return new_lst

print(square([1, 2, 3, 4, 5]))



names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']

def upper_name(name):
  return name.upper()

upper_namee = map(upper_name, names)
print(list(upper_namee))


names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']

upper_namee = map(lambda name: name.upper(), names)
print(list(upper_namee))




# filter function


numbers = [1, 2, 3, 4, 5]

def is_even(num):
  if num % 2 == 0:
    return True
  else:
    return False

even_numbers = filter(is_even, numbers)
print(list(even_numbers))


numbers = [1, 2, 3, 4, 5]

even_numbers = filter(lambda num: num % 2 == 0 , numbers)
print(list(even_numbers))



names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']

def long_name(name):
  if len(name) > 7:
    return True
  else:
    return False

long_namee = filter(long_name, names)
print(list(long_namee))



names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']

long_namee = filter(lambda name: len(name) > 7, names)
print(list(long_namee))


# python reduce functions

from functools import reduce

numbers_str = ['1', '2', '3', '4', '5']
def add_two_nums(x, y):
  return int(x) + int(y)

total = reduce(add_two_nums, numbers_str)
print(total)
