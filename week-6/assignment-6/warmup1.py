#with only a name argument
def greet(name, greeting = "Hello"):
    print(f"{greeting}, {name}!")
#with only a name argument
greet("Alex")

#with both name and a custom greeting
greet("Alex", "Good morning")

#with the greeting passed as a keyword argument
greet("Alex", greeting = "Hello")

