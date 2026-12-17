we use loops to handle repetitive tasks

we have two loops:

while loop and for loop

while loop - executes a block of code repeatedly until a given condition is met

  # syntax
while condition:
    code goes here

count = 0
while count < 5:
    print(count)
    count = count + 1
#prints from 0 to 4


if we still want to run block of code once the condition is no longer true we can use else

  # syntax
while condition:
    code goes here
else:
    code goes here

count = 0
while 0 < 5:
  print(count)
  count = count + 1
else:
  print(count)


break and continue

we use break to get out of or stop a loop

# syntax
while condition:
    code goes here
    if another_condition:
        break

count = 0
while 0 < 5:
   print(count)
   count = count + 1
   if count == 3:
      break

continue - we can use continue to skip the current iteration and continue to the next

  # syntax
while condition:
    code goes here
    if another_condition:
        continue

count = 0
while 0 < 5:
  if count == 3:
    count += 1
    continue
 print(count)
 count = count + 1



for loop - used to iterate over a sequence (list, tuple, dictionary, set, string)

# syntax
for iterator in lst:
    code goes here

numbers = [0, 1, 2, 3, 4, 5]
for number in numbers: # number is temporary name to refer to the list's items, valid only inside this loop
    print(number)       # the numbers will be printed line by line, from 0 to 5


for loop in string

language = 'Python'
for letter in language:
    print(letter)


for i in range(len(language)):
    print(language[i])



for loop in dictionary

person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
}
for key in person:
    print(key)

for key, value in person.items():
    print(key, value) # this way we get both keys and values printed out


we also have break and continue in for loop

# syntax
for iterator in sequence:
    code goes here
    if condition:
        break

numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
  print(number)
  if number == 3:
    break



continue

  # syntax
for iterator in sequence:
    code goes here
    if condition:
        continue


the range function is used to return a list of numbers. it takes 3 parameters - start, end, increment: range(start, end, step)

by default, it starts from 0 and its increment is 1

# syntax
for iterator in range(start, end, step):

for number in range(11):
   print(number)    

the above code prints 0 to 10, not including 11


nested for loop 

we can write loops in loop 
  # syntax
for x in y:
    for t in x:
        print(t)


person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_marred': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}
for key in person:
    if key == 'skills':
        for skill in person['skills']:
            print(skill)


for else - if we want to execute any code when the loop ends

for number in range(11):
    print(number)   # prints 0 to 10, not including 11
else:
    print('The loop stops at', number)


pass - used as a placeholder