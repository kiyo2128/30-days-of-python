try:
  name = input('enter your name: ')
  year_born = input('what year were you born: ')
  age = 2019 - year_born
  print(f'you are {name}. and your age is {age}')
except:
  print('something went wrong')


try:
  name = input('what is your name: ')
  year_born = input('what year were you born: ')
  age = 2026 - year_born
  print(f'your name is {name}. and you are {age} years old')
except TypeError:
  print('type error')
except ValueError:
  print('value error')
except ZeroDivisionError:
  print('zero division error occured')



try:
  name = input('what is your name: ')
  year_born = input('what year were you born: ')
  age = 2026 - year_born
  print(f'your name is {name}. and you are {age} years old')
except TypeError:
  print('type error')
except ValueError:
  print('value error')
except ZeroDivisionError:
  print('zero division error occured')
else:
  print('i usually run with the try block')
finally:
  print('i always run')



# packing and unpacking arguments in python
# we use two operators 
# * for tuples and ** for f=dictionaries


def sum_of_five_nums(a, b, c, d, e):
  return a + b + c + d + e

lst = [1, 2, 3, 4, 5]
print(sum_of_five_nums(lst))

# when we run the above code, it will return an error because the function only accepts numbers not lists

# to solve this, we will have to unpack

def sum_of_five_nums(a, b, c, d, e):
  return a + b + c + d + e

lst = [1, 2, 3, 4, 5]
print(sum_of_five_nums(*lst))