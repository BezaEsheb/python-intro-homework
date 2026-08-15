def is_valid_score(score):
    if score.isdigit():
        num = int(score)
        return num >= 0 and num <= 100
    return False

score = input("Enter a score: ")

if is_valid_score(score):
    print("Valid score.") 
else:
    print("Invalid score — must be an integer between 0 and 100.")
    

    







#returns True if score is an integer between 0 and 100 (inclusive), and False otherwise. Then use input() to ask the user for a score. Call your function inside an if statement and print either "Valid score." or "Invalid score — must be between 0 and 100.".