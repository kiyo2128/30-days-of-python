countries_data = [
    {
        'country': 'nigeria',
        'languages': ['english', 'yoruba', 'igbo']
    },
    {
        'country': 'ghana',
        'languages': ['english', 'twi']
    },
    {
        'country': 'cameroon',
        'languages': ['english', 'french']
    },
    {
        'country': 'france',
        'languages': ['french']
    }
]


lang = set()
ls = []

for i in countries_data:
  for j in i['languages']:
    ls.append(j)
    lang.add(j)
    
print(len(lang))
print(ls)


dict = {}

for k in ls:
  print(k)
  dict[k] = ls.count(k)


ls2 = dict.items()

  


