# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]


print(len(it_companies))

it_companies.add('twitter')
print(it_companies)

it_companies.update(['nvidia', 'meta', 'xiaomi'])
print(it_companies)


removed_it = it_companies.pop()
print(removed_it)
print(it_companies)


C = A.union(B)
print(C)

A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

A.update(B)
print(A)


A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

inter = A.intersection(B)
print(inter)

A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

sub = A.issubset(B)
print(sub)

disj = A.isdisjoint(B)
print(disj)

A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

A.update(B)
print(A)

A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

B.update(A)
print(B)

age = [22, 19, 24, 25, 26, 24, 25, 24]
set_age = set(age)
print(set_age)

print(len(age))
print(len(set_age))

word = 'I am a teacher and I love to inspire and teach people'.split()
word = set(word)
print(word)