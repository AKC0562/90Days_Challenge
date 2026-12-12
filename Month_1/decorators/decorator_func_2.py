
def debug(func):
    def wrapper(*args, **kwargs):
        arg_values = ','.join(str(arg)for arg in args)
        kwarg_values = ','.join(f"{k}={v}" for k,v in kwargs.items())
        print(f"Calling: {func.__name__} withs args {arg_values} and kwargs {kwarg_values}")
        return func(*args, **kwargs)
    return wrapper

@debug
def greet(name, greeting = "hello"):
    print(f"{greeting}, {name}")


greet("Abhay")
greet("Aman", greeting="BSDK")