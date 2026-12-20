def add_two_numbers(a, b):
   sum = a + b
   return sum

print(f'the sum of the numbers is: ', add_two_numbers(4, 5))


def area_of_circle(r):
   area = 3.14 * r * r
   return area

print(f'the area of the circle is: ', area_of_circle(5))


def add_all_nums(*numbers):
   add = 0
   for number in numbers:
      add += number
   return add 

print(f'the sum of all the numbers is: ', add_all_nums(1,2,3,4,5))


def c_to_f(c):
   f = c * (9/5) + 32
   return f

print(f'the conversion from celsius to fahrenheit is: ', c_to_f(25))



autumn = ['september', 'october', 'november']
winter = ['december', 'january', 'february']
spring = ['march', 'april', 'may']
summer = ['june', 'july', 'august']


def check_season(month):
   if month in autumn:
      return 'the season is autumn'
   elif month in winter:
      return 'the season is winter'
   elif month in spring:
      return 'the season is spring'
   elif month in summer:
      return 'the season is summer'
   else:
      return 'invalid text'

print(f'the season of the month you entered is: ', check_season('april'))
      




def print_list(list):
   for i in list:
      print(i)

print_list(['june', 'july', 'august'])


jgh = [1,2,3,4,5]

for i in jgh:
   print(i)



def reverse_list(array):
   for i in array:
      print(i)

jgh = [1,2,3,4,5]
reverse_list(jgh)




def capitalize_list_items(capital):
   for i in capital:
     print(i.upper())

hello = ['hi', 'hey', 'yo']
capitalize_list_items(list(hello))




def add_item(list, item):
   list.append(item)
   return list

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk'];
print(add_item(food_stuff, 'Meat'))

numbers = [2, 3, 7, 9];
print(add_item(numbers, 5)) 


def remove_item(list, item):
   list.remove(item)
   return list

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_stuff, 'Mango'))

numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3))


def sum_of_numbers(a):
   total = sum(range(a+1))
   return total

print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))


def sum_of_odds(b):
   total = 0
   for i in range(b):
      if i % 2 == 1:
        total += i
   return total

print(sum_of_odds(10))


def sum_of_even(d):
   total = 0
   for i in range(d):
      if i % 2 == 0:
         total += i
   return total

print(sum_of_even(5))






def even_and_odd(number):
   count_odd = 0
   count_even = 0
   for i in range(number+1):
      if i % 2 == 1:
         count_odd += 1
      if i % 2 == 0:
         count_even += 1
   return f'the number of odds are {count_odd} and the numbers of even are {count_even}'
   
print(even_and_odd(100))

mult = 4
for i in range(4, 0, -1):
   mult *= i
   
print(mult)
   




def factorial(number):
   mult = 1
   for i in range(number, 0, -1):
      mult *= i
   return mult 

print(factorial(4))



def is_empty(parm):
   if parm:
      return 'not empty'
   else:
      return 'empty'


food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(is_empty(food_stuff))







def calculate_mean(parm):
   mean = sum(parm) / len(parm)

   return mean 

def calculate_median(parm):
   lixt = []
   for i in parm:
      lixt.append(i)

   lixt.sort()
   if len(lixt) % 2 == 1:
      median = lixt[len(lixt) // 2 ]
      return median
   else:
      median = (lixt[len(lixt) // 2-1] + lixt[len(lixt) // 2]) / 2
      return median
      
   

    

def calculate_mode(parm):
   new_dict = {}
   for i in parm:
    k = parm.count(i)
    new_dict[i] = k
    
   mode = max(new_dict, key=new_dict.get)

   return mode


def calculate_range(parm):
  new_set = set()
  for i in parm:
      new_set.add(i)
      
  sorted_set = sorted(new_set, reverse = True)
  sorted_list = list(sorted_set)
  first = sorted_list[0]
  last = sorted_list[-1]
  result = first - last

  return result


def calculate_variance(parm):
   leest = []
   mean = sum(parm) / len(parm)
   for i in parm:
      leest.append((i - mean) ** 2)

   variance = sum(leest) / len(leest)
   return variance


def calculate_std(parm):
  variance = calculate_variance(parm)
  std = variance ** 0.5

  return std


def altogether(parm):
   mean = calculate_mean(parm)
   median = calculate_median(parm)
   mode = calculate_mode(parm)
   rangee = calculate_range(parm)
   variance = calculate_variance(parm)
   std = calculate_std(parm)

   return (
    f"The mean is {mean}, "
    f"the median is {median}, "
    f"the mode is {mode}, "
    f"the range is {rangee}, "
    f"the variance is {variance}, "
    f"and the standard deviation is {std}."
)


numbers = [2, 4, 4, 4, 5, 5, 7, 9]
print(altogether(numbers))




def greet(name = 'Guest'):
   greeting = 'Hello,' + name + '!'
   return greeting

print(greet())
print(greet('kiyo'))



def show_args(**args):
   for i, j in args.items():
      return " * key:", i, 'value:', j

print(show_args(name="Alice", age=30, city="New York"))




# come back to complete this chapter on functions
      
   
   