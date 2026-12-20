import random
import string

def random_user_id():
  characters = string.ascii_letters + string.digits
  user_id = ''

  for i in range(6):
    user_id += random.choice(characters) 

  return user_id

print(random_user_id())





def user_id_gen_by_user():
  number_of_char = int(input('enter the number of char: '))
  id_number = int(input('enter number of id: '))

  character = string.ascii_letters + string.digits
  

  ls =[]
  for i in range(id_number):
    user_id = ''
    for i in range(number_of_char):
      user_id += random.choice(character)
      
    ls.append(user_id)

  return ls

  
print(user_id_gen_by_user())


def rgb_color_gen():
  char = string.digits
 
  ls = []
  for i in range(3):
    color = ''
    for i in range(3):
      color += random.choice(char)

    ls.append(color)

  return ls

print(rgb_color_gen())



def shuffle_list(parm):
  random.shuffle(parm)
  return parm

cards = ["Ace", "King", "Queen", "Jack"]
print(shuffle_list(cards))


  

def random_numbers():
  rando = random.sample(range(0, 10), 7)
  return rando
print(random_numbers())



  
