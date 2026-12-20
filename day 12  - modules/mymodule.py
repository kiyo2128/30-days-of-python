# mymodule.py file

def generate_full_name(firstname, lastname):
  fullname = firstname + ' ' + lastname
  return fullname


# importing a module

import mymodule
print(mymodule.generate_full_name('sammy', 'ade'))

# import functions from a module

from mymodule import generate_full_name
print(generate_full_name('kiyo', 'kiyo'))


# during importing, we can rename a function

from mymodule import generate_full_name as fullname
print(fullname('kiyo', 'kiyo'))