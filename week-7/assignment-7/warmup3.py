import os
current_directory = os.getcwd()

print(f"Current working directory: {current_directory}")

file_path = os.path.join(current_directory, "data", "expenses.csv")

if os.path.exists(file_path):
    print("expenses.csv found")
else:
    print("expenses.csv not found")






