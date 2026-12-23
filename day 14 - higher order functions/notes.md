# a function can take one or more functions as a parameter, it can returned as a result of another function, a function can be modified, a function can be assigned to a variable

def sum_numbers(nums):
     return sum(nums)

def higher_order_function(f, lst):
    summation = f(lst)
    return summation

result = higher_order_function(sum_numbers, [1,2,3,4,5])
print(result)