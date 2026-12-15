empty_list = []

items = ['pen', 'radio', 'cup', 'cloth', 'sharpener']

print(len(items))

print(items[0])
print(items[2])
print(items[-1])

mixed_data_types = ['sammy', 21, '5.10', 'single', 'ibadan']

it_companies = ['facebook', 'google', 'microsoft', 'apple', 'ibm', 'oracle', 'amazon']

print(it_companies)
print(len(it_companies))

print(it_companies[::3])

it_companies[0] = 'meta'
print(it_companies)


it_companies.append('nvidia')
print(it_companies)

it_companies.insert(4,'telegram')
print(it_companies)

upper = it_companies[0].upper()

it_companies[0] = upper
print(it_companies)


result = '#'.join(it_companies)
print(result)


print('facebook' in it_companies)

it_companies.sort()
print(it_companies)

it_companies.reverse()
print(it_companies)

print(it_companies[0:3])

print(it_companies[::-1])

print(it_companies[4])

print(it_companies)

it_companies.remove('telegram')
print(it_companies)

it_companies.pop(4)
print(it_companies)

it_companies.pop()
print(it_companies)

it_companies.clear()
print(it_companies)



front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']

front_end.extend(back_end)
print(front_end)

full_stack = front_end
full_stack.append('python')
full_stack.append('sql')
print(full_stack)


ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

highest = max(ages)
lowest = min(ages)
print(highest, lowest)

ages.append(19)
ages.append(26)

print(ages)

median_age = ages[4] + ages [5] 
print(median_age)

average = sum(ages) / 2
print(average)

range = max(ages) - min(ages)
print(range)


