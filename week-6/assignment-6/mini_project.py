# mini_project.py
# Primary data collection for processing
from random import choice


numbers = [42, 17, 83, 5, 61, 29, 74, 8, 55, 93, 31, 66, 14, 47, 78, 3, 59, 22, 86, 40]
#find_min(numbers) — returns the minimum value (your loop-based implementation, no min())
def find_min(numbers):
    min_value = numbers[0]
    for n in numbers:
        if n < min_value:
            min_value = n
    return min_value

#find_max(numbers) — returns the maximum value (your loop-based implementation, no max())

def find_max(numbers):
    max_value = numbers[0]
    for n in numbers:
        if n > max_value:
            max_value = n
    return max_value

#search(numbers, target) — returns the index of target, or -1 if not found

def search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1

#bubble_sort(numbers) — returns a new sorted list (do not modify the original)

def bubble_sort(numbers):
    sorted_numbers = numbers.copy()
    n = len(sorted_numbers)
    for i in range(n):
        for j in range(0, n-i-1):
            if sorted_numbers[j] > sorted_numbers[j+1]:
                sorted_numbers[j], sorted_numbers[j+1] = sorted_numbers[j+1], sorted_numbers[j]
    return sorted_numbers

def show_menu():
    print("\n" + "=" * 30)
    print("==== Number Cruncher ===:")
    print("1. Find the minimum value")
    print("2. Find the maximum value")
    print("3. Search for a value")
    print("4. Sort Numbers(Bubble Sort)")
    print("5. Exit")
    print("=" * 30)
    return input("Enter your choice (1-5): ")

#main() — the while loop that calls show_menu() and dispatches to the right function
def main():
    
    while True:
        choice = show_menu()

        if choice == "1":
            print(f"Minimum value: {find_min(numbers)}")

        elif choice == "2":
            print(f"Maximum value: {find_max(numbers)}")

        elif choice == "3":
            try:
                target = int(input("Enter the value to search for: "))
                index = search(numbers, target)

                # Airhub Fix: Exact output wording
                if index != -1:
                    print(f"Found at index {index}")
                else:
                    print("Not found")
            except ValueError:
                print("Please enter a valid integer.")

        elif choice == "4":
            sorted_numbers = bubble_sort(numbers)
            print(f"Sorted numbers: {sorted_numbers}")

        elif choice == "5":
            print("Exiting...")
            break  # Correctly inside the while loop now!

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()







