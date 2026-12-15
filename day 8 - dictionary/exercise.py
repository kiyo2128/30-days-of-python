dog = {}

dog['name'] = 'ken'
dog['breed'] = 'local'
dog['legs'] = 4
dog['age'] = 3

print(dog)

student = {
  'firstname': '',
  'last_name': '',
  'gender': '',
  'age': '',
  'marital_status': '',
  'skills': [],
  'country': '',
  'city': '',
  'address': ''
}

print(len(student)) 

print(student['skills'])
print(type(student['skills']))

student['skills'].append('python')

print(student)


key = student.keys()
print(key)

val = student.values()
print(val)

new = student.items()
print(new)

student.pop('skills')
print(student)