import csv
import os
from datetime import datetime
file_path = os.path.join("..", "data", "expenses.csv")
if not os.path.exists(file_path):
    print(f"Error: Could not find file at {file_path} ")
    exit()

food_expenses = []
total_food = 0.0

with open(file_path, "r") as file:
    reader = csv.reader(file)
    next(reader)  # Skip the header row
    for row in reader:
        if row["category"] == "Food":
            amount = float(row["amount"])
            total_food += amount
            food_expenses.append((row["date"], amount))


today_str = datetime.now().strftime("%B %d, %Y")

with open("food_report.txt", "w") as report_file:
    report_file.write(f"Food Expense Report - generated {today_str}\n")

    for date, amount in food_expenses:
        report_file.write(f"{date}: ${amount:.2f}\n")

    report_file.write(f"\nTotal: ${total_food:.2f}\n")    
