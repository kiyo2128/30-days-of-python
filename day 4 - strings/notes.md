any data written as a text is a string

multiline string is created by using single or double triple quotes

multiline_string = '''I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python.'''
print(multiline_string)

to access characters in a string, we can use index

language = 'Python'
first_letter = language[0]
print(first_letter) # P
second_letter = language[1]
print(second_letter) # y
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter) # n

we can slice strings in python

language = 'Python'
first_three = language[0:3] # starts at zero index and up to 3 but not include 3
print(first_three) #Pyt


there are so many string methods, that you can use to format strings

challenge = 'thirty days of python'
print(challenge.capitalize()) # 'Thirty days of python'

numbers in strings, are indexes