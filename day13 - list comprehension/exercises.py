language = 'python'
lst = list(language)

print(lst)


language = 'python'

lst = [i for i in language]
print(lst)



numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative = [i for i in numbers if i <= 0]
print(negative)


list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [i for i in list_of_lists for i in i]
print(flat)



countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

flat_countries = [i for i in countries for i in i]
print(flat_countries)


lst = [i for i in range(11)]
print(lst)

lst = [i * i for i in range(1, 11)]
print(lst)

string = 'python'
lst = [i for i in string]
print(lst)

fruits = ['apple', 'banana', 'cherry', 'mango']
lst = [len(i) for i in fruits]
print(lst)

word = ['hello', 'world', 'python']
lst = [i.upper() for i in word]
print(lst)


list_even = [i for i in range(21) if i % 2 == 0]
print(list_even)


list_odd = [i for i in range(21) if i % 2 == 1]
print(list_odd)

words = ['apple', 'banana', 'cat', 'elephant', 'dog']
long_than_5 = [i for i in words if len(i) > 5]
print(long_than_5)

numbers = [-5, 2, -3, 8, 0, 10, -1]
positive = [i for i in numbers if i > 0]
print(positive)


word = 'programming'
vowelss = ['a', 'e', 'i', 'o', 'u']
vowels = [i for i in word if i in vowelss]
print(vowels)


squares_of_even = [i * i for i in range(21) if i % 2 == 0]
print(squares_of_even)

numbers = [-2, 4, -6, 8, -10]
into_postive = [abs(i) for i in numbers]
print(into_postive)


words = ['apple', 'cat', 'banana', 'dog', 'orange']
more_than_4 = [i.upper() for i in words if len(i) > 4]
print(more_than_4)

divisble_by_2_and_3 = [i for i in range(50) if i % 2 == 0 and i % 3 == 0]
print(divisble_by_2_and_3)

word = ['python', 'java', 'javascript', 'ruby']
last_char = [i[-1] for i in word]
print(last_char)


lst = [[1, 2], [3, 4], [5, 6]]
flat_list = [i for i in lst for i in i]
print(flat_list)


word = ['hi', 'cat', 'dog']
every_char = [i for i in word for i in i]
print(every_char)


numbers = [1, 2, 3, 4, 5]
table = [a * b for a in numbers for b in numbers]
print(table)


lst = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat_list = [i for i in lst for i in i if i % 2 == 0]
print(flat_list)


numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative = [i for i in numbers if i <= 0]
print(negative)


list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]

flat_list = [i for i in list_of_lists for i in i]
print(flat_list)


countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

