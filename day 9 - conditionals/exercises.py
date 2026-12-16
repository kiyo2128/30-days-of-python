# age = int(input('enter your age: '))

# if age >= 18:
#   print('you are old enough to drive')
# else:
#   print(f'you need {18-age} years to learn to drive')



# my_age = int(input('enter your age: '))
# your_age = int(input('enter my age: '))

# difference = abs(your_age - my_age)

# if your_age > my_age:
#   if difference == 1:
#     print('i am 1 year older')
#   else:
#     print(f'i am {difference} years older')
# elif my_age > your_age:
#   if difference == 1:
#     print('you are 1 year older')
#   else:
#     print(f'you are {difference} years older')
# else:
#   print('we are the same age')


# a = int(input('enter first number: '))
# b = int(input('enter second number: '))

# if a > b:
#   print(f'{a} is greater than {b}')
# elif a < b:
#   print(f'{a} is smaller than {b}')
# else:
#   print(f'{a} is equal to {b}')


# student_grade = int(input('enter your grade here: '))

# if student_grade > 100 or student_grade < 0:
#   print('invalid entry')
# elif 90 <= student_grade <= 100:
#   print('you got an A')
# elif 80 <= student_grade <= 89:
#   print('you got a B')
# elif 70 <= student_grade <= 79:
#   print('you got a C')
# elif 60 <= student_grade <= 69:
#   print('you got a D')
# else:
#   print('you got a F')




# autumn = ['september', 'october', 'november']
# winter = ['december', 'january', 'february']
# spring = ['march', 'april', 'may']
# summer = ['june', 'july', 'august']

# user_input = input('enter a month: ').lower()

# if user_input in autumn:
#   print('it is autumn')
# elif user_input in winter:
#   print('it is winter')
# elif user_input in spring:
#   print('it is spring')
# elif user_input in summer:
#   print('it is summer')
# else:
#   print('enter a real month')




# fruits = ['banana', 'orange', 'mango', 'lemon']

# fruity = input('enter a fruit: ').lower()

# if fruity in fruits:
#   print('that fruit already exists in the list')
# else:
#   fruits.append(fruity)
#   print(fruits)





person = {

    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
               }
    
          }





if 'skills' in person:
  mid_index = len(person['skills']) // 2
  print(person['skills'][mid_index])

  if 'Python' in person['skills']:
    print('this person has python skills')

if 'React' in person['skills'] and 'Node' in person['skills'] and 'MongoDB' in person['skills']:
  print('he is a full stack developer')
elif 'Node' in person['skills'] and 'Python' in person['skills'] and 'MongoDB' in person['skills']:
  print('he is a backend developer')
elif 'JavaScript' in person['skills'] and 'React' in person['skills']:
  print('he is a frontend developer')
else:
  print('unknown title')

if person['is_married'] and person['country'] == 'Finland':
  print(f'{person["first_name"]} {person["last_name"]} lives in {person["country"]}. He is married')
else:
  print('i dont know')

