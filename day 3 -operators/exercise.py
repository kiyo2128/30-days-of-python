# age = 21
# height = 5.10
# number = 1 - 1j

# base = int(input("enter the base here: "))
# height = int(input("enter the height here: "))

# area_triangle = 0.5 * base * height
# print('area of triangle', area_triangle)


# side_a = int(input('enter side a: '))
# side_b = int(input('enter side b: '))
# side_c = int(input('enter side c: '))

# perimeter_triangle = side_a + side_b + side_c
# print('perimeter of a triangle', perimeter_triangle)



# radius_circle = int(input("enter the radius here: "))

# area_circle = 3.14 * radius_circle**2
# circum_circle = 2 * 3.14 * radius_circle

# print('area of a circle', area_circle, 'circumference of a circle', circum_circle) 


#equation: y = 2x -2 

m = 2
c = -2

slope = m

x_intercept = -c / m

y_intercept = c

print('slope', slope)
print('x-intercept', x_intercept)
print('y-intercept', y_intercept)

x_1 = 2
y_1 = 2
x_2 = 6
y_2 = 10

slopez = (y_2 - y_1) / (x_2 - x_1)
print(slopez)

d = ((x_2 - x_1)**2 + (y_2 - y_1)**2) ** 0.5
print(d)

print('are the slopes the same', slope == slopez)


x = 1
y = x**2 + 6*x + 9
print(y)


print(len('python') != len('dragon'))


print('on' in 'python' and 'on' in 'dragon')

print('jargon' in 'i hope this course is not full of jargon')

print('on' not in 'dragon' and 'on' not in 'python')


text = 'python'
length = len(text)
print(float(length))
print(str(length))


print((7//3) == int(2.7))


print('10' == 10)

print(int(9.8) == 10)


hours = int(input('enter hours: '))
rate_per_hour = int(input('enter rate per hour'))
pay = hours * rate_per_hour
print('your weekly earning is', pay)


years = int(input('enter the number of years: '))

seconds = years * 365 * 24 * 60 * 60
print(f'you have lived for {seconds} seconds')