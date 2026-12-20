import random
import string


def filter_list(l):
    number = [i for i in l if type(i) == int]
    return number

print(filter_list([1,2,'a','b']))




def is_isogram(l):
    lower = l.lower()
    for i in lower:
        repeated = lower.count(i) > 1
        if repeated:
            return False

    return True

print(is_isogram("moOse"))





def open_or_senior(data):
    result = []
    for i in data:
        if i[0] >= 55 and i[-1] > 7:
          result.append('senior')
        else:
          result.append('open')

    return result

print(open_or_senior([[18, 20], [45, 2], [61, 12], [37, 6], [21, 21], [78, 9]]))


# conditionals

def positive_or_negative(number):
    if number > 0:
        return 'positive'
    elif number == 0:
        return 'zero isnt positive or negative'
    else:
        return 'negative'

print(positive_or_negative(0))


def largest(a, b, c):
    if a == b == c:
        return 'no largest number'
    elif a == b and a > c:
        return f'{a} is the largest'
    elif a == c and a > b:
        return f'{c} is the largest'
    elif b == c and b > a:
        return f'{b} is the largest'
    elif a > b and a > c:
        return f'{a} is the highest'
    elif b > a and b > c:
        return f'{b} is the highest'
    elif c > a and c > b:
        return f'{c} is the highest'

print(largest(5, 3, 5))


def grade_calculator(grade):
    if grade > 100 or grade < 0:
        return 'invalid score'
    elif 70 <= grade <= 100:
        return 'a'
    elif 60 <= grade <= 69:
        return 'b'
    elif 50 <= grade <= 59:
        return 'c'
    elif 45 <= grade <= 49:
        return 'd'
    else:
        return 'f'

print(grade_calculator(200))


def check_leap_year(year):
    if year % 400 == 0:
        return 'leap year'
    elif year % 100 == 0:
        return 'not a leap year'
    elif year % 4 == 0:
        return "leap year"
    else:
        return "not a leap year"

print(check_leap_year(1900))


def check_log(username, password):
    if username == 'kiyo' and password == 2128:
        return 'access granted'
    else:
        return 'access denied'

print(check_log('sammy', 2128))



#  loops

def sum_of_numbers(n):
    total = 0
    for i in range(1, n+1):
     total += i

    return total

print(sum_of_numbers(5))


def mul_table(number):
    result = []

    for i in range(1, 13):
        
     times = i * number
     result.append(times)

    return result

print(mul_table(3))


def count_vowel(word):
    vowel = ['a', 'e', 'i', 'o', 'u']
    check = []
    for i in word.lower():
        if i in vowel:
         check.append(i)
        
    length = len(check)

    return length

print(count_vowel('rhythm'))
        

def even_and_odd_counter(numbers):
    odd = []
    even = []

    for i in numbers:
        if i % 2 == 0:
            even.append(i)
            
        elif i % 2 == 1:
            odd.append(i)

    return f'even: {len(even)}, odd: {len(odd)}'

print(even_and_odd_counter([1, 2, 3, 4, 5, 6, 7, 8, 9]))

text = 'python'
reversed_text = ''

for i in text:
    reversed_text = i + reversed_text

print(reversed_text)



def number_guess():
  random_number = random.randint(1, 20)
  print(random_number)
  user_guess = int(input('enter your guess: '))

  counter = 1
  while random_number != user_guess:
      if user_guess > 20:
          user_guess = int(input('guess cant be higher than 20, try again: '))
      elif user_guess > random_number:
          user_guess = int(input('guess is too high, try again: '))
      else:
          user_guess = int(input('guess is too low, try again: '))

      counter += 1
      
          
  
  if user_guess == random_number:
      print('correct')

  print(f'you guessed {counter} times')
         
  
  
number_guess()


#  functions

def add(a, b):
    total = a + b
    return total

def subtract(a, b):
    if a > b:
        sub = a - b
    else:
        sub = b - a

    return sub

def multiplication(a, b):
    mult = a * b
    return mult

def division(a, b):
    div = a / b
    return div

def calculator(a,b):
    total = add(a,b)
    sub = subtract(a, b)
    mult = multiplication(a, b)
    div = division(a, b)

    return (
       f'the total is {total},'
       f'the subtraction is {sub},'
       f'the multiplication is {mult},'
       f'the division is {div}'
   )

print(calculator(10, 2))



def sum_list(lst):
    total = 0
    for i in lst:
        total += i

    return total

def average_list(lst):
    average = sum_list(lst) / len(lst)

    return average

def largest_and_smallest(lst):
    new_lst = []
    sorted_list = sorted(lst)
    for i in sorted_list:
        new_lst.append(i)

    return new_lst[0], new_lst[-1]


def list_analyzer(lst):
    total_list = sum_list(lst)
    avg = average_list(lst)
    l_and_s = largest_and_smallest(lst)

    return total_list, avg, l_and_s

print(list_analyzer([1,2,3,4,5]))



def password_check(password):
    has_upper = False
    has_lower = False
    has_digit = False

    for i in password:
      if i.isupper():
        has_upper = True
      if i.islower():
          has_lower = True
      if i.isdigit():
          has_digit = True

    if len(password) >= 8 and has_upper and has_lower and has_digit:
        return 'correct password'
    else:
        return 'incorrect password'

    
print(password_check('Kiyokiyo123'))


cart = {}

def add_items(cart, item, price):
    cart[item] = price
    return cart


def remove_items(cart, item):
    cart.pop(item)  
    return cart


def total_price(cart):
    val = cart.values()
    total = sum(val)

    return total


def shopping_cart(cart):
    add = add_items(cart, 'orange', 50)
    remove = remove_items(cart, 'apple')
    total = total_price(cart)

    return add, remove, total


cart = {'apple': 20, 'banana': 30, 'grapes': 40}
print(shopping_cart(cart))








def average(scores):
    average = sum(scores) / len(scores)
    return average

def grade(scores):
    avg = average(scores)
    
    if avg >= 70:
     grade = 'A'
    elif avg >= 60:
     grade = 'B'
    elif avg >= 50:
     grade = 'C'
    elif avg >= 45:
     grade = 'D'
    else:
     grade = 'F'

    return grade


scores = [85, 72, 90, 68, 75]
print(grade(scores))





def number_analyzer(numbers):
    total = sum(numbers)
    even = []
    odd = []
    positive = []
    negative = []

    for i in numbers:
      if i % 2 == 0:
        even.append(i)
      if i % 2 == 1:
        odd.append(i)
      if i > 0:
        positive.append(i)
      if i < 0:
        negative.append(i)

    return (
        f'the total is {total}',
        f'the even numbers are {even}',
        f'the odd numbers are {odd}',
        f'the positive numbers are {positive}',
        f'the negative numbers are {negative}'
    )

numbers = [12, -5, 8, 0, 23, -14, 8, 3, 17, -2, 12, 100, 1, 0, -9]
print(number_analyzer(numbers))





def duplicate_remover(lst):
    unique_list = list(dict.fromkeys(lst))

    return unique_list

my_list = ["apple", "banana", "apple", "cherry", "banana"]
print(duplicate_remover(my_list))






def word_frequency(sentence):
    word = {}
    clean_text = sentence.translate(str.maketrans("", "", string.punctuation))
    clean_textt = clean_text.split()
    for i in clean_textt:
      count = clean_textt.count(i)
      if i.isalpha():
        word[i] = count
       

    return word

sentence = "the quick brown fox jumps over the lazy dog, while the quick fox watches the brown dog jump over the lazy fox."
print(word_frequency(sentence))





print('you can deposit, withdraw, check balance and exit')
want_to_do = input('what do you want to do: ')
bank_account = 0

# def banking_system():
while want_to_do != 'exit':
      want_to_do = input('what do you want to do: ')

      if want_to_do == 'deposit':
         amount = int(input('how much do you want to deposit: '))  
         bank_account += amount  

print(bank_account)
      
      
      
      




    
        
    




        


