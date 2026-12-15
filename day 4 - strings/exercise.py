print('thirty' + ' ' + 'days' + ' ' + 'of' + ' ' + 'python')

print('coding' + ' ' + 'for' + ' ' + 'all')

company = 'coding for all'
print(company)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())


print(company[0:6])

word = 'coding'
print(company.index(word))
print(company.find(word))

print(company.replace('coding', 'python'))

word = 'python for all'
print(word.replace('everyone', 'all'))

print(company.split())

companies = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"

print(companies.split(','))

print(company[0])

print(company[-1])

name = 'python for everyone'

print(name[0] + name[7] + name[11])

print(company[0] + company[7] + company[11])

print(company.index('c'))

print(company.index('f'))

company_2 = 'coding for all people'

print(company_2.index('i'))
print(company_2.rfind('i'))

sentence = 'you cannot end a sentence with because because because is a conjuction'

print(sentence.rindex('because'))

print(sentence[31:54])

print('coding for all'.startswith('coding'))
print('coding for all'.endswith("coding"))

word = ' coding for all '
print(word.strip(' '))

print('30DaysOfPython'.isidentifier())
print('thirty_days_of_python'.isidentifier())


libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']

result = '#'.join(libraries)
print(result)


print('i am enjoying this challenge\ni just wonder what is next')


print('name\tage\tcountry\tcity')
print('sammy\t21\tnigeria\tibadan')

radius = 10
area = 3.14 * radius ** 2

print(f'the area of a circle with radius {radius} is {area} meters square' )

output = 'the area of a circle with radius {} is {} meters square'.format(radius, area)
print(output)

a = 8
b = 6

print('{} + {} = {}'.format(a, b, a + b))
print(f'{a} - {b} = {a - b}')