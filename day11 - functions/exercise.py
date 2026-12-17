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



def reverse_list(array):
   for i in array:
      print(i)

jgh = [1,2,3,4,5]
jgh.reverse()
reverse_list(jgh)
print(list(jgh))