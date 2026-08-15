#Define a variable inside a function. Try to access it outside the function and show the NameError —
#paste the error in a comment, then remove or comment out the line that causes it.
def user_info():
    name = "Beza"
user_info()

 # print(name) will result in a NameError: name 'name' is not defined




#Show how return solves the problem: return the value from the function and assign 
#it to a variable in the outer scope. Print it to confirm it worked.

def user_info():
   name = "Beza"
   return name

data = user_info()
print(data)  # Output: Beza