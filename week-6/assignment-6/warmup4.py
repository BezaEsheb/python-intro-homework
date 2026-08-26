def is_valid_score(score):
    return type(score) == int and 0 <= score <= 100

user_input = input("Enter a score:")

try:
    score = int(user_input)
except ValueError:
    score = None

if is_valid_score(score):
   print("Valid score.")
else:
    print("Invalid score - must be between 0 and 100.")
    


    



    







#returns True if score is an integer between 0 and 100 (inclusive), and False otherwise. Then use input() to ask the user for a score. Call your function inside an if statement and print either "Valid score." or "Invalid score — must be between 0 and 100.".