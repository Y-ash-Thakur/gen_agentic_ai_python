from functools import wraps
def my_decorator(func):
    @wraps(func) # using it so that our normal function metadata can be preserved
    def wrapper():
        print("Before function runs")
        func()
        print("After function runs")
    return wrapper

@my_decorator
def greet():
    print("Hello from the greet function")

greet()

print(greet.__name__)