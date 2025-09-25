#filter
def is_even(x):
    return x % 2 == 0
number = [1,2,3,4,5,6]
even_number = list(filter(is_even,number))
print(even_number)
