# the differene=ce between map, filter and reduce. map applies the function to every item in a sequencce, while filter keeps only the items where a function is true and reduce applies a function to a list of items to boik them down into one result



countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def uppercase(country):
  return country.upper()

upper_name = map(uppercase, countries)
print(list(upper_name))


def number_square(numero):
  return numero ** 2

squared = map(number_square, numbers)
print(list(squared))


def name_to_uppercase(name):
  return name.upper()

name_to_upper = map(name_to_uppercase, names)
print(list(name_to_upper))


def remove_land(country):
  if 'land' in country:
    return True
  else:
    return False

country_land = filter(remove_land, countries)
print(list(country_land))


def countries_with_6(country):
  if len(country) == 6:
    return True
  else:
    return False

countries_with_six = filter(countries_with_6, countries)
print(list(countries_with_six))



def country_with_6_or_more(country):
  if len(country) >= 6:
    return True
  else:
    return False


countryyy = filter(country_with_6_or_more, countries)
print(list(countryyy))


def country_with_e(country):
  if country[0] == 'E':
    return True
  else:
    return False


countryy_with_e = filter(country_with_e, countries)
print(list(countryy_with_e))



items = [10, 'python', 3.5, 'javascript', True, 'java', 20]

def get_string_list(lst):
  if type(lst) == str:
    return True
  else:
    return False

string_list = filter(get_string_list, items)
print(list(string_list))


from functools import reduce

def add_nums(x, y):
  return x + y

sum_of_numbers = reduce(add_nums, numbers)
print(sum_of_numbers)



countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']

def text(acc, curr):
  return acc + ', ' + curr

sentence = reduce(text, countries)


sentence = sentence.replace(', Iceland', ', and Iceland')
sentence += ' are nothern european countries.'

print(sentence)


