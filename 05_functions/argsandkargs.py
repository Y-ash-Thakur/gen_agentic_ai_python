def sum_numbers(*args):
    return sum(args)

print(sum_numbers(5,10,15,20))

def print_profile(**kwargs):
    for key, value in kwargs.items():
        print(f'{key}: {value}')

print_profile(name = 'Alice', age = 30, job = 'Engineering')

x = "Global" # Global scope

def my_func():
    y = "Local" # Local scope
    print(x) # Can access global
    print(y)

my_func()
# print(y) # This would crash! y is only visible inside my_func